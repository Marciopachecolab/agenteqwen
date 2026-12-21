"""Step-by-step agent built with LangGraph: the code drives the derivation, the model only
takes small decisions.

    START -> latin -> period -> period -> ... -> finish -> END

    latin   latin_form (run by the code, not asked by the model) gives the possible analyses
            of the etymon; the model chooses the Latin form and justifies the stress.
    period  one node visit per century that has rules (19 centuries, from the 1st c. BC to the
            18th c.). The code gives the model the CURRENT form and only the rules of that
            century not used yet (1 to 22 rules); the model says which of them apply, in order,
            with the whole form after each. Each one is a step of the answer, dated by its rule.
    finish  the code assembles the answer in the usual format (OUTPUT_SCHEMA).

Compared with the ReAct agent (agent.py), the model does not choose which tools to call or
which periods to look at, and its context stays small (one century at a time), so that a
small model can follow the method. It only uses the rules: a change that no rule describes
cannot be found (the rule coverage of the jury's steps is the best possible score).

Used by run.py when a config has "agent": "stepwise". Optional config keys:
    "turn_sleep": <s>   pause between two model calls (default: the provider's "sleep")
"""

import json
import time
from typing import Annotated, Optional, TypedDict
import operator

from langgraph.graph import END, START, StateGraph

from .agent import _call_with_retry
from .tools.latin import latin_form
from .tools.rules import RULES

LATIN_SCHEMA = {
    "type": "object",
    "properties": {"latin_form": {"type": "string"}, "accent_justification": {"type": "string"}},
    "required": ["latin_form", "accent_justification"],
    "additionalProperties": False,
}

PERIOD_SCHEMA = {
    "type": "object",
    "properties": {"changes": {"type": "array", "items": {
        "type": "object",
        "properties": {"rule_id": {"type": "string"}, "form": {"type": "string"},
                       "explanation": {"type": "string"}},
        "required": ["rule_id", "form", "explanation"],
        "additionalProperties": False}}},
    "required": ["changes"],
    "additionalProperties": False,
}


def _year(s):
    try:
        return int(s)
    except (TypeError, ValueError):
        return None


def centuries() -> list:
    """The centuries (start, end) in which at least one rule is dated, in order."""
    out = []
    for start in range(-100, 2000, 100):
        end = start + 99
        if any(_year(r["date_start"]) is not None and _year(r["date_start"]) <= end
               and _year(r["date_end"]) >= start for r in RULES):
            out.append((start, end))
    return out


def rules_for(start: int, end: int, used: set) -> list:
    """Rules dated in this century and not applied yet, by date, without dev examples."""
    found = [r for r in RULES if r["id"] not in used and _year(r["date_start"]) is not None
             and _year(r["date_start"]) <= end and _year(r["date_end"]) >= start]
    found.sort(key=lambda r: _year(r["date_start"]))
    return [{"id": r["id"], "change": r["change"], "conditions": r["conditions"], "date": r["date_label"],
             **({"example": r["example"]} if r["example"] and r["example_source"] != "jury_dev" else {})}
            for r in found]


