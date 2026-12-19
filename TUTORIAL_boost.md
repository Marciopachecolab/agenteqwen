# Tutorial — Pipeline "boost" para o Qwen3-8B (alvo: 0.25 de recall)

Este tutorial leva você do zero até medir o novo pipeline no Qwen3-8B e itérar até a meta de
**25% dos passos do júri encontrados (recall = 0.25)**.

---

## 0. Por que este pipeline (o diagnóstico em 30 segundos)

No `runs/comparison_dev.md` há uma linha decisiva: com **as mesmas regras, dados e ferramentas**,
o GPT-5 atingiu **0.77 de recall** (1 palavra) enquanto o Qwen3-8B fica em **0.02–0.05**. Logo o
gargalo **não é** o toolkit nem os dados — é o modelo pequeno tentar **gerar** uma derivação aberta
de 13–15 passos.

A virada conceptual: **parar de tratar o Qwen3-8B como agente autônomo que planeja e executa, e
passá-lo a um componente que toma pequenas decisões verificáveis** ("qual regra se aplica?",
"escreva a forma após esta regra"), enquanto o **código é dono do estado, da busca e da escrita**.

Em cima disso, este pipeline adiciona as **duas alavancas que ninguém tinha usado**:
1. **Few-shot recuperado do júri** (`src/jury_examples.py`) — mostrar ao modelo 1–2 derivações
   completas de palavras parecidas, na notação do próprio júri, para imitar o método.
2. **Best-of-N** — rodar a derivação N vezes e guardar a melhor (aproveita a alta variância entre
   execuções, lembrando que recall pesa 0.50 na nota).

---

## 1. Arquivos entregues (e onde colocá-los)

Foram criados/alterados **4 arquivos** no projeto. Copie-os para o seu projeto real (a pasta
descompactada de `agregation-agent-main`):

| Arquivo | Tipo | O que faz |
|---|---|---|
| `src/jury_examples.py` | **novo** | Recupera derivações do júri parecidas com a palavra-alvo e formata como few-shot. Controla vazamento. |
| `src/agent_boost.py` | **novo** | O agente: filtro de regras → classificação → escritor com reparo `check_step` → tabela de passos no código → few-shot → best-of-N. |
| `src/run.py` | **modificado** | Só o bloco de dispatch do agente: acrescenta `"boost"`. (Ver §5 para o trecho exato.) |
| `configs/qwen8b_boost.json` | **novo** | Config do Qwen3-VL:8B no Ollama local (provider `ollama`, few-shot do `test.json`, best-of-N ligado = 3). |

Este tutorial é o `TUTORIAL_boost.md` (também novo).

> O projeto completo (código + configs + dados + as adições do boost) está montado em
> `C:\desenvolvimento\agenteqwen\`. Rode a partir dessa pasta.

---

## 2. Pré-requisitos

1. **Ambiente** — use o `pixi` do projeto (já declara `pycollatinus`, `langgraph`, `scipy`):
   ```
   pixi install
   pixi shell        # ou rode tudo com: pixi run python ...
   ```
2. **Ollama local com o modelo** — o seu caso: `qwen3-vl:8b` no Ollama local. Deixe-o no ar:
   ```
   ollama serve
   ollama list          # confirme o tag exato (ex.: qwen3-vl:8b)
   ```
   O provider `ollama` (já em `src/providers.py`) usa `http://localhost:11434/v1` e **não exige
   chave**. Se o seu tag for outro (ex.: `qwen3-vl:8b-instruct`), edite `"model"` em
   `src/providers.py` para bater com o `ollama list`.
3. **`.env` na raiz do projeto** — para o Ollama local **não é preciso configurar nada** (sem
   chave, sem URL). Basta, se quiser, criar um `.env` a partir do modelo:
   ```
   copy .env.example .env
   ```
   (Só usa `.env` de verdade se um dia trocar para Kaggle/Groq/OpenAI — lá sim, `KAGGLE_BASE_URL` etc.)

---

## 3. Como o pipeline funciona (mapa rápido)

Para cada palavra `etimono > forma`, o `agent_boost.solve`:

