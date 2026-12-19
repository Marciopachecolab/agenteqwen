# Contrato do Estado — Bounded ReAct (B)

## Estado por palavra (persistido em JSONL)

```json
{
  "word": "cantare > chanter",
  "latin_form": "[kantā́rĕ]",
  "current_form": "[kantā́rĕ]",
  "century": {"start": 400, "end": 499, "label": "Ve s."},
  "steps": [
    {"step": 1, "rule_id": "palat_ka", "date": "Ve s.", "period": {"start": 400, "end": 499},
     "form": "[k̮antā́rĕ]", "explanation": "palat_ka (k+a posição forte)"}
  ],
  "stack": [
    {"form": "[kantā́rĕ]", "rule_id": "palat_ka", "century": "Ve s."}
  ],
  "budget": {"steps_left_word": 12, "steps_left_century": 3},
  "tried": [["palat_ka", "a1b2c3..."]],  // hash da forma
  "observations": [
    {"turn": 1, "rule_id": "palat_ka", "conditions": "ok", "check_step": "accepted", "form_after": "[k̮antā́rĕ]"}
  ],
  "status": "running",
  "trace": []
}
```

### Campos
| Campo | Tipo | Descrição |
|---|---|---|
| `word` | string | `etymon > french` |
| `latin_form` | string | forma latina fixada no início |
| `current_form` | string | forma mutável, atualizada a cada passo aceito |
| `century` | object | `{start, end, label}` do século corrente |
| `steps` | array | passos aceitos (para `prediction` final) |
| `stack` | array | pilha para `backtrack` (form + rule_id + century) |
| `budget` | object | `steps_left_word` (total) / `steps_left_century` (por século) |
| `tried` | array | pares `[rule_id, form_hash]` já tentados neste século |
| `observations` | array | histórico compacto de observações |
| `status` | string | `running`, `done`, `fallback`, `error` |
| `trace` | array | trace completo para debugging |

## Ações do agente (uma por turno)

| Ação | Parâmetros | Efeito |
|---|---|---|
| `try_rule` | `{rule_id, new_form, explanation}` | Valida `conditions` → se ok, roda writer → `check_step` → se aceito, atualiza estado |
| `inspect_rule` | `{rule_id}` | Devolve `{conditions, change, date_label, example}` da regra |
| `backtrack` | `{}` | Restaura estado anterior do `stack` (pop), incrementa budget |
| `skip_century` | `{}` | Marca século como terminado, passa ao próximo |
| `finish` | `{}` | Encerra a palavra, gera `prediction` |

## Observação padrão (retorno de `try_rule`)

```json
{
  "conditions": "ok|violated|unknown",
  "check_step": "accepted|rejected",
  "problems": ["..."],
  "diff": "[á(n>ṅ)a]",
  "form_after": "[káṅna]",
  "budget_left": 2
}
```

## Guards (código, não prompt)

| Guard | Regra |
|---|---|
| Repetição | `tried` impede `(rule_id, form_hash)` duplicado no século |
| Falhas consecutivas | 2 `rejected` seguidos → `fallback` do século (classificador determinístico) |
| Budget esgotado | `steps_left_century == 0` → `fallback` |
| Budget total esgotado | `steps_left_word == 0` → `finish` forçado |
| Regra não pertence ao século | rejeitado |
| Regra bloqueada | `blocked` set impede reuso |

## Fallback determinístico (por século)

Quando o micro-loop falha/estoura:
```python
# Mesmo classificador do boost_v2 (rules_for + can_apply)
chosen = [r["id"] for r in pool if can_apply(r["id"], form)]
# Aplica em ordem, sem loop, sem check_step re-tentativa
```

## Parada da palavra

- `status == "done"` (agente chamou `finish`)
- `steps_left_word == 0`
- Todos os séculos processados

## Persistência

Arquivo: `runs/<config>/state/<word_id>.jsonl`
- Uma linha por turno: `{turn, thought, action, args, observation, form_after, budget, status}`
- Replay: dado JSONL + config, reconstruir estado final sem modelo