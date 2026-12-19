"""Boost ReAct (B): micro-loop por século com validador de condições + check_step + fallback.

Arquitetura:
  latin_form (determinístico) -> para cada século: micro-loop ReAct (máx 4 passos) -> fallback se falhar

Ações do agente:
  - try_rule(rule_id, new_form, explanation): valida conditions -> writer -> check_step
  - inspect_rule(rule_id): devolve conditions/change/date_label/example
  - backtrack(): restaura estado anterior (pop do stack)
  - skip_century(): encerra século atual
  - finish(): encerra palavra

Guards (código):
  - tried impede repetir (rule_id, form_hash) no século
  - 2 falhas consecutivas -> fallback do século
  - budget esgotado -> fallback
  - max_steps_word -> finish forçado

Persistência: runs/<config>/state/<word_id>.jsonl (uma linha por turno)
"""

from __future__ import annotations

import json
import time
import hashlib
from pathlib import Path
from typing import Any

from .agent import _call_with_retry
from .agent_steps import LATIN_SCHEMA, _year, brackets, centuries, century_label, rules_for
from .tools.check import check_step
from .tools.conditions import check_conditions
from .tools.latin import latin_form
from .tools.rules import BY_ID

# Config do micro-loop
MAX_STEPS_PER_CENTURY = 4
MAX_STEPS_PER_WORD = 16
MAX_CONSECUTIVE_FAILURES = 2
EXTRA_CALLS = 2  # chamadas extras além de uma por regra

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "try_rule",
            "description": "Tenta aplicar uma regra: valida conditions, escreve nova forma, roda check_step. Se aceito, atualiza estado.",
            "parameters": {
                "type": "object",
                "properties": {
                    "rule_id": {"type": "string", "description": "ID da regra do pool do século corrente"},
                    "new_form": {"type": "string", "description": "Forma COMPLETA após a regra, em Bourciez, entre colchetes"},
                    "explanation": {"type": "string", "description": "Por que as conditions da regra são satisfeitas pela forma ATUAL"}
                },
                "required": ["rule_id", "new_form", "explanation"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "inspect_rule",
            "description": "Consulta detalhes de uma regra (conditions, change, date_label, example).",
            "parameters": {
                "type": "object",
                "properties": {"rule_id": {"type": "string"}},
                "required": ["rule_id"],
                "additionalProperties": False
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "backtrack",
            "description": "Desfaz o último passo aceito neste século (restaura forma anterior).",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "skip_century",
            "description": "Nenhuma outra regra deste século se aplica: passa ao próximo século.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False}
        }
    },
    {
        "type": "function",
        "function": {
            "name": "finish",
            "description": "Derivação completa: encerra a palavra e gera prediction final.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False}
        }
    },
]

SYSTEM_BASE = """Tu és um especialista de fonética histórica do francês, preparando a agrégação.
Usas exclusivamente o alfabeto fonético de Bourciez (nunca o API).
O teu trabalho: derivar a forma latina até ao francês moderno, século a século.

Em cada século, tens um conjunto de regras. Para cada regra, verificas se as SUAS CONDIÇÕES
são satisfeitas pela forma ATUAL. Se sim, aplicas com try_rule (escreves a nova forma,
explicas por que as conditions são satisfeitas). O código valida com check_step.
Se check_step aceita, o passo fica registado. Se rejeita, corriges e tentas de novo.
Quando nada mais se aplica, chamas skip_century. No fim, chamas finish.

Tools disponíveis:
- try_rule(rule_id, new_form, explanation): aplica uma regra (valida conditions + check_step)
- inspect_rule(rule_id): lê conditions/change/date_label/example de uma regra
- backtrack(): desfaz o último passo aceite neste século
- skip_century(): passa ao século seguinte
- finish(): termina a derivação

Regra de ouro: NÃO apliques uma regra se as SUAS CONDIÇÕES não forem satisfeitas pela forma ATUAL.
"""

WRITER_PROMPT = """Forma atual: {form}
Facts: {facts}
Regra: {rule_id} ({name}) — change: {change}
Conditions: {conditions}

Escreve a forma COMPLETA após ESTA regra (new_form, em Bourciez, entre colchetes)
e explica em UMA frase por que as conditions se aplicam AQUI (explanation)."""

SYSTEM_WRITER = """Tu escreves a forma do mot após UMA regra. Mudas só o som indicado,
recopias tudo o resto identico, incluindo o acento agudo na vogal tónica.
Exemplo: [mā́trę], regra « á > áa > áę » -> [máętrę].
Se a regra não muda nada na forma, devolve possible=false."""

