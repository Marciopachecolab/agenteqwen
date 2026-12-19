"""ReAct agent built with LangGraph: the model calls tools (latin_form, rules_in_period,
search_rules, get_rule) until it calls submit_answer, whose arguments follow OUTPUT_SCHEMA.

The graph (print it with `python -m src.agent`):

    START -> model -> tools  -> model ... -> END   (an accepted submit_answer ends the word)
                   +-> nudge -> model               (the model answered without calling a tool)

    model  one call to the model (client.py), with the tools of the config
    tools  runs the tools it asked for; submit_answer is checked against OUTPUT_SCHEMA and,
           if something is missing, the problem is sent back to the model
    nudge  reminds the model to use the tools and to answer with submit_answer
    The word stops after max_turns model calls without an accepted answer.

LangGraph runs the loop; the model itself is called through client.py (not a LangChain
model), so that the reasoning text, the retries and the provider settings (Groq, Ollama on
Kaggle) stay exactly the same as in the simple runs.

Used by run.py when a config has "agent": true. Optional config keys:
    "tools": ["latin_form"] which tools the model gets (submit_answer is always given);
                           default: all of them. Lets each tool's effect be measured.
    "max_turns": 15        model calls allowed for one word
    "turn_sleep": <s>      pause between two model calls (default: the provider's "sleep")
    "max_input_tokens": N  when the next request would be bigger (estimate), the model is told
                           to submit now and only submit_answer is offered (default: no limit).
                           For Groq's free plan (8K tokens/min, input + output), N ~ 5000.
"""

import copy
import json
import operator
import time
from typing import Annotated, Optional, TypedDict

from langgraph.graph import END, START, StateGraph

from .client import HTTPError, call
from .schema import OUTPUT_SCHEMA
from .tools.latin import latin_form
from .tools.check import check_step
from .tools.rules import BY_ID, get_rule, rules_in_period, search_rules


def _fn(name, description, properties, required):
    return {"type": "function", "function": {
        "name": name, "description": description,
        "parameters": {"type": "object", "properties": properties, "required": required}}}


def _submit_properties() -> dict:
    """OUTPUT_SCHEMA without the step number: the model writes the steps in order and
    the code numbers them (_number_steps). Asking for it made every first answer fail."""
    props = copy.deepcopy(OUTPUT_SCHEMA["properties"])
    item = props["steps"]["items"]
    item["properties"].pop("step")
    item["required"] = [k for k in item["required"] if k != "step"]
    return props


TOOLS = [
    _fn("latin_form", "Analyse a Latin word: lemma, morphology, transcription with vowel quantities and stress, notes.",
        {"word": {"type": "string", "description": "the Latin etymon, e.g. cantare"}}, ["word"]),
    _fn("rules_in_period", "Every sound-change rule whose dates overlap the period (with its conditions), plus undated rules. Dates are years (negative = BC). Use it to go through the derivation period by period, e.g. century by century.",
        {"date_from": {"type": "integer"}, "date_to": {"type": "integer"}}, ["date_from", "date_to"]),
    _fn("search_rules", "Search the sound-change rules by keywords (French terms or Bourciez symbols, e.g. 'palatalisation' or 'diphtongaison'). A rule is found if it contains at least one word of query; best matches first. Short queries work best. Dates are years (negative = BC).",
        {"query": {"type": "string"}, "date_from": {"type": "integer"}, "date_to": {"type": "integer"}}, []),
    _fn("get_rule", "Full description of one rule (conditions, dates, rule it follows, example).",
        {"rule_id": {"type": "string"}}, ["rule_id"]),
    _fn("check_step", "Check one step before keeping it: notation (brackets, Bourciez, one stressed vowel), what changed between the two forms, and whether that change matches the rule's 'change' field. It does not check the rule's conditions. Returns ok, problems, warnings and the diff.",
        {"previous_form": {"type": "string", "description": "the whole form before the change, e.g. [kantáre]"},
         "new_form": {"type": "string", "description": "the whole form after the change, e.g. [k̮antáre]"},
         "rule_id": {"type": "string", "description": "the id of the rule applied (from rules_in_period)"}},
        ["previous_form", "new_form"]),
    _fn("write_form", "Writes the whole form of the word after applying one rule (its 'change' field) to the current form. Returns the new form.",
        {"current_form": {"type": "string", "description": "the whole current form, e.g. [kantā́rĕ]"},
         "rule_id": {"type": "string", "description": "the id of the rule to apply (from rules_in_period)"}},
        ["current_form", "rule_id"]),
    _fn("submit_answer", "Give the final answer. Call it once, when the derivation is complete.",
        _submit_properties(), OUTPUT_SCHEMA["required"]),
]

