"""Team agent: the code moves through the centuries, and inside each century three agents with
one question each work together. What happens inside a century depends on their answers.

    selector -> reviewer -- yes -> writer -> new form -> back to the selector
                   '------- no, because ... -------------> back to the selector
    the selector answers "aucune" -> next century

    selector  sees the form, facts about it, the history and the century's rules:
              which ONE rule applies next?
    reviewer  sees the form, the facts, the history and that ONE rule (not the other rules, not
              the selector's reasons): are all its conditions met, and for which sound?
    writer    sees the form, the rule and the sound: writes the new form. A ReAct loop: each
              form goes through check_step, and the problems come back to it.

The facts (stress, open/closed syllable, ...) are computed by the code (tools/facts.py).
A rule refused by the reviewer cannot be picked again until the form changes. A rule the
writer could not write is set aside for the century. Only steps accepted by check_step go into the answer.

Used by run.py when a config has "agent": "team". Optional config keys:
    "filter_rules": true      the code first removes the rules whose sounds are not in the form
                              (tools/rule_filter.py), so the selector sees a shorter list
    "thinking": ["writer"]    only these agents think (latin, selector, reviewer, writer); the
                              others run with reasoning_effort none. Default: "extra" decides for all
    "force_conditions": true  the reviewer must check at least one condition before it decides
                              (else it sometimes refuses a good rule without checking anything)
    "plan_century": true      the selector is asked once per century and gives the whole list of
                              rules that apply, in order; the reviewer and the writer then take
                              them one by one. It sees all the century's rules, even those that
                              need a sound created by an earlier one (k > k̮, then k̮ > t̮); with
                              "filter_rules", the code checks each rule when its turn comes.
"""

import copy
import json
import time

from .agent import _call_with_retry
from .agent_steps import LATIN_SCHEMA, _year, brackets, centuries, century_label, rules_for
from .tools.check import _key, _units, check_step
from .tools.facts import word_facts
from .tools.latin import latin_form
from .tools.rule_filter import can_apply
from .tools.rules import BY_ID

NONE = "aucune"
LENGTH = (" Les règles ne notent pas toujours la longueur : « á » dans une règle désigne aussi bien "
          "« ā́ » ou « ắ » dans le mot.")
WRITER_TRIES = 3     # forms the writer can propose for one rule
EXTRA_TURNS = 5      # selector turns allowed per century, on top of one per rule

SELECTOR = """
Ton seul rôle : choisir LA prochaine règle qui s'applique au mot, parmi les règles d'un siècle.
Une règle s'applique seulement si le mot contient le son qu'elle change ET si toutes ses conditions sont remplies. La plupart des règles ne concernent pas le mot. Si plusieurs règles s'appliquent, choisis celle qui vient en premier. Si aucune ne s'applique, réponds "aucune".""" + LENGTH

PLANNER = """
Ton seul rôle : donner la liste des règles d'un siècle qui s'appliquent au mot, dans l'ordre où elles s'appliquent.
Une règle s'applique seulement si le mot contient le son qu'elle change ET si toutes ses conditions sont remplies. La plupart des règles ne concernent pas le mot. Attention aux enchaînements : une règle peut s'appliquer au résultat d'une règle précédente de ta liste. Si aucune ne s'applique, donne une liste vide.""" + LENGTH

REVIEWER = """
Ton seul rôle : dire si UNE règle s'applique à un mot.
Décompose ses conditions et compare chacune aux faits sur le mot et aux étapes précédentes. Le mot doit aussi contenir le son que la règle change. Ne suppose rien qui ne soit pas dans les faits. Si une condition nécessaire manque, la règle ne s'applique pas.""" + LENGTH

WRITER = """
Ton seul rôle : écrire la forme du mot après UNE règle (new_form).
Change seulement le son indiqué, et recopie tout le reste à l'identique, y compris l'accent aigu sur la voyelle tonique. Si la voyelle tonique devient une diphtongue, l'accent reste sur l'élément indiqué par la règle.
Exemple : [mā́trę], règle « á > áa > áę » -> [máętrę].
Si la forme est refusée, lis les problèmes et propose une forme corrigée. Si la règle ne change rien à ce mot, mets possible à false.""" + LENGTH

REVIEW_SCHEMA = {
    "type": "object",
    "properties": {
        "conditions": {"type": "array", "items": {
            "type": "object",
            "properties": {"condition": {"type": "string"}, "fact": {"type": "string"}, "met": {"type": "boolean"}},
            "required": ["condition", "fact", "met"],
            "additionalProperties": False}},
        "reason": {"type": "string"},
        "applies": {"type": "boolean"},
        "sound": {"type": "string"},
    },
    "required": ["conditions", "reason", "applies", "sound"],
    "additionalProperties": False,
}