WRITE_SCHEMA = {
    "type": "object",
    "properties": {
        "explanation": {"type": "string"},
        "possible": {"type": "boolean"},
        "new_form": {"type": "string"}
    },
    "required": ["explanation", "possible", "new_form"],
    "additionalProperties": False
}


def _form_hash(form: str) -> str:
    return form.replace("[", "").replace("]", "")[:16]


def _ask_json(ask, label: str, msgs: list, schema: dict, retries: int = 2) -> dict | None:
    for _ in range(max(1, retries)):
        res = ask(label, msgs, schema=schema)
        try:
            ans = json.loads(res["content"])
            if ans and all(k in ans for k in schema["required"]):
                return ans
        except (json.JSONDecodeError, TypeError):
            pass
        print(f"      invalid JSON, retrying...", flush=True)
    return None


def _call_raw(prompt: str, model: str, base_url: str, api_key: str, extra: dict, timeout: int = 120) -> dict:
    from .client import call_generate_raw
    return call_generate_raw(model=model, base_url=base_url, prompt=prompt, schema=None,
                             api_key=api_key, timeout=timeout, options=extra.get("options"), extra=extra)


def _format_prompt(msgs: list) -> str:
    parts = []
    for m in msgs:
        content = m.get("content") or ""
        if content:
            parts.append(content)
    return "\n\n".join(parts)