```
latin      o código chama latin_form (Collatinus); o modelo só ESCOLHE a análise e justifica o accent
   ↓
século a século (19 séculos com regras):
   • filtro:   esconde as regras cujo som não está na forma atual      (tools/rule_filter.py)
   • CLASSIFICAR 1 chamada: "quais destas regras se aplicam, em ordem?"  (tarefa de discriminação)
   • para cada regra escolhida:
       - escreve a forma (explicar → escrever)                          (escritor)
       - check_step valida; se reprovar, re-tenta até 3 vezes           (tools/check.py)
       - o código guarda a forma e o passo (o modelo nunca copia formas)
   ↓
finish     o código monta a resposta no formato do schema
```

+ **few-shot do júri** injetado no system prompt (palavras parecidas, derivações completas).
+ **best-of-N** (opcional): repete tudo N vezes e guarda a de mais passos aceitos.

Por que isso funciona para um modelo pequeno:
- cada chamada é **uma decisão pequena e verificável**, não uma geração longa;
- o **espaço de busca encolhe**: para `cantare`, o filtro corta de 146 → 41 regras no total e,
  por século, o classificador vê no máximo 5 regras (em vez de até 22);
- o **exemplo resolvido** do júri mostra o método concreto a imitar;
- o `check_step` **repara** a forma errada antes de virar passo.

---

## 4. Passo a passo para rodar

### 4.1 Testar o few-shot isoladamente (sem modelo)
```
python -m src.jury_examples cantare --corpus data/dataset/phonetics/test.json --k 2
```
Deve imprimir 1–2 derivações completas do júri (ex.: `cinerem > cendre`, `bonitate > bonté`).

### 4.2 Testar o filtro de regras isoladamente (sem modelo)
```
python -m src.tools.rule_filter "[kantā́rĕ]"
```
Mostra quais regras sobrevivem para a forma de `cantare`.

### 4.3 Rodar o pipeline no dev (8 palavras)
```
python -m src.run configs/qwen8b_boost.json --split dev
```
- Gera `runs/agent/qwen8b_boost/dev_predictions.json`, `dev_evaluation.json`, `dev_report.md`,
  `dev_summary.md` (a avaliação é automática no fim).
- É **retomável**: palavras já respondidas são puladas; se parar, rode de novo.
- Para rodar 3 vezes (a resposta muda entre execuções):
  ```
  python -m src.run configs/qwen8b_boost.json --split dev --repeats 3
  ```

### 4.4 Ler o resultado
Abra `runs/agent/qwen8b_boost/dev_summary.md` (uma linha por run + média) e o
`dev_report.md` (tabelas). A métrica-alvo é **recall** (coluna "recall" / "jury steps found").

---

## 5. O trecho exato alterado no `run.py`

Se preferir aplicar à mão em vez de copiar o `run.py`, substitua o bloco de dispatch do agente
(o `if config.get("agent") in (...)`) por este — acrescenta só o `"boost"`:

```python
agent_kind = config.get("agent")
if agent_kind in ("stepwise", "century", "team", "boost"):
    if agent_kind == "team":
        from .agent_team import solve as solve_steps
    elif agent_kind == "century":
        from .agent_century import solve as solve_steps
    elif agent_kind == "boost":
        from .agent_boost import solve as solve_steps
    else:
        from .agent_steps import solve as solve_steps
    word_arg = f"{e['etymon']} > {e['text_form']}"
    if agent_kind == "boost":
        res = solve_steps(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                          word=word_arg, turn_sleep=config.get("turn_sleep", sleep),
                          **{k: config[k] for k in ("filter_rules", "jury_corpus", "jury_k",
                                                    "exclude_split", "best_of_n") if k in config})
    else:
        res = solve_steps(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                          word=word_arg, turn_sleep=config.get("turn_sleep", sleep),
                          **{k: config[k] for k in ("filter_rules", "thinking", "force_conditions", "plan_century") if k in config})
```

---

## 6. Controle de vazamento (importante para "melhor sistema possível")

Usar as respostas do júri como few-shot é legítimo **desde que o modelo não veja a resposta da
palavra que está resolvendo**. O `jury_examples.py` já:
- **exclui sempre o etimônimo-alvo**;
- aceita `exclude_split` para descartar um split inteiro.