# Same, but the list of conditions cannot be empty.
REVIEW_SCHEMA_FORCED = copy.deepcopy(REVIEW_SCHEMA)
REVIEW_SCHEMA_FORCED["properties"]["conditions"]["minItems"] = 1

# The server enforces this format. (As a tool call, Qwen often left the new form out.)
WRITE_SCHEMA = {
    "type": "object",
    "properties": {"explanation": {"type": "string"}, "possible": {"type": "boolean"}, "new_form": {"type": "string"}},
    "required": ["explanation", "possible", "new_form"],
    "additionalProperties": False,
}


def _select_schema(ids: list) -> dict:
    """The rule id can only be one of the rules shown, or "aucune"."""
    return {"type": "object",
            "properties": {"reason": {"type": "string"}, "rule_id": {"type": "string", "enum": ids + [NONE]}},
            "required": ["reason", "rule_id"], "additionalProperties": False}


def _plan_schema(ids: list) -> dict:
    """A list of rules, each one of the rules shown; the list can be empty."""
    return {"type": "object",
            "properties": {"rules": {"type": "array", "items": {
                "type": "object",
                "properties": {"rule_id": {"type": "string", "enum": ids}, "reason": {"type": "string"}},
                "required": ["rule_id", "reason"], "additionalProperties": False}}},
            "required": ["rules"], "additionalProperties": False}


def _json(text):
    try:
        out = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return None
    return out if isinstance(out, dict) else None