def roman(n: int) -> str:
    out = ""
    for value, sym in ((10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")):
        while n >= value:
            out, n = out + sym, n - value
    return out


def century_label(start: int) -> str:
    """-100 -> 'Ier s. av. J.-C.', 0 -> 'Ier s.', 400 -> 'Ve s.' (as the jury writes them)"""
    n = start // 100 + 1
    bc, n = n <= 0, (1 - n if n <= 0 else n)
    return f"{roman(n)}{'er' if n == 1 else 'e'} s.{' av. J.-C.' if bc else ''}"


def brackets(form: str) -> str:
    form = (form or "").strip()
    return form if form.startswith("[") and form.endswith("]") else f"[{form.strip('[]')}]"


class State(TypedDict):
    form: str                                  # the current form of the word
    latin: dict                                # {latin_form, accent_justification}
    steps: Annotated[list, operator.add]       # the steps found so far
    used: Annotated[list, operator.add]        # ids of the rules already applied
    index: int                                 # next century to look at
    trace: Annotated[list, operator.add]       # one entry per model call
    usage: dict                                # tokens of all calls
    prediction: Optional[dict]


def build_graph(system: str, word: str, model: str, base_url: str, api_key: str, stream: bool,
                extra: dict, turn_sleep: float = 0, call_retries: int = 5):
    periods = centuries()

    def ask(user: str, schema: dict, label: str, state: State) -> tuple:
        """One model call with a JSON answer; returns (answer or None, trace entry, usage)."""
        if state["trace"] and turn_sleep:
            time.sleep(turn_sleep)
        print(f"    {label}: waiting for the model...", end="", flush=True)
        t0 = time.time()
        res = _call_with_retry(call_retries, max(turn_sleep, 30), model=model, base_url=base_url,
                               messages=[{"role": "system", "content": system}, {"role": "user", "content": user}],
                               schema=schema, api_key=api_key, stream=stream, extra=extra)
        u = res.get("usage") or {}
        try:
            answer = json.loads(res["content"])
        except (json.JSONDecodeError, TypeError):
            answer = None
        print(f" {time.time() - t0:.0f} s, {u.get('prompt_tokens', '?')} tokens in, "
              f"{u.get('completion_tokens', '?')} out{'' if answer is not None else ', invalid JSON'}", flush=True)
        usage = {k: state["usage"][k] + (u.get(k) or 0) for k in state["usage"]}
        entry = {"node": label, "user": user, "content": res["content"], "reasoning": res["reasoning"],
                 "finish_reason": res["finish_reason"], "usage": u}
        return answer, entry, usage

    def latin_node(state: State) -> dict:
        analyses = latin_form(word.split(" > ")[0])
        user = (f"Mot : {word}.\n\nAnalyses de l'étymon par l'outil latin_form (il peut se tromper) :\n"
                f"{json.dumps(analyses, ensure_ascii=False)}\n\n"
                "Choisis la bonne analyse et donne la forme latine en alphabet de Bourciez, entre crochets, "
                "avec l'accent tonique (latin_form), et justifie la place de l'accent (accent_justification).")
        answer, entry, usage = ask(user, LATIN_SCHEMA, "latin", state)
        if not answer or not answer.get("latin_form"):  # fall back on the tool's first analysis
            answer = {"latin_form": analyses[0]["latin_form"] if analyses else f"[{word.split(' > ')[0]}]",
                      "accent_justification": ""}
        answer["latin_form"] = brackets(answer["latin_form"])
        return {"latin": answer, "form": answer["latin_form"], "trace": [entry], "usage": usage}

    def period_node(state: State) -> dict:
        start, end = periods[state["index"]]
        label = f"{century_label(start)} ({start}–{end})"
        rules = rules_for(start, end, set(state["used"]))
        if not rules:
            return {"index": state["index"] + 1}
        user = (f"Mot : {word}. Forme actuelle : {state['form']}.\nPériode : {label}.\n\n"
                f"Règles de cette période :\n{json.dumps(rules, ensure_ascii=False, indent=1)}\n\n"
                "Pour chaque règle, vérifie si ses conditions s'appliquent à la forme ACTUELLE du mot. "
                "Donne, dans l'ordre où elles s'appliquent, seulement les règles qui s'appliquent : pour chacune, "
                "son identifiant (rule_id), la forme entière du mot APRÈS le changement, en Bourciez, entre crochets "
                "(form), et une courte justification (explanation). Si aucune ne s'applique, renvoie une liste vide. "
                "N'utilise que les règles de la liste.")
        answer, entry, usage = ask(user, PERIOD_SCHEMA, label, state)
        by_id = {r["id"]: r for r in RULES}
        steps, used, form = [], [], state["form"]
        for c in (answer or {}).get("changes", []):
            r = by_id.get(c.get("rule_id"))
            if r is None or r["id"] in used or not c.get("form"):
                continue  # not a rule of the list, already used, or no form: ignored
            form = brackets(c["form"])
            steps.append({"step": len(state["steps"]) + len(steps) + 1, "date": r["date_label"],
                          "period": {"start": max(start, _year(r["date_start"])), "end": min(end, _year(r["date_end"]))},
                          "form": form, "explanation": f"{r['name']} ({r['id']}) : {c.get('explanation', '')}"})
            used.append(r["id"])
        print(f"      {len(rules)} rules, applied: {used or 'none'}" + (f" -> {form}" if used else ""), flush=True)
        return {"form": form, "steps": steps, "used": used, "index": state["index"] + 1,
                "trace": [{**entry, "applied": used}], "usage": usage}

    def finish_node(state: State) -> dict:
        return {"prediction": {**state["latin"], "steps": state["steps"], "final_form": state["form"]}}

    def after_period(state: State) -> str:
        return "period" if state["index"] < len(periods) else "finish"

    graph = StateGraph(State)
    graph.add_node("latin", latin_node)
    graph.add_node("period", period_node)
    graph.add_node("finish", finish_node)
    graph.add_edge(START, "latin")
    graph.add_edge("latin", "period")
    graph.add_conditional_edges("period", after_period, ["period", "finish"])
    graph.add_edge("finish", END)
    return graph.compile(), len(periods)


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool, extra: dict,
          word: str, turn_sleep: float = 0, call_retries: int = 5) -> dict:
    """Runs the graph for one word ("cantare > chanter"); same result shape as agent.solve.
    The system message of `messages` (the config's prompt) is used for every call."""
    graph, n = build_graph(messages[0]["content"], word, model, base_url, api_key, stream, extra,
                           turn_sleep, call_retries)
    start = {"form": "", "latin": {}, "steps": [], "used": [], "index": 0, "trace": [],
             "usage": {"prompt_tokens": 0, "completion_tokens": 0}, "prediction": None}
    final = graph.invoke(start, {"recursion_limit": n + 10})
    return {"prediction": final["prediction"], "trace": final["trace"], "usage": final["usage"],
            "turns": len(final["trace"]), "finish": "completed"}


if __name__ == "__main__":
    # python -m src.agent_steps : the graph as a Mermaid diagram, and the centuries it goes through
    g, _ = build_graph("s", "cantare > chanter", "m", "u", "k", False, {})
    print(g.get_graph().draw_mermaid())
    for s, e in centuries():
        print(f"{century_label(s):18s} {s:>5}–{e:<5} {len(rules_for(s, e, set()))} rules")