def solve(messages: list, model: str, base_url: str, api_key: str, stream: bool, extra: dict,
          word: str, turn_sleep: float = 0, call_retries: int = 5,
          filter_rules: bool = True, jury_corpus: str = None, jury_k: int = 2,
          exclude_split: str = None, best_of_n: int = 1) -> dict:

    # Few-shot do júri (só para classifier/latin, igual ao boost_v2)
    fewshot = ""
    if jury_k and jury_corpus:
        try:
            from .jury_examples import build_fewshot_block, load_corpus, load_exclude
            etymon = word.split(" > ")[0]
            corpus = load_corpus(jury_corpus)
            exclude = load_exclude(exclude_split) if exclude_split else set()
            fewshot = build_fewshot_block(etymon, corpus, jury_k, exclude)
        except Exception as ex:
            print(f"    few-shot disabled ({type(ex).__name__}: {ex})", flush=True)

    system_base = messages[0]["content"]
    system_with_fs = system_base + fewshot

    # Estado mutável para evitar nonlocal
    trace = []
    usage = {"prompt_tokens": 0, "completion_tokens": 0}
    diagnostics = {
        "check_step_rejections_total": 0,
        "check_step_rejections_by_type": {},
        "century_pool_sizes": [],
        "century_chosen_counts": [],
        "tokens_by_node": {},
        "truncated_nodes": 0,
        "fallback_centuries": [],
        "micro_loop_steps": 0,
        "backtracks": 0,
        "fallback_steps": 0,
    }

    def ask_raw(label: str, msgs: list, **kw) -> dict:
        if trace and turn_sleep:
            time.sleep(turn_sleep)
        print(f"      {label}: waiting...", end="", flush=True)
        t0 = time.time()
        prompt = _format_prompt(msgs)
        res = _call_raw(prompt, model, base_url, api_key, extra, timeout=120)
        u = res.get("usage") or {}
        for k in usage:
            usage[k] += u.get(k) or 0
        node_usage = diagnostics["tokens_by_node"].setdefault(label, {"prompt_tokens": 0, "completion_tokens": 0, "calls": 0})
        node_usage["prompt_tokens"] += u.get("prompt_tokens", 0)
        node_usage["completion_tokens"] += u.get("completion_tokens", 0)
        node_usage["calls"] += 1
        print(f" {time.time() - t0:.0f}s, {u.get('completion_tokens', '?')} out", flush=True)
        trace.append({"node": label, "prompt": prompt, "content": res["content"],
                      "reasoning": res["reasoning"], "finish_reason": res.get("finish_reason"), "usage": u})
        return res

    def run_once() -> dict:
        # Usa listas/dicts mutáveis para evitar nonlocal
        trace.clear()
        usage.clear()
        usage.update({"prompt_tokens": 0, "completion_tokens": 0})
        diagnostics.clear()
        diagnostics.update({
            "check_step_rejections_total": 0,
            "check_step_rejections_by_type": {},
            "century_pool_sizes": [],
            "century_chosen_counts": [],
            "tokens_by_node": {},
            "truncated_nodes": 0,
            "fallback_centuries": [],
            "micro_loop_steps": 0,
            "backtracks": 0,
            "fallback_steps": 0,
        })
        num_predict = (extra or {}).get("num_predict") or 700

        # ---------- latin (determinístico, sem few-shot) ----------
        etymon, french = word.split(" > ")
        analyses = latin_form(etymon)
        user_latin = (f"Mot : {word}.\n\nAnalises do étimo por latin_form:\n"
                      f"{json.dumps(analyses, ensure_ascii=False)}\n\n"
                      "Escolhe a análise correta e dá a forma latina em Bourciez, entre colchetes, "
                      "com acento tónico (latin_form), e justifica o acento (accent_justification).")
        res = _ask_json(lambda label, msgs, **k: _call_raw(_format_prompt(msgs), model, base_url, api_key, extra, timeout=120),
                        "latin", [{"role": "system", "content": system_base},
                                  {"role": "user", "content": user_latin}], LATIN_SCHEMA)
        if not res or not res.get("latin_form"):
            res = {"latin_form": analyses[0]["latin_form"] if analyses else f"[{etymon}]",
                   "accent_justification": ""}
        form = res["latin_form"] = brackets(res["latin_form"])
        print(f"    Latin form: {form}", flush=True)

        steps, used = [], set()

        # ---------- séculos ----------
        for start, end in centuries():
            pool = rules_for(start, end, used)
            print(f"    Century {century_label(start)}: {len(pool)} rules before filter", flush=True)
            if filter_rules:
                # Filtro correto: extrai todos os sons alvo (lado esquerdo de cada >) do change
                def rule_has_target_in_form(rule, form_str):
                    change = rule.get("change", "")
                    if not change:
                        return False
                    # Para cada estágio (separado por >), pega o lado esquerdo
                    stages = change.split(">")
                    for stage in stages[:-1]:  # último é o resultado, não alvo
                        # Lado esquerdo pode ter múltiplos sons separados por ; ou espaço
                        targets = [t.strip() for t in stage.split(";")]
                        for target in targets:
                            target = target.strip()
                            if target and target in form_str:
                                return True
                    return False
                pool = [r for r in pool if rule_has_target_in_form(r, form)]
            print(f"    Century {century_label(start)}: {len(pool)} rules after filter", flush=True)
            if not pool:
                continue
            label = century_label(start)
            ids = [r["id"] for r in pool]
            diagnostics["century_pool_sizes"].append({"century": label, "pool": len(ids)})

            # Estado do século
            state = {
                "form": form,
                "century": {"start": start, "end": end, "label": label},
                "pool": pool,
                "used_in_century": set(),
                "tried": set(),  # (rule_id, form_hash)
                "stack": [],     # [(form, rule_id, explanation)]
                "consecutive_failures": 0,
                "steps_left": MAX_STEPS_PER_CENTURY + EXTRA_CALLS,
            }

            # Prompt ULTRA-SIMPLES - apenas a ação
            intro = (f"Mot: {word}.\nSéculo: {label} ({start}–{end}).\nForma: {form}\n\n"
                     f"Regras:\n"
                     f"{json.dumps([{k: r.get(k) for k in ('id','change','conditions') if r.get(k)} for r in pool], ensure_ascii=False, indent=1)}\n\n"
                     "ESCOLHE UMA AÇÃO E DEVOLVE APENAS ESTE JSON (NADA MAIS):\n\n"
                     '{"thought": "razão breve", "action": "try_rule|inspect_rule|backtrack|skip_century|finish", "rule_id": "id_da_regra", "new_form": "[forma_com_colchetes]", "explanation": "por_que_se_aplica"}\n\n'
                     "REGRAS:\n"
                     "- action deve ser: try_rule, inspect_rule, backtrack, skip_century, ou finish\n"
                     "- Para try_rule: rule_id, new_form, explanation SÃO OBRIGATÓRIOS\n"
                     "- Para inspect_rule: rule_id OBRIGATÓRIO\n"
                     "- Para backtrack/skip_century/finish: só thought e action\n"
                     "- NÃO ESCREVA NADA FORA DO JSON")
            msgs = [{"role": "system", "content": system_with_fs}, {"role": "user", "content": intro}]

            done_century = False
            print(f"      >>> ENTERING MICRO-LOOP for {label}, steps_left={state['steps_left']}", flush=True)
            while not done_century and state["steps_left"] > 0:
                # Sem schema - parse livre com regex/JSON
                res = _call_raw(_format_prompt(msgs), model, base_url, api_key, extra, timeout=120)
                content = res.get("content", "") or ""
                trace.append({"node": f"{label} #{state['steps_left']}", "prompt": _format_prompt(msgs), "content": content,
                              "reasoning": res["reasoning"], "finish_reason": res.get("finish_reason"), "usage": res.get("usage")})
                u = res.get("usage") or {}
                for k in usage:
                    usage[k] += u.get(k) or 0

                # Parse livre: extrai thought, action, rule_id, new_form, explanation
                import re
                thought = ""
                action = ""
                rule_id = ""
                new_form = ""
                explanation = ""

                # Tenta extrair JSON se houver
                try:
                    parsed = json.loads(content)
                    thought = parsed.get("thought", "")
                    action = parsed.get("action", "")
                    rule_id = parsed.get("rule_id", "")
                    new_form = brackets(parsed.get("new_form", ""))
                    explanation = parsed.get("explanation", "")
                except:
                    # Fallback: regex no texto livre
                    thought_match = re.search(r'thought["\']?\s*[:=]\s*["\']?([^"\'}\n]+)', content, re.IGNORECASE)
                    if thought_match:
                        thought = thought_match.group(1).strip()
                    action_match = re.search(r'action["\']?\s*[:=]\s*["\']?(try_rule|inspect_rule|backtrack|skip_century|finish)["\']?', content, re.IGNORECASE)
                    if action_match:
                        action = action_match.group(1)
                    rule_id_match = re.search(r'rule_id["\']?\s*[:=]\s*["\']?([^"\'}\n]+)', content, re.IGNORECASE)
                    if rule_id_match:
                        rule_id = rule_id_match.group(1).strip()
                    new_form_match = re.search(r'new_form["\']?\s*[:=]\s*["\']?([^"\'}\n]+)', content, re.IGNORECASE)
                    if new_form_match:
                        new_form = brackets(new_form_match.group(1).strip())
                    explanation_match = re.search(r'explanation["\']?\s*[:=]\s*["\']?([^"\'}\n]+)', content, re.IGNORECASE)
                    if explanation_match:
                        explanation = explanation_match.group(1).strip()

                # DEBUG: mostra o conteúdo bruto se action estiver vazio
                if not action:
                    print(f"      DEBUG raw content: {content[:500]}", flush=True)

                print(f"      thought: {thought[:80]}...", flush=True)
                print(f"      action: {action}", flush=True)
                print(f"      thought: {thought[:80]}...", flush=True)
                print(f"      action: {action}", flush=True)

                msgs.append({"role": "assistant", "content": content})

                if action == "try_rule":

                    if not rule_id or not new_form:
                        out = {"ok": False, "problems": ["rule_id e new_form obrigatórios"]}
                    elif rule_id not in ids:
                        out = {"ok": False, "problems": [f"'{rule_id}' não está no pool deste século"]}
                    elif (rule_id, _form_hash(state["form"])) in state["tried"]:
                        out = {"ok": False, "problems": [f"'{rule_id}' já tentado nesta forma neste século"]}
                    else:
                        # 1. Valida conditions
                        cond = check_conditions(rule_id, state["form"])
                        if cond["status"] == "violated":
                            out = {"ok": False, "problems": [f"conditions violadas: {cond['reasons']}"]}
                        else:
                            # 2. Writer: gera nova forma
                            rule = BY_ID[rule_id]
                            shown = next((r for r in pool if r["id"] == rule_id), rule)
                            writer_prompt = WRITER_PROMPT.format(
                                form=state["form"],
                                facts="",  # word_facts(state["form"]) se quiser
                                rule_id=rule_id,
                                name=rule["name"],
                                change=rule["change"],
                                conditions=rule["conditions"]
                            )
                            writer_res = _ask_json(
                                lambda label, msgs, **k: _call_raw(_format_prompt(msgs), model, base_url, api_key, extra, timeout=120),
                                "writer", [{"role": "system", "content": SYSTEM_WRITER},
                                           {"role": "user", "content": writer_prompt}], WRITE_SCHEMA)
                            if not writer_res or writer_res.get("possible") is False:
                                out = {"ok": False, "problems": ["writer declined"]}
                            else:
                                new_form = brackets(writer_res.get("new_form", ""))
                                # 3. check_step
                                check = check_step(state["form"], new_form, rule_id)
                                out = check
                                if out.get("ok"):
                                    # Sucesso!
                                    r = BY_ID[rule_id]
                                    steps.append({"step": len(steps) + 1, "date": r["date_label"],
                                                  "period": {"start": max(start, _year(r["date_start"])),
                                                             "end": min(end, _year(r["date_end"]))},
                                                  "form": new_form,
                                                  "explanation": f"{r['name']} ({rule_id}) : {explanation}"})
                                    state["stack"].append((state["form"], rule_id, explanation))
                                    state["form"] = new_form
                                    state["used_in_century"].add(rule_id)
                                    used.add(rule_id)
                                    state["tried"].add((rule_id, _form_hash(state["form"])))
                                    state["consecutive_failures"] = 0
                                    state["steps_left"] -= 1
                                    diagnostics["micro_loop_steps"] += 1
                                    print(f"        ACCEPTED: {state['form']} ({rule_id})", flush=True)
                                else:
                                    state["consecutive_failures"] += 1
                                    state["steps_left"] -= 1
                                    diagnostics["check_step_rejections_total"] += 1
                                    for prob in out.get("problems", []):
                                        key = "notation" if "bracket" in prob.lower() or "accent" in prob.lower() or "ipa" in prob.lower() else ("no_change" if "did not change" in prob.lower() else ("rule_mismatch" if "rule " in prob.lower() else "other"))
                                        diagnostics["check_step_rejections_by_type"][key] = diagnostics["check_step_rejections_by_type"].get(key, 0) + 1
                                    print(f"        REJECTED ({state['consecutive_failures']}/{MAX_CONSECUTIVE_FAILURES}): {out.get('problems')}", flush=True)

                        if out.get("ok") is not True and state["consecutive_failures"] >= MAX_CONSECUTIVE_FAILURES:
                            # Fallback do século
                            print(f"      -> FALLBACK do século (max falhas consecutivas)", flush=True)
                            diagnostics["fallback_centuries"].append(label)
                            fb_steps = run_fallback_century(start, end, label, pool, state["form"], used)
                            steps.extend(fb_steps)
                            diagnostics["fallback_steps"] += len(fb_steps)
                            form = state["form"]  # atualizada pelo fallback
                            done_century = True
                        else:
                            msgs.append({"role": "tool", "tool_call_id": "try_rule",
                                         "content": json.dumps(out, ensure_ascii=False)})

                elif action == "inspect_rule":
                    if rule_id in BY_ID:
                        r = BY_ID[rule_id]
                        out = {k: r[k] for k in ("conditions", "change", "date_label", "example") if r[k]}
                    else:
                        out = {"error": "rule not found"}
                    msgs.append({"role": "tool", "tool_call_id": "inspect_rule",
                                 "content": json.dumps(out, ensure_ascii=False)})

                elif action == "backtrack":
                    if state["stack"]:
                        prev_form, prev_rid, prev_exp = state["stack"].pop()
                        state["form"] = prev_form
                        state["used_in_century"].discard(prev_rid)
                        used.discard(prev_rid)
                        # remove último step
                        if steps and steps[-1].get("rule_id") == prev_rid:
                            steps.pop()
                        state["consecutive_failures"] = 0
                        state["steps_left"] += 1
                        diagnostics["backtracks"] += 1
                        out = {"ok": True, "form_restored": prev_form, "message": f"Backtrack para {prev_form}"}
                        print(f"      BACKTRACK -> {prev_form}", flush=True)
                    else:
                        out = {"ok": False, "problems": ["stack vazia"]}
                    msgs.append({"role": "tool", "tool_call_id": "backtrack",
                                 "content": json.dumps(out, ensure_ascii=False)})

                elif action == "skip_century":
                    done_century = True
                    out = {"ok": True, "message": "Século terminado pelo agente"}
                    msgs.append({"role": "tool", "tool_call_id": "skip_century",
                                 "content": json.dumps(out, ensure_ascii=False)})

                elif action == "finish":
                    done_century = True
                    # terminação global será tratada fora do loop de séculos
                    out = {"ok": True, "message": "Fim da derivação solicitado"}
                    msgs.append({"role": "tool", "tool_call_id": "finish",
                                 "content": json.dumps(out, ensure_ascii=False)})
                    # sinalizar para sair do loop de séculos também
                    return {"prediction": {**res, "steps": steps, "final_form": state["form"]},
                            "trace": trace, "usage": usage, "turns": len(trace),
                            "finish": "completed", "diagnostics": diagnostics}

                else:
                    out = {"ok": False, "problems": [f"action desconhecida: {action}"]}
                    msgs.append({"role": "tool", "tool_call_id": action,
                                 "content": json.dumps(out, ensure_ascii=False)})

                if out.get("ok") is not True:
                    state["consecutive_failures"] += 1
                else:
                    state["consecutive_failures"] = 0

                if state["consecutive_failures"] >= MAX_CONSECUTIVE_FAILURES:
                    print(f"      -> FALLBACK do século (max falhas consecutivas)", flush=True)
                    diagnostics["fallback_centuries"].append(label)
                    fb_steps = run_fallback_century(start, end, label, pool, state["form"], used)
                    steps.extend(fb_steps)
                    diagnostics["fallback_steps"] += len(fb_steps)
                    form = state["form"]
                    done_century = True

                state["steps_left"] -= 1
                if state["steps_left"] <= 0:
                    print(f"      -> budget esgotado, fallback", flush=True)
                    diagnostics["fallback_centuries"].append(label)
                    fb_steps = run_fallback_century(start, end, label, pool, state["form"], used)
                    steps.extend(fb_steps)
                    diagnostics["fallback_steps"] += len(fb_steps)
                    done_century = True

            # fim do século
            form = state["form"]
            print(f"    fim de {label}: forma {form}", flush=True)

        prediction = {**res, "steps": steps, "final_form": form}
        diagnostics["accepted_steps"] = len(steps)
        diagnostics["total_calls"] = len(trace)
        return {"prediction": prediction, "trace": trace, "usage": usage,
                "turns": len(trace), "finish": "completed", "diagnostics": diagnostics}

    def run_fallback_century(start, end, label, pool, current_form, used):
        """Classificador determinístico do boost_v2 (sem loop)."""
        form = current_form
        chosen = []
        for r in pool:
            rid = r["id"]
            if rid in used:
                continue
            # can_apply simplificado: som alvo presente
            change_left = r["change"].split(">")[0]
            target = change_left.split(";")[0].strip().split()[0]
            if target in form:
                chosen.append(rid)
        print(f"      FALLBACK {label}: applying {chosen}", flush=True)
        fb_steps = []
        for rid in chosen:
            r = BY_ID[rid]
            # aplica sem check_step retry (uma tentativa)
            if rid in used:
                continue
            shown = next((x for x in pool if x["id"] == rid), r)
            writer_prompt = WRITER_PROMPT.format(form=form, facts="", rule_id=rid, name=r["name"], change=r["change"], conditions=r["conditions"])
            writer_res = _ask_json(
                lambda label, msgs, **k: _call_raw(_format_prompt(msgs), model, base_url, api_key, extra, timeout=120),
                "writer-fb", [{"role": "system", "content": SYSTEM_WRITER},
                              {"role": "user", "content": writer_prompt}], WRITE_SCHEMA)
            if writer_res and writer_res.get("possible") is not False:
                new_form = brackets(writer_res.get("new_form", ""))
                check = check_step(form, new_form, rid)
                if check.get("ok"):
                    fb_steps.append({"step": len(steps) + len(fb_steps) + 1, "date": r["date_label"],
                                     "period": {"start": max(start, _year(r["date_start"])),
                                                "end": min(end, _year(r["date_end"]))},
                                     "form": new_form, "explanation": f"{r['name']} ({rid}) : fallback"})
                    form = new_form
                    used.add(rid)
        return fb_steps

    # best-of-N
    best, best_score = None, -1e9
    for i in range(max(1, best_of_n)):
        if best_of_n > 1:
            print(f"\n  ===== run {i + 1}/{best_of_n} =====", flush=True)
        res = run_once()
        score = len(res["prediction"].get("steps", [])) - 0.05 * res["diagnostics"].get("check_step_rejections_total", 0)
        print(f"  run {i + 1}: {len(res['prediction'].get('steps', []))} steps, "
              f"rejections={res['diagnostics'].get('check_step_rejections_total', 0)}, score={score:.3f}", flush=True)
        if score > best_score:
            best, best_score = res, score
    if best_of_n > 1 and best is not None:
        best["best_of_n"] = {"runs": best_of_n, "proxy_score": best_score}
    return best


import time
import json
import hashlib
from pathlib import Path
from .client import call_generate_raw