"""How well the model chooses the rules: refusal rate and recovery rate of apply_rule (Loops 5 and 6).

    python -m src.rule_choice                              every run on dev that used apply_rule
    python -m src.rule_choice qwen8b_agent-period-write    Loop 4: the rules given to write_form,
                                                           checked afterwards with the same code

Refusal rate   refused calls / calls with a rule of the table. Unknown rules are counted apart.
Recovery rate  after a refusal, the next call made in a LATER turn (the model has then read the
               refusal): another valid rule (= recovered), another refused rule, the same rule
               again, or no other call (gave up). A refused call followed by the same rule is
               never a recovery, even if it is accepted the second time.
Lost turns     the same period asked again, and a rule refused again on the same form (does the
               model forget what it did?).
For Loop 4, only the written form is known, not the word's history (Latin lengths no longer
written, origin of a sound), so its refusal rate is approximate. No recovery rate: nothing was refused.
"""

import argparse
import json
from collections import Counter

from .rule_engine import SKIPPED, parse
from .run import AGENTS, RUNS
from .tools.derivation import refusal, run_rule
from .tools.rules import BY_ID

VALID = ("applied", "no_visible_change")


def calls_of(rec: dict) -> list:
    """[(turn, rule id, outcome)]: outcome is applied, no_visible_change, sound_not_in_word,
    conditions_not_met, unknown_rule or other_error."""
    out = []
    for t in rec.get("trace") or []:
        results = {r["id"]: r["output"] for r in t.get("results") or []}
        for c in t.get("tool_calls") or []:
            if c["name"] not in ("apply_rule", "write_form"):
                continue
            try:
                args = json.loads(c["arguments"] or "{}")
                rid = args["rule_id"]
            except (json.JSONDecodeError, KeyError, TypeError):
                out.append((t["turn"], None, "other_error"))
                continue
            res = results.get(c["id"])
            if rid not in BY_ID:
                outcome = "unknown_rule"
            elif rid in SKIPPED or not isinstance(res, dict):
                outcome = "other_error"
            elif c["name"] == "write_form":
                try:
                    forms, _ = run_rule(rid, parse(args["current_form"]), rec["input"]["etymon"])
                    outcome = "applied" if forms is not None else refusal(rid, args["current_form"])["reason"]
                except Exception:      # a form the code cannot read
                    outcome = "other_error"
            elif res.get("status") == "refused":
                outcome = res["reason"]
            else:
                outcome = res.get("status", "other_error")
            out.append((t["turn"], rid, outcome))
    return out


def recovery(calls: list) -> Counter:
    after = Counter()
    for turn, rid, outcome in calls:
        if outcome not in ("sound_not_in_word", "conditions_not_met"):
            continue
        nxt = next((c for c in calls if c[0] > turn), None)
        if nxt is None:
            after["gave up"] += 1
        elif nxt[1] == rid:
            after["same rule"] += 1
        else:
            after["valid rule" if nxt[2] in VALID else "another refused or unknown rule"] += 1
    return after


def lost_turns(rec: dict) -> Counter:
    out, periods, refused = Counter(), set(), set()
    for t in rec.get("trace") or []:
        results = {r["id"]: r["output"] for r in t.get("results") or []}
        for c in t.get("tool_calls") or []:
            try:
                args = json.loads(c["arguments"] or "{}")
            except json.JSONDecodeError:
                continue
            if c["name"] == "rules_in_period":
                period = (args.get("date_from"), args.get("date_to"))
                out["period calls"] += 1
                out["same period again"] += period in periods
                periods.add(period)
            elif c["name"] == "apply_rule":
                status = (results.get(c["id"]) or {}).get("status")
                if status == "refused":
                    out["refused again"] += args["rule_id"] in refused
                    refused.add(args["rule_id"])
                elif status == "applied":
                    refused.clear()
    return out


def pct(n: int, total: int) -> str:
    return f"{n}/{total} ({100 * n / total:.0f}%)" if total else "-"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("configs", nargs="*", help="names of runs (default: all the runs with apply_rule)")
    ap.add_argument("--split", default="dev")
    args = ap.parse_args()
    for folder in [f for group in AGENTS for f in sorted((RUNS / group).glob("*/"))]:
        if args.configs and folder.name not in args.configs:
            continue
        outcomes, after, lost, words, loop4, tokens = Counter(), Counter(), Counter(), 0, False, 0
        for path in sorted(folder.glob(f"{args.split}_responses*.jsonl")):
            recs = {r["id"]: r for r in map(json.loads, path.read_text(encoding="utf-8").splitlines())}
            for rec in recs.values():     # the last answer of each word, as in run.py
                names = {c["name"] for t in rec.get("trace") or [] for c in t.get("tool_calls") or []}
                if "write_form" in names:
                    loop4 = True
                calls = calls_of(rec)
                words += 1
                lost.update(lost_turns(rec))
                tokens += (rec.get("usage") or {}).get("prompt_tokens") or 0
                outcomes.update(o for _, _, o in calls)
                after.update(recovery(calls))
        if not outcomes or (loop4 and not args.configs):
            continue
        refused = outcomes["sound_not_in_word"] + outcomes["conditions_not_met"]
        known = refused + sum(outcomes[k] for k in VALID)
        print(f"\n{folder.name} ({words} words)")
        print(f"  refusal rate: {pct(refused, known)}"
              f"  [sound not in the word {outcomes['sound_not_in_word']}, conditions not met {outcomes['conditions_not_met']}]"
              + ("  (checked afterwards, approximate)" if loop4 else ""))
        print(f"  accepted: {outcomes['applied']}" + (f", no visible change: {outcomes['no_visible_change']}" if not loop4 else "")
              + f" | unknown rule: {outcomes['unknown_rule']}, other errors: {outcomes['other_error']}")
        if not loop4:
            print(f"  recovery rate: {pct(after['valid rule'], refused)}"
                  f"  [{', '.join(f'{k} {v}' for k, v in after.most_common()) or 'no refusal'}]")
            print(f"  lost turns: same period again {pct(lost['same period again'], lost['period calls'])},"
                  f" rule refused again on the same form {lost['refused again']}")
            print(f"  tokens read per word: {tokens / words / 1000:.1f}k")


if __name__ == "__main__":
    main()