FUNCTIONS = {
    "latin_form": lambda a: latin_form(a["word"]),
    "rules_in_period": lambda a: rules_in_period(a["date_from"], a["date_to"]),
    "search_rules": lambda a: search_rules(a.get("query", ""), a.get("date_from"), a.get("date_to")),
    "get_rule": lambda a: get_rule(a["rule_id"]),
    "check_step": lambda a: check_step(a["previous_form"], a["new_form"], a.get("rule_id", "")),
    "write_form": None,  # needs the model: built in build_graph (_writer)
}

WRITER_SYSTEM = ("Tu es un spécialiste de phonétique historique du français, préparant l'agrégation. "
                 "Tu utilises exclusivement l'alphabet phonétique de Bourciez (jamais l'API).")
NEW_FORM_SCHEMA = {"type": "object", "properties": {"new_form": {"type": "string"}},
                   "required": ["new_form"], "additionalProperties": False}


def _writer(ask):
    """write_form(current_form, rule_id): two calls to the model, without thinking.
    1. write: free text (the model explains, then writes the form; tested: right every time,
       while asking for the form alone was wrong ~60% of the time);
    2. extract: copy the final form out of that text (schema with new_form only).
    The rule is given by its 'change' field only (no conditions, no date)."""
    def write_form(a):
        rule = BY_ID.get(a["rule_id"])
        if rule is None:
            return {"error": f"unknown rule id '{a['rule_id']}' (use the ids given by rules_in_period)"}
        text = ask([{"role": "system", "content": WRITER_SYSTEM},
                    {"role": "user", "content": f"Écris la forme entière du mot {a['current_form']} après "
                                                f"l'application de ce changement, en Bourciez : {rule['change']}"}], None)
        ext = ask([{"role": "system", "content": WRITER_SYSTEM},
                   {"role": "user", "content": f"Voici une réponse sur un changement phonétique :\n\n{text}\n\n"
                                               "Recopie exactement la forme finale complète du mot, entre crochets, "
                                               "sans rien modifier."}], NEW_FORM_SCHEMA)
        form = json.loads(ext)["new_form"].strip()
        return {"new_form": form, "_writer_text": text}
    return write_form



def _number_steps(ans: dict) -> dict:
    """Sets each step's "step" to its position (1, 2, 3...), whatever the model wrote."""
    if isinstance(ans.get("steps"), list):
        for i, st in enumerate(ans["steps"]):
            if isinstance(st, dict):
                st["step"] = i + 1
    return ans


def _check_answer(ans: dict) -> str:
    """Empty string if ans fits OUTPUT_SCHEMA well enough for evaluation.py, else the problem."""
    missing = [k for k in OUTPUT_SCHEMA["required"] if k not in ans]
    if missing:
        return f"missing fields: {missing}"
    if not isinstance(ans["steps"], list):
        return "steps must be a list"
    step_keys = OUTPUT_SCHEMA["properties"]["steps"]["items"]["required"]
    for i, st in enumerate(ans["steps"]):
        if not isinstance(st, dict) or any(k not in st for k in step_keys):
            return f"step {i + 1} must have {step_keys}"
    return ""


def _estimate_tokens(last_usage: dict, new_messages: list) -> int:
    """Size of the next request: the last request + its answer (exact, from usage)
    + the messages added since (about 3 characters per token for this text)."""
    known = (last_usage.get("prompt_tokens") or 0) + (last_usage.get("completion_tokens") or 0)
    return known + sum(len(json.dumps(m, ensure_ascii=False)) for m in new_messages) // 3


def _call_with_retry(retries: int, wait: float, **kw) -> dict:
    """call() with retries, so that one refused request doesn't throw away the turns done.
    Retried: rate limits (429), server errors (5xx), network errors, and Groq's 400
    "tool_use_failed" (the model wrote a broken tool call: its fault, not the request's).
    Other 4xx (bad request, key, model) are raised at once."""
    for attempt in range(retries + 1):
        try:
            return call(**kw)
        except Exception as ex:
            fixable = not isinstance(ex, HTTPError) or ex.code == 429 or ex.code >= 500 \
                or "tool_use_failed" in str(ex)
            if not fixable or attempt == retries:
                raise
            pause = wait * 2 ** attempt
            print(f"    call failed ({type(ex).__name__}: {str(ex)[:120]}), retry in {pause:.0f} s")
            time.sleep(pause)