Regra de bolso conforme o que você avalia:
| Avalia em | Corpus few-shot seguro |
|---|---|
| **dev** | `test.json` (conjuntos disjuntos) — é o default do config |
| **test** | um corpus **disjointo do test** (ex.: só dev, ou palavras de outros anos) |
| dev + test | um corpus externo de derivações do júri, fora de dev e test |

O config default usa `test.json` como corpus e avalia em **dev** → sem vazamento. **Antes de avaliar
em test**, troque `jury_corpus` (ou use `exclude_split: "test"`).

---

## 7. Caminho de iteração até 0.25

Ordem sugerida (mude uma coisa por vez e meça):

1. **Base** — o config já vem com `best_of_n: 3`. Para isolar o ganho do pipeline em si, você pode
   medir também com `best_of_n: 1`. Anote o recall médio.
2. **best-of-N** — já ligado (`best_of_n: 3`): roda 3× e guarda a de mais passos aceitos. Costuma
   subir bastante pela variância alta. (Triplica o tempo; o Ollama local não tem rate limit, então
   o custo é tempo.)
3. **Aumentar few-shot** — `jury_k: 3` se o contexto permitir.
4. **Desligar o filtro** (`filter_rules: false`) só para diagnosticar: se o recall SOBE sem filtro,
   o filtro está cortando regra boa; se CAI, o filtro ajuda.
5. **Ajustar o prompt do classificador/escritor** em `agent_boost.py` (`CLASSIFIER`, `WRITER`) —
   são prompts próprios, não os de `prompts.py`.

Critério de parada: recall médio ≥ **0.25** em ≥2 runs no dev.

---

## 8. Ramo opcional: fine-tuning (você disse "não sei", então fica adiado)

O caminho principal acima é **100% inferência** (não treina nada). Se após iteração o recall
estacionar abaixo de 0.25, o próximo degrau seria **afinar o Qwen3-8B** com derivações do júri
(corpus disjointo de dev/test). Isso exige computação de treino e um corpus maior; é um projeto à
parte. Avise se quiser que eu monte esse ramo.

---

## 9. Solução de problemas

| Sintoma | Causa provável | Correção |
|---|---|---|
| `ModuleNotFoundError: pycollatinus` | ambiente sem a dependência | `pixi install` / `pixi shell` |
| `connection refused` em `localhost:11434` | Ollama não está no ar | `ollama serve` (§2) |
| `model not found` / resposta vazia | o tag difere do instalado | confira `ollama list` e ajuste `"model"` em `src/providers.py` |
| erro de `response_format`/`json_schema` ou JSON quebrado | Ollama antigo ou streaming | atualize o Ollama; se persistir, tente `"stream": false` no provider `ollama` e/ou me avise |
| Few-shot vem vazio (`few-shot disabled`) | corpus errado ou todas as palavras excluídas | checar `jury_corpus` e `exclude_split` (§6) |
| Muitas formas `REJECTED` pelo `check_step` | o escritor está longe do certo | é o esperado; o reparo tent 3×. Se persistir, revisar `WRITER` |
| Recall ~0 mesmo com passos | formas em IPA ou sem colchetes | o config já usa `convert_ipa: true`; verificar `dev_report.md` (tags `ipa_symbol`) |

---

## 10. O que foi validado aqui (sem o modelo ao vivo)

- Sintaxe e imports de `agent_boost.py`, `jury_examples.py`, `run.py`: **OK**.
- `_proxy_score` (escolha do best-of-N): **OK**.
- Recuperação few-shot em `dev.json` e `test.json`: **OK** (trouxe exemplos completos do júri).
- `latin_form("cantare")` → `[kantā́rĕ]`: **OK**.
- Filtro de regras para `cantare`: **146 → 41** regras; o Ve s. traz `palat_ka` (o passo 2 do júri): **OK**.
- Arquivos gravados em **UTF-8 sem BOM**: **OK**.

A única parte não testada aqui é a chamada real ao `qwen3-vl:8b` no Ollama (precisa do seu modelo
no ar). O restante da cadeia está verificado.