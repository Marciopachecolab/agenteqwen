"""Isolated V3 writer using the rules_v3.csv catalog.

The existing V1 and V2 agents are not modified. Unverified condition filters and
jury-derived few-shot examples are intentionally disabled; the only optional
filters are certain ones: sound presence and the validator's own position checks.
"""

import json
import re
import time
import unicodedata
from typing import Any

from .agent_steps import LATIN_SCHEMA, _year, brackets, century_label
from .client import call_generate_raw
from .tools.facts import word_facts
from .tools.latin_v3 import latin_form
from .tools.check_v3 import position_possible
from .tools.rules_v3 import BY_ID, SHA256, can_apply, centuries, order_chosen, origin_applied, rules_for
from .writer_experimental import write_rule


CLASSIFIER = """
Ton seul rôle : dire QUELLES règles d'un siècle s'appliquent au mot actuel, dans l'ordre.
Une règle s'applique si le mot contient le son qu'elle change et si ses conditions sont remplies.
La plupart des règles ne concernent pas le mot. Une règle peut s'appliquer au résultat d'une
règle précédente de ta liste. Ne donne que des règles de la liste fournie.
Si aucune ne s'applique, renvoie une liste vide.
Les règles ne notent pas toujours la longueur : « á » dans une règle désigne aussi bien
« ā́ » ou « ắ » dans le mot."""

MAX_CLASSIFY_RETRY = 2

# Bounded copy: an unbounded justification can use up num_predict (shared schema untouched).
LATIN_SCHEMA_V3 = {
    **LATIN_SCHEMA,
    "properties": {
        "latin_form": {"type": "string"},
        "accent_justification": {"type": "string", "maxLength": 200},
    },
}


def _messages_to_prompt(messages: list) -> str:
    """Flatten the messages for Ollama's raw generate endpoint."""
    return "\n\n".join(message.get("content") or "" for message in messages if message.get("content"))


def _call_raw_with_retry(retries: int, sleep: float, **kwargs) -> dict:
    """Call Ollama with bounded retries for transport errors."""
    last = None
    for index in range(max(1, retries)):
        try:
            return call_generate_raw(timeout=max(sleep, 30), **kwargs)
        except Exception as exc:
            last = exc
            if index + 1 < retries:
                time.sleep(sleep * (index + 1))
    raise last if last is not None else RuntimeError("no model call attempted")


def _classify_schema(ids: list) -> dict:
    """Constrain classifier answers to the rule IDs in the current pool."""
    return {
        "type": "object",
        "properties": {
            "rules": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "rule_id": {"type": "string", "enum": ids},
                        "reason": {"type": "string", "maxLength": 120},
                    },
                    "required": ["rule_id", "reason"],
                    "additionalProperties": False,
                },
            },
        },
        "required": ["rules"],
        "additionalProperties": False,
    }


def _json(text: str) -> dict | None:
    """Parse a JSON object, treating invalid or non-object output as absent."""
    try:
        answer = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        return None
    return answer if isinstance(answer, dict) else None


# Léonard ch. 1 transcription: n before k, g is the velar [ṅ]; consonantal u after k, g
# is w (QUATTUOR [kwáttuor], LINGUA [líṅgwa]). latin_form writes nk and ku̯ instead.
_LATIN_FIXES = (
    ("n > ṅ", re.compile(r"n(?=[kg])"), "n\u0307"),
    ("ku̯ > kw", re.compile("ku\u032f"), "kw"),
    ("gu̯ > gw", re.compile("gu\u032f"), "gw"),
)


def normalize_latin(form: str) -> tuple[str, list[str]]:
    """Apply the chapter-1 transcription rules; return the form and the fixes applied."""
    text = unicodedata.normalize("NFD", form)
    applied = []
    for name, pattern, replacement in _LATIN_FIXES:
        text, count = pattern.subn(replacement, text)
        if count:
            applied.append(name)
    return unicodedata.normalize("NFC", text), applied


def applicable(rule_id: str, form: str) -> bool:
    """Keep a rule unless its sounds are absent or its position check fails everywhere."""
    return can_apply(rule_id, form) and position_possible(rule_id, form)


