"""Boost agent V2teste: evolution of agent_boost.py (kept intact) for Qwen3-8B.

Differences vs boost (V1):
  - Few-shot do júri injetado SOMENTE no classificador (não no latin/writer) para economizar contexto.
  - Proxy best-of-N penaliza rejeições do check_step (prefere derivações limpas, não só longas).
  - Diagnostics por run (tokens por nó, rejeições check_step, tamanho do pool, truncation heuristic).
  - Pensado para num_ctx maior (3072+) e temperature>0 com best_of_n>1.

A lógica central permanece: código dono do estado; modelo só CLASSIFICA regras e ESCREVE forma.
"""

import json
import time

from .client import call_generate_raw
from .agent_steps import LATIN_SCHEMA, _year, brackets, centuries, century_label, rules_for
from .jury_examples import build_fewshot_block, load_corpus, load_exclude
from .tools.check import check_step
from .tools.conditions import check_conditions, can_change
from .tools.facts import word_facts
from .tools.latin import latin_form
from .tools.rule_filter import can_apply
from .tools.rules import BY_ID

NONE = "aucune"
LENGTH = (" Les règles ne notent pas toujours la longueur : « á » dans une règle désigne aussi bien "
          "« ā́ » ou « ắ » dans le mot.")
WRITER_TRIES = 5        # forms the writer can propose for one rule
MAX_CLASSIFY_RETRY = 2  # re-asks if the classification JSON is broken


# --- Ollama native generate (raw) mode ------------------------------------------
# The OpenAI-compatible endpoint and /api/chat get stuck in the qwen3-vl thinking
# renderer. /api/generate with raw=True + a `format` schema was verified to return
# valid JSON quickly. The helpers below feed that client from the same prompt the
# ReAct-style agents build, so the rest of this agent needs no change.


def _messages_to_prompt(msgs: list) -> str:
    """Flatten system/user/assistant messages into one raw prompt string (raw mode
    bypasses the chat template, so the conversation is just concatenated text)."""
    parts = []
    for m in msgs:
        content = m.get("content") or ""
        if content:
            parts.append(content)
    return "\n\n".join(parts)


def _call_raw_with_retry(retries, sleep, model, base_url, prompt, schema, api_key, extra, options=None):
    """Retry wrapper around client.call_generate_raw, same call signature style as the
    other agents' _call_with_retry but with a prompt instead of messages."""
    last = None
    for i in range(max(1, retries)):
        try:
            return call_generate_raw(
                model=model, base_url=base_url, prompt=prompt, schema=schema,
                api_key=api_key, timeout=max(sleep, 30), options=options, extra=extra,
            )
        except Exception as ex:
            last = ex
            if i + 1 < retries:
                time.sleep(sleep * (i + 1))
    raise last if last is not None else RuntimeError("no model call attempted")


CLASSIFIER = """
Ton seul rôle : dire QUELLES règles d'un siècle s'appliquent au mot actuel, dans l'ordre où elles s'appliquent.
Une règle s'applique seulement si le mot contient le son qu'elle change ET si toutes ses conditions sont remplies.
La plupart des règles ne concernent pas le mot. Attention aux enchaînements : une règle peut s'appliquer au
résultat d'une règle précédente de ta liste. Ne donne que des règles de la liste fournie.
Si aucune ne s'applique, renvoie une liste vide.""" + LENGTH

WRITER = """
Ton seul rôle : écrire la forme COMPLÈTE du mot après UNE seule règle (new_form).
RÈGLES STRICTES :
1. La new_form DOIT être la forme ENTIÈRE du mot, entre crochets [ ], avec accent tonique.
2. Change UNIQUEMENT le son indiqué par la règle. Recopie TOUT le reste IDENTIQUE (diacritiques, accent, longueur).
3. La forme DOIT CHANGER. Si new_form == forme actuelle, mets possible=false.
4. Si la règle ne s'applique pas (conditions non remplies), mets possible=false.
5. N'écris RIEN d'autre que le JSON.

Exemple : forme [mā́trę], règle « á > áa > áę » -> new_form: [máétrę], explanation: "á allongé en áa puis áę", possible: true.
Si la forme est refusée, lis les problèmes et propose une forme corrigée.""" + LENGTH

