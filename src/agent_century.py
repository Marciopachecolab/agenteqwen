"""Century agent: the code moves through the centuries, and inside each century a small
ReAct loop lets the model apply rules one at a time, each step checked by check_step.

    latin -> century -> century -> ... -> finish

    latin    as in agent_steps.py: latin_form gives the analyses, the model picks the form.
    century  one per century that has rules, in order. A fresh conversation each time: the
             model sees the CURRENT form and the century's rules not used yet, and has 2 tools:
               apply_rule(rule_id, new_form, explanation)
                   the code runs check_step(current form, new_form, rule_id). Accepted: the
                   step is recorded (dated by its rule) and becomes the current form.
                   Rejected: the problems go back to the model, which can try again.
               done_century()   the model is done with this century.
             A rule rejected MAX_REJECTS times is blocked for this century; the others stay open.
             The century also ends when every rule left is blocked, or after
             (number of rules + EXTRA_CALLS) tool calls, so a stuck model cannot block the run.
    finish   the answer is built by the code from ACCEPTED steps only.

Compared with agent_steps.py (one answer per century, nothing checked), the model can
correct itself with check_step's feedback. Used by run.py when a config has "agent": "century".
"""

import json
import time

from .agent import _call_with_retry, _fn
from .agent_steps import LATIN_SCHEMA, _year, brackets, centuries, century_label, rules_for
from .tools.check import check_step
from .tools.latin import latin_form
from .tools.rules import BY_ID

EXTRA_CALLS = 5   # tool calls allowed per century, on top of one per rule
MAX_REJECTS = 3   # rejections of the same rule before it is blocked for the century