def solve(
    messages: list,
    model: str,
    base_url: str,
    api_key: str,
    stream: bool,
    extra: dict,
    word: str,
    turn_sleep: float = 0,
    call_retries: int = 5,
    filter_rules: bool = False,
    jury_corpus: str | None = None,
    jury_k: int = 0,
    exclude_split: str | None = None,
    best_of_n: int = 1,
) -> dict:
    """Run one derivation with the isolated writer and without unverified gates.

    The optional arguments match the existing boost dispatcher. filter_rules
    enables only certain filters: the rule's sounds are present (rules_v3.can_apply)
    and its position check passes somewhere (check_v3.position_possible), judged
    again on the current form before each rule is written.
    Corpus examples are rejected rather than silently enabled; only one run is
    supported so that an experiment cannot accidentally launch best-of-N.
    """
    if jury_corpus or jury_k:
        raise ValueError("few-shot corpus examples are disabled in this experiment")
    if best_of_n != 1:
        raise ValueError("this writer experiment supports best_of_n=1 only")

    system = messages[0]["content"]
    etymon, _ = word.split(" > ", 1)
    trace: list[dict[str, Any]] = []
    usage = {"prompt_tokens": 0, "completion_tokens": 0}
    diagnostics: dict[str, Any] = {
        "rules_source": "src/tools/rules_v3.csv",
        "rules_sha256": SHA256,
        "rule_filters": "sound_presence+position" if filter_rules else "disabled",
        "fewshot": "disabled",
        "check_step_rejections_total": 0,
        "writer_outcomes": {},
        "classifier_pool_sizes": [],
        "classifier_chosen_counts": [],
        "reordered_periods": [],
        "classifier_invalid_responses": 0,
        "classifier_failed_periods": [],
        "tokens_by_node": {},
        "truncated_nodes": 0,
        "context_budget_warnings": 0,
    }
    num_predict = (extra or {}).get("num_predict", 700)
    num_ctx = (extra or {}).get("num_ctx", 2048)

    def ask(label: str, conversation: list, **kwargs) -> dict:
        """Call the model once and retain the exact prompt and response."""
        if trace and turn_sleep:
            time.sleep(turn_sleep)
        print(f"      {label}: waiting for the model (raw generate)...", end="", flush=True)
        started = time.time()
        prompt = _messages_to_prompt(conversation)
        result = _call_raw_with_retry(
            call_retries,
            max(turn_sleep, 5),
            model=model,
            base_url=base_url,
            prompt=prompt,
            schema=kwargs.get("schema"),
            api_key=api_key,
            extra=extra,
        )
        counts = result.get("usage") or {}
        for key in usage:
            usage[key] += counts.get(key) or 0
        node = diagnostics["tokens_by_node"].setdefault(
            label, {"prompt_tokens": 0, "completion_tokens": 0, "calls": 0}
        )
        node["prompt_tokens"] += counts.get("prompt_tokens") or 0
        node["completion_tokens"] += counts.get("completion_tokens") or 0
        node["calls"] += 1
        output_tokens = counts.get("completion_tokens") or 0
        if result.get("finish_reason") == "length" or output_tokens >= int(num_predict) * 0.95:
            diagnostics["truncated_nodes"] += 1
        if (counts.get("prompt_tokens") or 0) + int(num_predict) > int(num_ctx):
            diagnostics["context_budget_warnings"] += 1
        print(
            f" {time.time() - started:.0f} s, {output_tokens} tokens out, "
            f"finish={result.get('finish_reason')}",
            flush=True,
        )
        trace.append({
            "node": label,
            "input": prompt,
            "content": result.get("content") or "",
            "reasoning": result.get("reasoning"),
            "finish_reason": result.get("finish_reason"),
            "usage": counts,
        })
        return result

    def ask_json(label: str, role: str, user: str, schema: dict, retries: int = 1) -> dict | None:
        """Request one JSON object, retrying invalid responses."""
        conversation = [
            {"role": "system", "content": system + ("\n" + role if role else "")},
            {"role": "user", "content": user},
        ]
        for _ in range(max(1, retries)):
            answer = _json(ask(label, conversation, schema=schema).get("content") or "")
            valid = answer is not None and all(key in answer for key in schema["required"])
            if valid and answer is not None and label == "classifier":
                choices = schema["properties"]["rules"]["items"]["properties"]["rule_id"]["enum"]
                items = answer["rules"]
                valid = isinstance(items, list) and all(
                    isinstance(item, dict)
                    and isinstance(item.get("rule_id"), str)
                    and item["rule_id"] in choices
                    and isinstance(item.get("reason"), str)
                    for item in items
                )
            elif valid and answer is not None and label == "latin":
                valid = all(isinstance(answer[key], str) for key in schema["required"])
            if valid:
                return answer
            if label == "classifier":
                diagnostics["classifier_invalid_responses"] += 1
            print("        invalid answer, asking again", flush=True)
        return None

    analyses = latin_form(etymon)
    latin = ask_json(
        "latin",
        "",
        f"Mot : {word}.\n\nAnalyses de l'étymon par latin_form (il peut se tromper) :\n"
        f"{json.dumps(analyses, ensure_ascii=False)}\n\n"
        "Choisis la bonne analyse et donne la forme latine en Bourciez, entre crochets, "
        "avec l'accent tonique (latin_form), et justifie l'accent (accent_justification).",
        LATIN_SCHEMA_V3,
    )
    if not latin or not latin.get("latin_form"):
        latin = {
            "latin_form": analyses[0]["latin_form"] if analyses else f"[{etymon}]",
            "accent_justification": "",
        }
    form, fixes = normalize_latin(brackets(latin["latin_form"]))
    latin["latin_form"] = form
    diagnostics["latin_normalized"] = fixes
    print(f"    Latin form: {form}", flush=True)
    steps: list[dict[str, Any]] = []
    used: set[str] = set()
    # (rule, exact form) pairs the writer already failed on: in the dev run cc75a685,
    # 65 repeats of such a pair never succeeded. A new form gives the rule a new chance.
    failed: set[tuple[str, str]] = set()

    for start, end in centuries():
        label = century_label(start)
        # Examples in the source rules have not been checked against both datasets.
        pool = [
            {key: value for key, value in rule.items() if key != "example"}
            for rule in rules_for(start, end, used)
        ]
        if filter_rules:
            pool = [rule for rule in pool if applicable(rule["id"], form)]
        if not pool:
            continue
        ids = [rule["id"] for rule in pool]
        diagnostics["classifier_pool_sizes"].append({"century": label, "pool": len(ids)})
        plan = ask_json(
            "classifier",
            CLASSIFIER,
            f"Mot : {word}. Forme actuelle : {form}\nPériode : {label}.\n\n"
            f"Faits sur le mot :\n{word_facts(form)}\n\n"
            f"Règles de cette période :\n{json.dumps(pool, ensure_ascii=False, indent=1)}\n\n"
            "Quelles règles s'appliquent pendant ce siècle, dans l'ordre ? "
            "(rules : rule_id et reason)",
            _classify_schema(ids),
            retries=MAX_CLASSIFY_RETRY,
        )
        if plan is None:
            diagnostics["classifier_failed_periods"].append(label)
            break
        chosen = []
        for item in plan["rules"]:
            if not isinstance(item, dict):
                continue
            rule_id = item.get("rule_id")
            if isinstance(rule_id, str) and rule_id in ids and rule_id not in chosen:
                chosen.append(rule_id)
        diagnostics["classifier_chosen_counts"].append({"century": label, "chosen": len(chosen)})
        ordered = order_chosen(chosen)
        if ordered != chosen:
            diagnostics["reordered_periods"].append({"century": label, "from": chosen, "to": ordered})
            chosen = ordered
        if chosen:
            print(f"    === {label}: classifier picked {chosen}", flush=True)
        for rule_id in chosen:
            rule = BY_ID[rule_id]
            # An earlier step of this century may have removed the rule's sound or position.
            if filter_rules and not applicable(rule_id, form):
                outcomes = diagnostics["writer_outcomes"]
                outcomes["no_longer_applicable"] = outcomes.get("no_longer_applicable", 0) + 1
                print(f"        {rule_id} set aside (cannot apply to {form})", flush=True)
                continue
            if not origin_applied(rule_id, used):
                outcomes = diagnostics["writer_outcomes"]
                outcomes["origin_missing"] = outcomes.get("origin_missing", 0) + 1
                print(f"        {rule_id} set aside ({rule['after']} has not made its sound)", flush=True)
                continue
            if (rule_id, form) in failed:
                outcomes = diagnostics["writer_outcomes"]
                outcomes["skipped_repeat"] = outcomes.get("skipped_repeat", 0) + 1
                print(f"        {rule_id} set aside (already failed on {form})", flush=True)
                continue
            written = write_rule(form, rule, ask, trace, diagnostics, system)
            if written is None:
                failed.add((rule_id, form))
                status = trace[-1].get("writer_status", "unknown")
                print(f"        {rule_id} set aside (writer: {status})", flush=True)
                continue
            form, explanation = written
            steps.append({
                "step": len(steps) + 1,
                "date": rule["date_label"],
                "period": {
                    "start": max(start, _year(rule["date_start"])),
                    "end": min(end, _year(rule["date_end"])),
                },
                "form": form,
                "explanation": f"{rule['name']} ({rule_id}) : {explanation}",
            })
            used.add(rule_id)

    diagnostics["accepted_steps"] = len(steps)
    diagnostics["total_calls"] = len(trace)
    prediction = {**latin, "steps": steps, "final_form": form}
    return {
        "prediction": prediction,
        "trace": trace,
        "usage": usage,
        "turns": len(trace),
        "finish": "incomplete" if diagnostics["classifier_failed_periods"] else "completed",
        "diagnostics": diagnostics,
    }