SUBMIT_ONLY = {"type": "function", "function": {"name": "submit_answer"}}


def select_tools(tool_names=None) -> tuple:
    """The tool specs to send and the functions allowed, for the tools named in the config
    (None = all). submit_answer is always included."""
    unknown = set(tool_names or []) - set(FUNCTIONS)
    if unknown:
        raise ValueError(f"unknown tools in the config: {sorted(unknown)}; available: {sorted(FUNCTIONS)}")
    names = set(FUNCTIONS) if tool_names is None else set(tool_names)
    specs = [t for t in TOOLS if t["function"]["name"] in names or t["function"]["name"] == "submit_answer"]
    return specs, {n: f for n, f in FUNCTIONS.items() if n in names}


class State(TypedDict):
    messages: Annotated[list, operator.add]   # the conversation, in OpenAI format
    trace: Annotated[list, operator.add]      # one entry per model call (saved in the responses)
    turns: int                                # model calls so far
    forced: bool                              # only submit_answer is offered from now on
    sent: int                                 # messages included in the last request
    last_usage: dict                          # tokens of the last call
    usage: dict                               # tokens of all calls
    pending: list                             # tool calls of the last answer
    prediction: Optional[dict]                # the accepted answer


def build_graph(model: str, base_url: str, api_key: str, stream: bool, extra: dict,
                max_turns: int = 15, turn_sleep: float = 0, max_input_tokens: int = None,
                call_retries: int = 5, tool_names: list = None):
    tools, functions = select_tools(tool_names)
    if "write_form" in functions:
        def ask_writer(msgs, schema):
            params = dict(extra or {})
            params["reasoning_effort"] = "none"   # the writer does not think
            print("        write_form: waiting...", end="", flush=True)
            r = _call_with_retry(call_retries, max(turn_sleep, 30), model=model, base_url=base_url,
                                 messages=msgs, schema=schema, api_key=api_key, stream=stream,
                                 extra=params, timeout=120)
            print(" done", flush=True)
            return r["content"] or ""
        functions["write_form"] = _writer(ask_writer)

    def model_node(state: State) -> dict:
        turn = state["turns"] + 1
        if turn > 1 and turn_sleep:
            time.sleep(turn_sleep)
        added, forced = [], state["forced"]
        if (max_input_tokens and not forced and turn > 1
                and _estimate_tokens(state["last_usage"], state["messages"][state["sent"]:]) > max_input_tokens):
            forced = True
            added.append({"role": "user", "content": "Tu n'as plus de place pour d'autres outils : "
                          "rends maintenant ta meilleure réponse complète avec submit_answer."})
        messages = state["messages"] + added
        print(f"    turn {turn}: waiting for the model...", end="", flush=True)
        t0 = time.time()
        res = _call_with_retry(call_retries, max(turn_sleep, 30), model=model, base_url=base_url,
                               messages=messages, schema=None, api_key=api_key, stream=stream,
                               extra=extra, tools=tools, tool_choice=SUBMIT_ONLY if forced else "required")
        usage = res.get("usage") or {}
        print(f" {time.time() - t0:.0f} s, {usage.get('prompt_tokens', '?')} tokens in, "
              f"{usage.get('completion_tokens', '?')} out", flush=True)
        if res["tool_calls"]:
            answer = {"role": "assistant", "content": res["content"] or None, "tool_calls": [
                {"id": c["id"], "type": "function", "function": {"name": c["name"], "arguments": c["arguments"]}}
                for c in res["tool_calls"]]}
        else:
            print(f"      no tool call; text: {(res['content'] or '')[:150]!r}", flush=True)
            answer = {"role": "assistant", "content": res["content"] or ""}
        return {"messages": added + [answer], "turns": turn, "forced": forced, "sent": len(messages),
                "last_usage": usage, "pending": res["tool_calls"],
                "usage": {k: state["usage"][k] + (usage.get(k) or 0) for k in state["usage"]},
                "trace": [{"turn": turn, "content": res["content"], "reasoning": res["reasoning"],
                           "tool_calls": res["tool_calls"], "finish_reason": res["finish_reason"],
                           "forced_submit": forced}]}

    def tools_node(state: State) -> dict:
        tool_messages, results = [], []
        for c in state["pending"]:
            try:
                args = json.loads(c["arguments"] or "{}")
                if c["name"] == "submit_answer":
                    args = _number_steps(args)
                    problem = _check_answer(args)
                    print(f"      submit_answer -> {problem or 'accepted'}", flush=True)
                    if not problem:
                        return {"prediction": args, "pending": [],
                                "trace": [{"turn": state["turns"], "results": results}]}
                    out = {"error": f"invalid answer: {problem}. Fix it and call submit_answer again."}
                elif c["name"] in functions:
                    out = functions[c["name"]](args)
                else:  # a tool that does not exist, or was not given in this config
                    out = {"error": f"unknown tool '{c['name']}'; available: {sorted(functions) + ['submit_answer']}"}
            except Exception as ex:  # bad JSON arguments, tool crash: tell the model
                out = {"error": f"{type(ex).__name__}: {ex}"}
            results.append({"id": c["id"], "output": out})
            if isinstance(out, dict) and "_writer_text" in out:
                out = {k: v for k, v in out.items() if k != "_writer_text"}
            size = len(out) if isinstance(out, list) else ("error" if "error" in out else "ok")
            print(f"      {c['name']}({c['arguments'][:100]}) -> {size}", flush=True)
            tool_messages.append({"role": "tool", "tool_call_id": c["id"],
                                  "content": json.dumps(out, ensure_ascii=False)})
        return {"messages": tool_messages, "pending": [],
                "trace": [{"turn": state["turns"], "results": results}]}

    def nudge_node(state: State) -> dict:
        return {"messages": [{"role": "user", "content": "Utilise les outils ; rends la réponse avec submit_answer."}]}

    def after_model(state: State) -> str:
        if state["pending"]:
            return "tools"
        return "nudge" if state["turns"] < max_turns else END

    def after_tools(state: State) -> str:
        if state["prediction"] is not None or state["turns"] >= max_turns:
            return END
        return "model"

    graph = StateGraph(State)
    graph.add_node("model", model_node)
    graph.add_node("tools", tools_node)
    graph.add_node("nudge", nudge_node)
    graph.add_edge(START, "model")
    graph.add_conditional_edges("model", after_model, ["tools", "nudge", END])
    graph.add_conditional_edges("tools", after_tools, ["model", END])
    graph.add_edge("nudge", "model")
    return graph.compile()


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool,
          extra: dict, max_turns: int = 15, turn_sleep: float = 0,
          max_input_tokens: int = None, call_retries: int = 5, tool_names: list = None) -> dict:
    """Runs the graph for one word. Returns {prediction, trace, usage, turns, finish}.
    Each model call is retried up to call_retries times (waits 30 s or turn_sleep,
    doubling each time); only then is the error raised (run.py retries the whole word)."""
    graph = build_graph(model, base_url, api_key, stream, extra, max_turns, turn_sleep,
                        max_input_tokens, call_retries, tool_names)
    start = {"messages": list(messages), "trace": [], "turns": 0, "forced": False, "sent": 0,
             "last_usage": {}, "usage": {"prompt_tokens": 0, "completion_tokens": 0},
             "pending": [], "prediction": None}
    # each turn is at most 2 graph steps (model + tools or nudge)
    final = graph.invoke(start, {"recursion_limit": 2 * max_turns + 5})

    # same trace as before: the tool results go with the model call that asked for them
    trace = []
    for entry in final["trace"]:
        if "results" in entry and trace and trace[-1]["turn"] == entry["turn"]:
            if entry["results"]:
                trace[-1]["results"] = entry["results"]
        else:
            trace.append(entry)
    if final["prediction"] is not None:
        finish = "forced_submit" if final["forced"] else "submitted"
    else:
        finish = "max_turns"
    return {"prediction": final["prediction"], "trace": trace, "usage": final["usage"],
            "turns": final["turns"], "finish": finish}


if __name__ == "__main__":
    # python -m src.agent : the graph as a Mermaid diagram (paste it on mermaid.live, or in the report)
    print(build_graph("m", "u", "k", False, {}).get_graph().draw_mermaid())