TOOLS = [
    _fn("apply_rule",
        "Applique UNE règle de la liste à la forme actuelle. Le code vérifie le pas avec check_step : "
        "s'il est accepté, new_form devient la forme actuelle ; sinon tu reçois les problèmes et tu peux corriger.",
        {"rule_id": {"type": "string", "description": "identifiant d'une règle de la liste"},
         "new_form": {"type": "string", "description": "la forme ENTIÈRE du mot après ce seul changement, "
                                                       "en Bourciez, entre crochets, avec l'accent"},
         "explanation": {"type": "string", "description": "pourquoi les conditions de la règle sont remplies"}},
        ["rule_id", "new_form", "explanation"]),
    _fn("done_century", "Aucune autre règle de ce siècle ne s'applique à la forme actuelle : passe au siècle suivant.",
        {}, []),
]


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool, extra: dict,
          word: str, turn_sleep: float = 0, call_retries: int = 5) -> dict:
    system = messages[0]["content"]
    trace, usage = [], {"prompt_tokens": 0, "completion_tokens": 0}

    def ask(msgs, label, **kw):
        if trace and turn_sleep:
            time.sleep(turn_sleep)
        print(f"    {label}: waiting for the model...", end="", flush=True)
        t0 = time.time()
        res = _call_with_retry(call_retries, max(turn_sleep, 30), model=model, base_url=base_url,
                               messages=msgs, api_key=api_key, stream=stream, extra=extra, **kw)
        u = res.get("usage") or {}
        for k in usage:
            usage[k] += u.get(k) or 0
        print(f" {time.time() - t0:.0f} s, {u.get('prompt_tokens', '?')} tokens in, "
              f"{u.get('completion_tokens', '?')} out", flush=True)
        return res

    # ---------- latin ----------
    etymon = word.split(" > ")[0]
    analyses = latin_form(etymon)
    user = (f"Mot : {word}.\n\nAnalyses de l'étymon par l'outil latin_form (il peut se tromper) :\n"
            f"{json.dumps(analyses, ensure_ascii=False)}\n\n"
            "Choisis la bonne analyse et donne la forme latine en alphabet de Bourciez, entre crochets, "
            "avec l'accent tonique (latin_form), et justifie la place de l'accent (accent_justification).")
    res = ask([{"role": "system", "content": system}, {"role": "user", "content": user}], "latin",
              schema=LATIN_SCHEMA)
    trace.append({"node": "latin", "user": user, "content": res["content"], "reasoning": res["reasoning"]})
    try:
        latin = json.loads(res["content"])
    except (json.JSONDecodeError, TypeError):
        latin = None
    if not latin or not latin.get("latin_form"):
        latin = {"latin_form": analyses[0]["latin_form"] if analyses else f"[{etymon}]", "accent_justification": ""}
    form = latin["latin_form"] = brackets(latin["latin_form"])
    print(f"      Latin form: {form}  (tool gave: {', '.join(a['latin_form'] for a in analyses) or 'nothing'})", flush=True)

    # ---------- centuries ----------
    steps, used = [], set()
    for start, end in centuries():
        rules = rules_for(start, end, used)
        if not rules:
            continue
        label = century_label(start)
        intro = (f"Mot : {word}.\nPériode : {label} ({start}–{end}).\nForme actuelle : {form}\n\n"
                 f"Règles de ce siècle :\n{json.dumps(rules, ensure_ascii=False, indent=1)}\n\n"
                 "Pour chaque règle, vérifie si ses conditions sont remplies par la forme ACTUELLE. "
                 "Applique les règles qui s'appliquent, une par une, dans l'ordre, avec apply_rule. "
                 "Si un pas est refusé, lis les problèmes et corrige la forme (ou choisis une autre règle). "
                 "Quand plus aucune règle de ce siècle ne s'applique, appelle done_century.")
        msgs = [{"role": "system", "content": system}, {"role": "user", "content": intro}]
        calls, max_calls, applied, done = 0, len(rules) + EXTRA_CALLS, [], False
        rejects, blocked = {}, set()  # rejections per rule; rules blocked for this century

        def left():
            return [r["id"] for r in rules if r["id"] not in blocked]

        print(f"    {label}: {len(rules)} rules, form {form}", flush=True)
        while not done and calls < max_calls and left():
            res = ask(msgs, f"  {label}", schema=None, tools=TOOLS, tool_choice="required")
            entry = {"node": label, "content": res["content"], "reasoning": res["reasoning"],
                     "tool_calls": res["tool_calls"], "results": []}
            trace.append(entry)
            if not res["tool_calls"]:
                print(f"      no tool call; text: {(res['content'] or '')[:150]!r}", flush=True)
                break
            msgs.append({"role": "assistant", "content": res["content"] or None, "tool_calls": [
                {"id": c["id"], "type": "function", "function": {"name": c["name"], "arguments": c["arguments"]}}
                for c in res["tool_calls"]]})
            for c in res["tool_calls"]:
                calls += 1
                try:
                    args = json.loads(c["arguments"] or "{}")
                except json.JSONDecodeError:
                    args = None
                if c["name"] == "done_century":
                    out, done = {"ok": True, "message": "siècle terminé"}, True
                elif c["name"] != "apply_rule" or not isinstance(args, dict):
                    out = {"ok": False, "problems": ["appel invalide : utilise apply_rule ou done_century"]}
                    print(f"      invalid call: {c['name']}({(c['arguments'] or '')[:100]})", flush=True)
                else:
                    rid, new = args.get("rule_id", ""), brackets(args.get("new_form", ""))
                    if rid in blocked:
                        out = {"ok": False, "problems": [f"'{rid}' est bloquée pour ce siècle (trop de refus) : "
                                                         "choisis une autre règle ou appelle done_century"]}
                        verdict = "ignored: rule already blocked"
                    elif rid not in {r["id"] for r in rules}:
                        out = {"ok": False, "problems": [f"'{rid}' n'est pas une règle de ce siècle "
                                                         "(ou elle a déjà été appliquée)"]}
                        verdict = "ignored: not a rule of this century, or already applied"
                    else:
                        out = check_step(form, new, rid)
                        if out["ok"]:
                            r = BY_ID[rid]
                            steps.append({"step": len(steps) + 1, "date": r["date_label"],
                                          "period": {"start": max(start, _year(r["date_start"])),
                                                     "end": min(end, _year(r["date_end"]))},
                                          "form": new,
                                          "explanation": f"{r['name']} ({rid}) : {args.get('explanation', '')}"})
                            form = new
                            used.add(rid)
                            applied.append(rid)
                            rules = [x for x in rules if x["id"] != rid]
                            out = {**out, "forme_actuelle": form}
                            verdict = "accepted" + (f" (warning: {out['warnings'][0]})" if out["warnings"] else "")
                        else:
                            rejects[rid] = rejects.get(rid, 0) + 1
                            verdict = (f"REJECTED ({rejects[rid]}/{MAX_REJECTS} for this rule)\n          "
                                       + "\n          ".join(out["problems"]))
                            if rejects[rid] >= MAX_REJECTS:
                                blocked.add(rid)
                                out["problems"].append(f"'{rid}' est maintenant bloquée pour ce siècle : "
                                                       "passe à une autre règle")
                                verdict += "\n          -> rule blocked for this century"
                        out["regles_restantes"] = left()
                    print(f"      apply_rule({rid}) {new} -> {verdict}", flush=True)
                    if out.get("diff"):
                        print(f"          change: {out['diff']}", flush=True)
                entry["results"].append({"id": c["id"], "output": out})
                msgs.append({"role": "tool", "tool_call_id": c["id"], "content": json.dumps(out, ensure_ascii=False)})
                if done or calls >= max_calls:
                    break
        why = ("done" if done else "no rule left" if not left() else
               "max calls" if calls >= max_calls else "no tool call")
        print(f"      end of {label} ({why}); applied: {applied or 'none'}; form now {form}", flush=True)

    print(f"    final: {form}  ({len(steps)} steps)", flush=True)
    prediction = {**latin, "steps": steps, "final_form": form}
    return {"prediction": prediction, "trace": trace, "usage": usage, "turns": len(trace), "finish": "completed"}