WRITE_SCHEMA = {
    "type": "object",
    "properties": {"explanation": {"type": "string"}, "possible": {"type": "boolean"}, "new_form": {"type": "string"}},
    "required": ["explanation", "possible", "new_form"],
    "additionalProperties": False,
}


def _classify_schema(ids: list) -> dict:
    """An ordered list of rules, each one of the ids shown; the list can be empty."""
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


def _proxy_score(pred: dict, diagnostics: dict = None) -> float:
    """Quality proxy for best-of-N (no gold). Prefers more accepted steps, penalizes check_step
    rejections, and breaks ties with a clean final form."""
    steps = pred.get("steps") or []
    n = len(steps)
    final = (pred.get("final_form") or "").strip()
    clean = 1.0 if final.startswith("[") and final.endswith("]") else 0.0
    rej = 0
    if diagnostics:
        rej = int(diagnostics.get("check_step_rejections_total") or 0)
    # penalize noisy derivations; keep step count dominant
    return n - 0.05 * rej + 0.01 * clean


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool, extra: dict,
          word: str, turn_sleep: float = 0, call_retries: int = 5,
          filter_rules: bool = True, enable_conditions: bool = True, jury_corpus: str = None, jury_k: int = 2,
          exclude_split: str = None, best_of_n: int = 1) -> dict:
    # V2teste: same signature as V1, plus diagnostics in result.
    base_system = messages[0]["content"]
    etymon, french = word.split(" > ")

    # ---- jury few-shot block (only for classifier in V2) ----
    fewshot = ""
    if jury_k and jury_corpus:
        try:
            corpus = load_corpus(jury_corpus)
            exclude = load_exclude(exclude_split) if exclude_split else set()
            fewshot = build_fewshot_block(etymon, corpus, jury_k, exclude)
        except Exception as ex:  # few-shot is an enhancement: never crash the run over it
            print(f"    few-shot disabled ({type(ex).__name__}: {ex})", flush=True)
    system_base = base_system
    system_classifier = base_system + fewshot

    def run_once() -> dict:
        # One full derivation of the word.
        trace, usage = [], {"prompt_tokens": 0, "completion_tokens": 0}
        diagnostics = {
            "check_step_rejections_total": 0,
            "check_step_rejections_by_type": {},
            "classifier_pool_sizes": [],
            "classifier_chosen_counts": [],
            "tokens_by_node": {},
            "truncated_nodes": 0,
            "fewshot_chars": len(fewshot),
            "conditions_violations": 0,
            "conditions_unknown": 0,
        }
        use_conditions = enable_conditions  # capture from outer scope
        num_predict = (extra or {}).get("num_predict") or 1024

        def ask(label: str, msgs: list, **kw) -> dict:
            if trace and turn_sleep:
                time.sleep(turn_sleep)
            print(f"      {label}: waiting for the model (raw generate)...", end="", flush=True)
            t0 = time.time()
            prompt = _messages_to_prompt(msgs)
            res = _call_raw_with_retry(
                call_retries, max(turn_sleep, 5), model=model, base_url=base_url,
                prompt=prompt, schema=kw.get("schema"), api_key=api_key, extra=extra,
            )
            u = res.get("usage") or {}
            for k in usage:
                usage[k] += (u.get(k) or 0)
            node_usage = diagnostics["tokens_by_node"].setdefault(label, {"prompt_tokens": 0, "completion_tokens": 0, "calls": 0})
            node_usage["prompt_tokens"] += (u.get("prompt_tokens") or 0)
            node_usage["completion_tokens"] += (u.get("completion_tokens") or 0)
            node_usage["calls"] += 1
            comp = (u.get("completion_tokens") or 0)
            if comp >= int(num_predict) * 0.95:
                diagnostics["truncated_nodes"] += 1
            print(f" {time.time() - t0:.0f} s, {u.get('completion_tokens', '?')} tokens out, "
                  f"finish={res.get('finish_reason')}", flush=True)
            trace.append({"node": label, "input": prompt, "content": res["content"],
                          "reasoning": res["reasoning"], "finish_reason": res["finish_reason"], "usage": u})
            return res

        def ask_json(label: str, system: str, role: str, user: str, schema: dict, retries: int = 1):
            msgs = [{"role": "system", "content": system + ("\n" + role if role else "")},
                    {"role": "user", "content": user}]
            answer = None
            for _ in range(max(1, retries)):
                answer = _json(ask(label, msgs, schema=schema)["content"])
                if answer and all(k in answer for k in schema["required"]):
                    return answer
                print("        invalid answer, asking again", flush=True)
            return answer

        # ---- latin (no few-shot) ----
        analyses = latin_form(etymon)
        latin = ask_json("latin", system_base, "", f"Mot : {word}.\n\nAnalyses de l'étymon par l'outil latin_form (il peut se tromper) :\n"
                         f"{json.dumps(analyses, ensure_ascii=False)}\n\n"
                         "Choisis la bonne analyse et donne la forme latine en alphabet de Bourciez, entre crochets, "
                         "avec l'accent tonique (latin_form), et justifie la place de l'accent (accent_justification).",
                         LATIN_SCHEMA)
        if not latin or not latin.get("latin_form"):
            latin = {"latin_form": analyses[0]["latin_form"] if analyses else f"[{etymon}]",
                     "accent_justification": ""}
        form = latin["latin_form"] = brackets(latin["latin_form"])
        print(f"    Latin form: {form}", flush=True)

        steps, used, history = [], set(), form

        def write(rule: dict) -> tuple:
            # The writer loop: (new form, explanation), or None. Each form is check_step-checked.
            example = rule.get("example", "")
            msgs = [{"role": "system", "content": system_base + "\n" + WRITER},
                    {"role": "user", "content": f"Mot actuel : {form}\n"
                                                f"Faits sur le mot :\n{word_facts(form)}\n\n"
                                                f"Règle {rule['id']} ({rule['name']}) : {rule['change']}\n"
                                                f"Conditions : {rule['conditions']}\n"
                                                f"Exemple de cette règle : {example}\n\n"
                                                "Écris la forme entière du mot après cette règle, en Bourciez, entre crochets "
                                                "(new_form), et explique en une phrase le phénomène et pourquoi il s'applique ici "
                                                "(explanation)."}]
            for n in range(1, WRITER_TRIES + 1):
                res = ask("writer", msgs, schema=WRITE_SCHEMA)
                answer = _json(res["content"]) or {}
                if answer.get("possible") is False:
                    return None
                new = (answer.get("new_form") or "").strip()
                if not new or len(new.split()) > 1:
                    out = {"ok": False, "warnings": [], "problems": ["new_form doit être une seule forme, entre crochets"]}
                else:
                    new = brackets(new)
                    out = check_step(form, new, rule["id"])
                trace[-1]["check"] = out
                if not out["ok"]:
                    diagnostics["check_step_rejections_total"] += 1
                    for prob in out.get("problems", []):
                        key = "notation" if "bracket" in prob.lower() or "accent" in prob.lower() or "ipa" in prob.lower() else ("no_change" if "did not change" in prob.lower() else ("rule_mismatch" if "rule " in prob.lower() else "other"))
                        diagnostics["check_step_rejections_by_type"][key] = diagnostics["check_step_rejections_by_type"].get(key, 0) + 1
                if out["ok"]:
                    print(f"        {form} -> {new}  accepted", flush=True)
                    return new, answer.get("explanation") or ""
                print(f"        {form} -> {new}  REJECTED ({n}/{WRITER_TRIES}): "
                      + "; ".join(out["problems"]), flush=True)
                msgs += [{"role": "assistant", "content": res["content"] or ""},
                         {"role": "user", "content": f"Forme refusée : {json.dumps(out, ensure_ascii=False)}\n"
                                                     f"Repars de {form} et propose une forme corrigée."}]
            return None

        # ---- centuries ----
        for start, end in centuries():
            label = century_label(start)
            pool = rules_for(start, end, used)
            if filter_rules:
                pool = [r for r in pool if can_apply(r["id"], form)]
            if not pool:
                continue
            ids = [r["id"] for r in pool]
            diagnostics["classifier_pool_sizes"].append({"century": label, "pool": len(ids)})
            # classifier gets few-shot (V2): method imitation matters here
            plan = ask_json("classifier", system_classifier, CLASSIFIER,
                            f"Mot : {word}. Forme actuelle : {form}\nPériode : {label}.\n\n"
                            f"Faits sur le mot :\n{word_facts(form)}\n\n"
                            f"Règles de cette période (son déjà présent dans le mot) :\n"
                            f"{json.dumps(pool, ensure_ascii=False, indent=1)}\n\n"
                            "Quelles règles s'appliquent pendant ce siècle, dans l'ordre ? (rules : rule_id et reason)",
                            _classify_schema(ids), retries=MAX_CLASSIFY_RETRY)
            chosen = []
            known = set(ids)
            for item in (plan or {}).get("rules", []):
                rid = item.get("rule_id")
                if rid in known and rid not in chosen:
                    chosen.append(rid)
            diagnostics["classifier_chosen_counts"].append({"century": label, "chosen": len(chosen)})
            if not chosen:
                continue
            print(f"    === {label}: classifier picked {chosen}", flush=True)
            for rid in chosen:
                rule = BY_ID[rid]
                if filter_rules and not can_apply(rid, form):
                    print(f"        {rid} skipped: its sound is no longer in {form}", flush=True)
                    continue
                # V3: quick pre-filter - can this rule's target exist in the form?
                if use_conditions and not can_change(rid, form):
                    print(f"        {rid} skipped: target sound not in form", flush=True)
                    continue
                # V3: valida conditions fonológicas antes do writer
                if use_conditions:
                    cond = check_conditions(rid, form)
                    if cond["status"] == "violated":
                        diagnostics["conditions_violations"] += 1
                        print(f"        {rid} skipped: conditions violated ({cond['reasons']})", flush=True)
                        continue
                    elif cond["status"] == "unknown":
                        diagnostics["conditions_unknown"] += 1
                shown = next((r for r in pool if r["id"] == rid), rule)
                written = write({**rule, **{k: shown.get(k) for k in ("example",) if shown.get(k)}})
                if written is None:
                    print(f"        {rid} set aside (writer failed)", flush=True)
                    continue
                new_form, explanation = written
                form = new_form
                steps.append({"step": len(steps) + 1, "date": rule["date_label"],
                              "period": {"start": max(start, _year(rule["date_start"])),
                                         "end": min(end, _year(rule["date_end"]))},
                              "form": form, "explanation": f"{rule['name']} ({rid}) : {explanation}"})
                history += f"  {form} ({rid}, {label})"
                used.add(rid)

        prediction = {**latin, "steps": steps, "final_form": form}
        diagnostics["accepted_steps"] = len(steps)
        diagnostics["total_calls"] = len(trace)
        return {"prediction": prediction, "trace": trace, "usage": usage,
                "turns": len(trace), "finish": "completed", "diagnostics": diagnostics}

    # ---- best-of-N ----
    best, best_score = None, -1e9
    for i in range(max(1, best_of_n)):
        if best_of_n > 1:
            print(f"\n  ===== best-of-N: run {i + 1}/{best_of_n} =====", flush=True)
        res = run_once()
        score = _proxy_score(res["prediction"], res.get("diagnostics")) if res.get("prediction") else -1e9
        diag = res.get("diagnostics") or {}
        print(f"  run {i + 1}: {len(res['prediction'].get('steps') or [])} steps, "
              f"rejections={diag.get('check_step_rejections_total', 0)}, proxy {score:.3f}", flush=True)
        if score > best_score:
            best, best_score = res, score
    if best_of_n > 1 and best is not None:
        best["best_of_n"] = {"runs": best_of_n, "proxy_score": best_score}
    return best