def _in_form(sound: str, form: str) -> str:
    """The sound named by the reviewer if it is really in the form (stress and length ignored), else ''."""
    sound = (sound or "").strip().strip("[]`'\" ")
    keys, whole = [_key(u) for u in _units(sound)], [_key(u) for u in _units(form)]
    found = keys and any(whole[i:i + len(keys)] == keys for i in range(len(whole)))
    return sound if found else ""


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool, extra: dict,
          word: str, turn_sleep: float = 0, call_retries: int = 5,
          filter_rules: bool = False, thinking: list = None, force_conditions: bool = False,
          plan_century: bool = False) -> dict:
    """Same arguments and result shape as agent_steps.solve, plus the options above."""
    system = messages[0]["content"]
    trace, usage = [], {"prompt_tokens": 0, "completion_tokens": 0}

    def settings(label: str) -> dict:
        """The request parameters of one agent: does it think, and the longest silence accepted."""
        params = dict(extra or {})
        if thinking is not None:
            params.pop("reasoning_effort", None)
            if label not in thinking:
                params["reasoning_effort"] = "none"
        # without thinking, the model answers in seconds
        return {"extra": params, "timeout": 60 if params.get("reasoning_effort") == "none" else 300}

    def ask(label: str, msgs: list, **kw) -> dict:
        """One model call, logged in the trace; returns call()'s result."""
        if trace and turn_sleep:
            time.sleep(turn_sleep)
        print(f"      {label}: waiting for the model...", end="", flush=True)
        t0 = time.time()
        res = _call_with_retry(call_retries, max(turn_sleep, 30), model=model, base_url=base_url,
                               messages=msgs, api_key=api_key, stream=stream,
                               **settings(label), **kw)
        u = res.get("usage") or {}
        for k in usage:
            usage[k] += u.get(k) or 0
        print(f" {time.time() - t0:.0f} s, {u.get('completion_tokens', '?')} tokens out", flush=True)
        trace.append({"node": label, "input": msgs[-1].get("content"), "content": res["content"],
                      "reasoning": res["reasoning"], "tool_calls": res["tool_calls"],
                      "finish_reason": res["finish_reason"], "usage": u})
        return res

    def ask_json(label: str, role: str, user: str, schema: dict):
        """A question answered in JSON, asked once more if the JSON is broken or if a list that
        must not be empty (minItems) is empty; None if it fails twice."""
        needed = [k for k, v in schema["properties"].items() if v.get("minItems")]
        msgs = [{"role": "system", "content": system + "\n" + role}, {"role": "user", "content": user}]
        for _ in range(2):
            answer = _json(ask(label, msgs, schema=schema)["content"])
            if answer and all(k in answer for k in schema["required"]):
                if all(answer[k] for k in needed):
                    return answer
                print("        no condition checked: asked again", flush=True)
                msgs = msgs[:2] + [{"role": "assistant", "content": json.dumps(answer, ensure_ascii=False)},
                                   {"role": "user", "content": "Tu as conclu sans rien vérifier : la liste "
                                    f"{', '.join(needed)} est vide. Compare d'abord chaque condition aux faits, puis conclus."}]
                continue
            print("        invalid answer", flush=True)
        return None

    # ---------- latin ----------
    etymon, french = word.split(" > ")
    analyses = latin_form(etymon)
    latin = ask_json("latin", "", f"Mot : {word}.\n\nAnalyses de l'étymon par l'outil latin_form (il peut se tromper) :\n"
                     f"{json.dumps(analyses, ensure_ascii=False)}\n\n"
                     "Choisis la bonne analyse et donne la forme latine en alphabet de Bourciez, entre crochets, "
                     "avec l'accent tonique (latin_form), et justifie la place de l'accent (accent_justification).",
                     LATIN_SCHEMA)
    if not latin or not latin["latin_form"]:  # fall back on the tool's first analysis
        latin = {"latin_form": analyses[0]["latin_form"] if analyses else f"[{etymon}]", "accent_justification": ""}
    form = latin["latin_form"] = brackets(latin["latin_form"])
    print(f"    Latin form: {form}  (tool gave: {', '.join(a['latin_form'] for a in analyses) or 'nothing'})", flush=True)

    steps, used, history = [], set(), form

    def about_word(label: str) -> str:
        return (f"Siècle : {label}\nMot actuel : {form}\n\nFaits sur le mot :\n{word_facts(form)}\n\n"
                f"Étapes précédentes : {history if steps else 'aucune (forme latine)'}\n\n")

    def write(rule: dict, sound: str):
        """The writer's loop: (new form, explanation), or None."""
        msgs = [{"role": "system", "content": system + "\n" + WRITER},
                {"role": "user", "content": f"Mot actuel : {form}\nRègle {rule['id']} ({rule['name']}) : {rule['change']}\n"
                                            f"Conditions : {rule['conditions']}\n"
                                            + (f"Son à changer : {sound}\n" if sound else "") + "\n"
                                            "Écris la forme entière du mot après cette règle, en Bourciez, entre crochets "
                                            "(new_form), et explique en une phrase le phénomène et pourquoi il "
                                            "s'applique ici (explanation)."}]
        for n in range(1, WRITER_TRIES + 1):
            res = ask("writer", msgs, schema=WRITE_SCHEMA)
            answer = _json(res["content"]) or {}
            if answer.get("possible") is False:
                print(f"        gave up: {answer.get('explanation', '')}", flush=True)
                return None
            if len((answer.get("new_form") or "").split()) > 1:
                new, out = "(a sentence)", {"ok": False, "warnings": [], "problems": [
                    "new_form doit contenir seulement la forme du mot, sans flèche ni commentaire"]}
            elif answer.get("new_form"):
                new = brackets(answer["new_form"])
                out = check_step(form, new, rule["id"])
            else:
                new, out = "(no form)", {"ok": False, "problems": ["new_form est vide"], "warnings": []}
            trace[-1]["check"] = out
            if out["ok"]:
                print(f"        {form} -> {new}  accepted"
                      + (f" (warning: {out['warnings'][0]})" if out["warnings"] else ""), flush=True)
                return new, answer.get("explanation") or ""
            print(f"        {form} -> {new}  REJECTED ({n}/{WRITER_TRIES})\n          "
                  + "\n          ".join(out["problems"]), flush=True)
            msgs += [{"role": "assistant", "content": res["content"] or ""},
                     {"role": "user", "content": f"Forme refusée : {json.dumps(out, ensure_ascii=False)}\n"
                                                 f"Repars de {form} et propose une forme corrigée."}]
        return None

    def open_rules(start: int, end: int, out: set) -> list:
        """The century's rules still possible for the current form."""
        return [r for r in rules_for(start, end, used | out) if not filter_rules or can_apply(r["id"], form)]

    def make_plan(label: str, rules: list):
        """The selector's list for the whole century: rule ids in order, or None if it failed."""
        answer = ask_json("selector", PLANNER,
                          f"{about_word(label)}Le mot donnera « {french} » en ancien français.\n\n"
                          f"Règles de ce siècle :\n{json.dumps(rules, ensure_ascii=False, indent=1)}\n\n"
                          "Quelles règles s'appliquent pendant ce siècle, dans l'ordre ? (rules : rule_id et reason)",
                          _plan_schema([r["id"] for r in rules]))
        if answer is None:
            return None
        ids, known = [], {r["id"] for r in rules}
        for item in answer["rules"]:
            if item.get("rule_id") in known and item["rule_id"] not in ids:
                ids.append(item["rule_id"])
                print(f"        plans {item['rule_id']}: {item.get('reason', '')[:150]}", flush=True)
        return ids

    # ---------- centuries ----------
    for start, end in centuries():
        label = century_label(start)
        blocked, refused = set(), {}   # rules the writer failed on; rule -> the reviewer's reason, for this form
        turns, max_turns = 0, len(rules_for(start, end, used)) + EXTRA_TURNS
        applied, why = [], "max turns"
        print(f"\n    === {label}: {max_turns - EXTRA_TURNS} rules"
              + (f", {len(open_rules(start, end, set()))} possible" if filter_rules else "") + f", form {form}", flush=True)
        plan = None
        if plan_century:
            century_rules = rules_for(start, end, used)
            # a chain needs a first rule: if none is possible now, no need to ask
            plan = make_plan(label, century_rules) if open_rules(start, end, set()) else []
            if plan is None:
                why, max_turns = "selector failed", 0
        while turns < max_turns:
            if plan_century:
                if not plan:
                    why = "end of the plan"
                    break
                turns += 1
                rid = plan.pop(0)
                if filter_rules and not can_apply(rid, form):
                    print(f"        {rid} skipped: its sound is not in {form}", flush=True)
                    continue
                print(f"        next in the plan: {rid}", flush=True)
                rules = century_rules
            else:
                rules = open_rules(start, end, blocked | set(refused))
                if not rules:
                    why = "no rule left"
                    break
                turns += 1
                said_no = "".join(f"- {rid} : {reason}\n" for rid, reason in refused.items())
                choice = ask_json("selector", SELECTOR,
                                  f"{about_word(label)}Le mot donnera « {french} » en ancien français.\n\n"
                                  f"Règles de ce siècle :\n{json.dumps(rules, ensure_ascii=False, indent=1)}\n\n"
                                  + (f"Règles déjà refusées pour ce mot :\n{said_no}\n" if said_no else "")
                                  + "Quelle règle s'applique maintenant ? (rule_id, ou \"aucune\")",
                                  _select_schema([r["id"] for r in rules]))
                if choice is None:
                    why = "selector failed"
                    break
                rid = choice["rule_id"]
                print(f"        picks {rid}: {choice['reason'][:150]}", flush=True)
                if rid == NONE:
                    why = "selector: no other rule"
                    break
                if rid not in {r["id"] for r in rules}:
                    continue  # the server did not enforce the list of ids

            rule = BY_ID[rid]
            shown = next(r for r in rules if r["id"] == rid)
            review = ask_json("reviewer", REVIEWER,
                              f"{about_word(label)}Règle : {rid} ({rule['name']})\nChangement : {rule['change']}\n"
                              f"Conditions : {rule['conditions']}\nDate : {rule['date_label']}\n"
                              + (f"Exemple : {shown['example']}\n" if shown.get("example") else "")
                              + "\nCette règle s'applique-t-elle au mot actuel ? Vérifie les conditions une par une "
                              "(conditions), conclus (reason, applies), et donne le son que la règle change, tel qu'il est"
                              " dans le mot ACTUEL, AVANT le changement, sans autre texte (sound).",
                              REVIEW_SCHEMA_FORCED if force_conditions else REVIEW_SCHEMA)
            if review is None:
                refused[rid] = "pas de réponse"
                continue
            sound = _in_form(review["sound"], form)
            for c in review["conditions"]:
                print(f"          {'yes' if c.get('met') else 'NO '} {c.get('condition', '')} ({c.get('fact', '')})", flush=True)
            print(f"        {'APPLIES to ' + (sound or '?') if review['applies'] else 'REFUSED'}: "
                  f"{review['reason'][:200]}", flush=True)
            if not review["applies"]:
                refused[rid] = review["reason"]
                continue

            written = write(rule, sound)
            if written is None:
                blocked.add(rid)
                print(f"        {rid} set aside for this century", flush=True)
                continue
            form, explanation = written
            steps.append({"step": len(steps) + 1, "date": rule["date_label"],
                          "period": {"start": max(start, _year(rule["date_start"])), "end": min(end, _year(rule["date_end"]))},
                          "form": form, "explanation": f"{rule['name']} ({rid}) : {explanation}"})
            history += f" → {form} ({rid}, {label})"
            used.add(rid)
            applied.append(rid)
            refused.clear()  # the form changed: a refused rule may apply now
        print(f"    end of {label} ({why}); applied: {', '.join(applied) or 'none'}; form now {form}", flush=True)

    print(f"\n    final: {form}  ({len(steps)} steps, {len(trace)} calls)", flush=True)
    return {"prediction": {**latin, "steps": steps, "final_form": form}, "trace": trace, "usage": usage,
            "turns": len(trace), "finish": "completed"}
