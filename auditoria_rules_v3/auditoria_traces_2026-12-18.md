# Auditoria V3 — normas, interpretação, truncamento (2026-12-18)

Alvo: o pipeline V3 (`src/agent_boost_v3_writer.py`, `src/writer_experimental.py`, `src/tools/check_v3.py`, `src/tools/rules_v3.py`, `src/tools/rules_v3.csv`).

Evidência de partida: a execução parcial `runs/agent/qwen8b_boost_v3_writer/20261219T011000923036Z_11c39d95` (6 de 8 palavras de `dev`, 1ª repetição). A pasta continua intacta.

Referência fonética: Léonard, *Exercices de phonétique historique* (skill `leonard-phonetique-historique`).

## Resumo

| Achado | Estado | Commit |
|---|---|---|
| A. 73 de 367 chamadas truncadas (`finish=length`) | corrigido: ordem do schema, `maxLength`, nova tentativa sem o texto truncado | 55bedc6 |
| B. 9 de 28 etapas aceitas estavam erradas | 7 agora rejeitadas pelo `check_step`, 1 barrada no agente (`origin_applied`), 1 era consequência | b2cb2e0, 086a047, 357ec02 |
| B. retorno de posição não dizia qual som mudar | o retorno nomeia os sons possíveis | 3c7f0ae |
| diagnóstico `rule_filters` fixo | reflete `filter_rules` | 82830e2 |
| C/F. erros do catálogo e 10 exemplos recusados | corrigidos via `CORRECTIONS`; todo exemplo ativo passa no `check_step` | a6bf939 |
| F.5 fenômenos ausentes | 25 regras novas, cada uma com página e exemplo de Léonard | d905cdf |

Suíte: 78 testes na passagem → **102 testes passam**. Ruff e mypy (comandos da passagem, §9) sem problemas. Arquivos alterados em UTF-8 sem BOM, e `ast.parse` válido.

## A. Truncamento

- **Medido no trace**: WRITER 65 de 261 chamadas, classificador 7 de 100, latin 1 de 6.
- **Não é limite de contexto**: o maior prompt teve 1.338 tokens, e 1.338 + 512 < 3.072.
- **Causa no WRITER**: `explanation` vinha antes de `new_form` no schema. O modelo gera os campos nessa ordem, entrava em laço na explicação e nunca chegava à forma.
- **Causa no classificador**: o campo `reason` não tinha limite.
- **Por que a nova tentativa falhava**: a resposta truncada voltava como mensagem do assistente, e o modelo a reproduzia idêntica.
- **Correção**:
  - ordem do schema `possible`, `new_form`, `explanation`;
  - `maxLength` em `explanation` (200), `reason` (120) e `accent_justification` (200, schema local à V3);
  - após `invalid_json`, só o retorno é reenviado.
- **Verificado ao vivo**: o Ollama 0.40.16 respeita `maxLength` (a explicação foi cortada em 80 caracteres, com `finish=stop`) e gera os campos na ordem do schema.
- **Palavra perdida**: foi a 6ª (CINEREM), não a 1ª. As duas tentativas do classificador no XVIIIe s. foram truncadas, e o `break` descartou o resto da palavra. Decisão do usuário: **manter o `break`**.

## B. Interpretação das regras pelo validador

Etapas aceitas na execução antiga, reconferidas com o código atual (script somente leitura): **28 etapas; 21 continuam aceitas, 7 agora são rejeitadas**.

| Etapa | Erro (Léonard) | Estado agora |
|---|---|---|
| `a_init_palat` [k̮antā́rę]→[k̮ẹntā́rę] | *a* entravado (n+t) mantém-se | rejeitada (posição) |
| `assourd` [bọnẹtā́ęt]→[pọnẹtā́ęt] | só consoante final | rejeitada; o retorno indica o `t` final |
| `loi_position` [pǫ̃nẹtā́ę]→[pǫ̃nętā́ę] | só a tônica | rejeitada; o retorno indica `ā́` |
| `spir_g_ei` [rḗgĕ]→[rḗgyy] | apagou o contexto `ĕ` | rejeitada; o retorno indica o `g` |
| `s_preconson` [pekk̮ā́tōs]→[pekk̮ā́tō] | -s final é `s_final` (XIIIe s.) | rejeitada |
| `bartsch_1` [t̮ẹ́nĕrĕm]→[t̮íę̯nĕrĕm] | ẹ́ < ĭ, não < á | rejeitada (a cadeia começa no 1º estágio) |
| `bascule` [t̮íę̯…]→[t̮íe…] | o acento não se moveu | rejeitada (verificação de forma) |
| `dental_ka` [k̮ẹ́nĕrĕm]→[t̮ẹ́nĕrĕm] | som certo, regra e data erradas (é `dental_ke`) | o `check_step` aceita o som; o agente põe a regra de lado porque `palat_ka` não foi aplicada (`origin_applied`) |
| `nasal_e` [k̮ẹntā́r]→[k̮ẹ̃ntā́r] | consequência do erro de `a_init_palat` | não ocorre mais, porque a etapa anterior é rejeitada |

### Mecanismos introduzidos (`check_v3.py`)

- **Verificações de posição** (`_CONDITION_CHECKS`). Cada uma devolve False só quando a violação é certa; na dúvida, a regra é permitida.
  - Antes desta auditoria havia 6 regras com verificação; agora há 17.
  - Novas nesta auditoria: `assourd`, `s_preconson`, `t_final_apres_V`, `a_init_palat`, `loi_position`, `diph_fr_a`, `spir_g_ei`, `palat_ge_forte`, `kl_gl_interv`, `nasal_i_u`, `kw_forte`.
- **Verificações de forma** (`_FORM_CHECKS`):
  - `bascule`: o acento muda de vogal;
  - `prothese`: só se acrescenta `ĭ` antes de s + consoante inicial;
  - `yod_bry`: os mesmos sons, em outra ordem.
- **Cadeias começam no estágio 0**. Como cada regra é aplicada uma vez por palavra, a mudança deve partir do 1º estágio da cadeia.
  - Exceções justificadas (`CHAINS_MAY_START_LATER`): `labiales_impl`, `oe_final_amuis` e `ue_oe`. Seus estágios intermediários são produzidos em outro século ou por outra regra.
- **Origem para `change` idêntico** (`rules_v3.origin_applied`): `dental_ke` só depois de `palat_ke`, e `dental_ka` só depois de `palat_ka`.
  - O teste é feito na hora de aplicar a regra, não na montagem do pool, porque `palat_ke` e `dental_ke` caem no mesmo século.
- **Retorno de posição**: diz "here it can only change `X` (sound N)", ou que nenhum som da palavra atende à condição.
- **Palatais decompostas**: `š`, `ž` e `ç` chegam como s/z/c + caron ou cedilha, e `_is_palatal` passou a reconhecê-las. Sem isso, o exemplo de `a_init_palat` (CABALLOS) era recusado.

### Limitação que permanece

O validador compara sons, não a origem de cada som. Os casos que só a origem distingue continuam permitidos:

- `au_l_o` (au̯ < a + ł, XVIe) contra o au̯ latino;
- `o_l_u` contra `au_u_coalesc` (ǫ́u̯ < ł contra ǫ́u̯ < au̯ + u̯, ambos no XIIe);
- `kw_forte` intervocálico após síncope.

Também permanece o tratamento genérico das 24 regras que misturam contexto e alvo nos estágios (fora do escopo).

## C. Adequação das normas

O texto das regras conferidas confere com Léonard:

- `spir_g_ei`;
- `palat_ke`/`dental_ke`/`palat_ka`/`dental_ka` (k > k̦ > ț em duas etapas);
- `bartsch_1`, `a_init_palat`, `s_preconson`, `assourd`, `loi_position`, `init_fermeture`, `t_final_apres_V`.

A notação `k̮/t̮/n̮` do catálogo coincide com o gabarito, embora a skill escreva `k̦/ț/n̦`.

**Conclusão**: as normas estavam essencialmente corretas; a falha estava na interpretação feita pelo validador e no uso do catálogo.

## D. Análise crítica independente — veredito

**Confirmado**:

- os motivos de rejeição são específicos;
- a resposta idêntica é detectada antes do `check_step`;
- a recusa é distinguida da falha;
- os erros de `assourd`, `bartsch_1` e `spir_g_ei` ocorreram;
- a falta de origem e contexto no validador procede.

**Parcial**:

- `dental_ka` tem o som certo, mas a regra e a data erradas;
- os exemplos "plausíveis" só valem isoladamente: em BONITATE falta a síncope pretônica.

**Incorreto**:

- o exemplo `amuis_fin` foi transcrito errado (o real é [bọnẹtā́ętę]→[bọnẹtā́ęt]);
- o truncamento atingiu a 6ª palavra, não a 1ª;
- as recusas não param a derivação: só pulam a regra.

**Faltou na crítica**: `a_init_palat`, `s_preconson`, `loi_position`, `bascule`, a coluna `after` ignorada, a causa do truncamento e o retorno de posição sem alvo.

## E. "Informações históricas.docx"

Cada item foi confirmado pelo usuário antes de entrar no plano.

| Item | Decisão |
|---|---|
| venv 3.13, `-X utf8 -B`, pytest + Ruff + mypy | mantido |
| arquivos V3 sem BOM + `ast.parse` | incluído na verificação de cada passo |
| "~13 exemplos rejeitados" | medido: 10 de 76; corrigidos (passo 8) |
| lacunas do catálogo | implementadas antes da execução dev (passo 9) |
| `ae_oe` (duas datas), âmbito de `labiales_impl` | **decisão humana pendente** |
| estouro de `num_predict` "sem diagnóstico" | superado (achado A) |
| arquitetura autônoma think→act→observe | **decisão estratégica pendente** (ver abaixo) |
| V3×V2, pixi×venv, legado | fora deste trabalho |

## F. Catálogo

### Correções (passo 8, `CORRECTIONS` em `audit_rules.py`)

- `kt_ps`: o ramo `ps > ss` (só Straka, sem fonte Léonard) foi retirado; fica `kty > tty` no IIe s. (L p.148).
- `prothese`: `s + C > ĭs + C`, legível, com verificação de forma.
- `retab_fin`: `Ø > R ; Ø > C`, legível. Continua oferecida a toda palavra no XVIIe s.
- `palat_ke_interv`: `V + k + e, i > V + y + t͜s`. A sonorização fica com `sonorisation`, e a data saiu do campo `change`.
- `beta_amuis`: `β > Ø ; β + ŭ > u̯`, a coalescência de CLAVUM (L p.43). A regra "ŭ > u̯" prevista no plano foi absorvida aqui, como no livro.
- `g_a_y` termina em `yy`; `g_ou_amuis` passa ao Ve s.; `y_init` usa `d̮`.
- 10 exemplos reescritos como um único passo acentuado, na notação das formas: `ae_oe`, `palat_ky`, `bartsch_1`, `nasal_prefermeture`, `monoph_ae`, `labiales_impl`, `nasal_a`, `s_final` e outros.
- Novo teste: todo exemplo de regra ativa passa no `check_step`, passo a passo, sem lista de exceções.

### Regras novas (passo 9, `NEW_RULES`)

Cada regra tem página de Léonard, data, condição e exemplo do livro que passa no `check_step`. Um teste garante que nenhum exemplo usa étimo de `dev` ou `test`.

| Fenômeno | Regras | Fonte |
|---|---|---|
| g + e, i forte > d͜ž | `palat_ge_forte` | L p.123 (GENTEM) |
| kl, gl intervocálicos > l̮ | `kl_gl_interv` | L p.144-146 (MACULAM) |
| desfechos de ł vocalizado | `au_l_o`, `eau_transition`, `eau_bascule`, `eau_monoph`, `o_l_u`, `iu_l_i` | L p.90-97 |
| nasalização de i, ü e abertura | `nasal_i_u`, `nasal_i_u_ouv` | L p.76-78 |
| tritongos de coalescência | `trit_ie_i`, `trit_uo_i`, `au_u_coalesc`, `trit_uo_u`, `trit_uo_u_reduc`, `trit_ie_u` | L p.47-48, 62-67 |
| labial + y, mny | `labial_y`, `mny_mmy` | L p.160-164 |
| ṅ + k/g + e, i; ṅ + y | `palat_ng_ei`, `palat_ng_y` | L p.87-88, 137-139 |
| kw/gw forte, w germânico | `kw_forte`, `w_germ`, `gw_germ_g` | L p.176-177 |
| ss + y | `palat_ssy` | L p.152-153 |
| bry, pry, try | `yod_bry` | L p.154-155 |

Escolhas de modelagem:

- `palat_ng_y` escreve só `ṅy > n̮`; o yod de transição fica com `yod_transition`, como as demais palatalizações do catálogo.
- `palat_ng_ei` e `kw_forte` aceitam também `n`/`ku̯`, porque `latin_form` escreve `nk` sem `ṅ` e `ku̯` em vez de `kw`.
- O exemplo de `trit_ie_u` (DEUM) aplica a cadeia da tabela do cap. 5; não há ficha transcrita.

### Não acrescentadas (o livro não dá exemplo transcrito ou a cadeia não cabe numa regra)

- `ọ + i̯` com fusão tardia (*croix, voix*): sem transcrição no livro. `oi_ue` cobre só `ǫ́i̯`.
- kw/gw intervocálico (gw > γw > w > u̯, ÁQUA > *eau/ève*): divisão dialetal e cadeia longa.
- ẹ́ (< á) + u̯ > yœ̣́ (PALOS > *pieux*): desfecho alternativo de `ẹ́u̯`, que não se distingue sem a origem.
- O ramo popular de -eau (yáu̯ > yọ́) fica só nas condições de `eau_bascule`.

## Decisões pendentes

1. **Arquitetura autônoma** (docx). O objetivo original é um agente think→act→observe, com estado e N turnos até concluir ou atingir `max_steps`. A V3 é um pipeline fixo por século: o classificador escolhe as regras, o WRITER aplica e o validador julga. Mudar a arquitetura é decisão estratégica, a tomar depois de medir a V3 corrigida.
2. **`ae_oe`**: duas datas (oe Ier s.; ae Ier-IIe s.).
3. **Âmbito de `labiales_impl`**.
4. **D1(A)**: `diph_romane_e/o` escrevem `íę`/`úǫ` sem `̯`. **D7(B)**: ficou fora deste trabalho.

## Problemas de entrada (`latin_form`), só registrados

- Escreve `ku̯` em vez de `kw`, e o `kw` de `sonorisation` nunca casa.
- Escreve `nk` sem `ṅ`, embora use `ṅn` em *gn*.
- Às vezes erra a quantidade: GĔNTEM apareceu como `ḗ`.
- O nó latin escolhe entre análises que podem estar todas erradas.

## Medição após as correções (NIGRUM > noir, fora de dev/test)

Uma derivação completa com o código final, rodada por script avulso; nenhuma pasta de `runs/` foi criada.

- **Truncamento**: 45 chamadas, **0 com `finish=length`** (antes: 73 de 367, 20%). Classificador 11, WRITER 33, latin 1, todas `finish=stop`.
- **Qualidade**: só 2 etapas aceitas (`consonif`, `r_uvulaire`); 26 rejeições do `check_step`, todas corretas.
- **Erros do WRITER**: em `amuis_m_final` (m > Ø), trocou `ŭ` por `ĭ` ou `u` em vez de apagar o `m`. Também escreveu `w̃` e `ů`. Como o `m` nunca caiu, nenhuma regra vocálica posterior casou, e a forma parou em [nī́grŭm].
- **Erros do classificador**: escolheu regras inaplicáveis (`syncope_pen` num paroxítono, `hiatus_y_w` sem hiato, `palat_ge_forte` sem g + e, i).
- **Entrada**: `latin_form` escreveu `ī` (o étimo é NĬGRUM).
- **Conclusão**: o validador e o retorno funcionam. O gargalo agora é a capacidade do modelo de 8B de escrever uma única mudança e de escolher regras aplicáveis. A execução dev vai medir isso nas 8 palavras.

## Correções de 19/12

Esta rodada partiu da execução dev interrompida em `runs/agent/qwen8b_boost_v3_writer/20261219T030749281449Z_539aca2b`, que permanece intacta. Só CANTARE terminou, e errado: [kantā́rĕ] → [kãntā́r̮d͜ž], em 70 chamadas, com 1 `finish=length` e 28 `no_change`.

### O que a execução mostrou e o que mudou

| Commit | Achado | Correção |
|---|---|---|
| 804689e | `hiatus_y_w` aceito num ĕ final, sem hiato; `y_init` aceito em yy depois de vogal; `palat_ng_ei` aceito em ṅk + t, a; `retab_fin` sem verificação | posições verificadas: vogal seguida de vogal; y no início ou depois de consoante; n + k, g + e, i; uma consoante acrescentada no fim, nunca R depois de -er |
| bf16896 | os desfechos de `vocal_l` e de `au̯` latino têm o mesmo `change` | 7 regras (`dental_ke`, `dental_ka`, `au_l_o`, `o_l_u`, `iu_l_i`, `eau_transition`, `au_u_coalesc`) só são oferecidas se a regra de origem (`after`) já foi usada; `au_u_coalesc` passa a vir depois de `au_monoph` |
| 83cebf4 | o classificador escolhe regras cuja posição não existe na palavra, e a mesma regra é tentada de novo depois de a forma mudar | as regras sem posição possível são tiradas da lista, e cada regra escolhida é conferida de novo na forma atual antes do WRITER (`no_longer_applicable`) |
| 5032030 | as regras de um século eram escritas na ordem do classificador | ordem de `date_start`, sem pôr uma regra antes da sua origem (`reordered_periods`) |
| 5cc5409 | o retorno nomeava o alvo só depois do erro | o pedido ao WRITER já diz quais sons a regra pode mudar (ex.: "`m` (son 6)") |
| 172fa1a | `latin_form` escrevia `nk` e `ku̯` | normalização do cap. 1: n + k, g > ṅ; ku̯, gu̯ > kw, gw (`latin_normalized`) |
| 29095ba | o teste da regra ilegível dependia de uma regra que deixou de ser ilegível | usa uma regra sintética |
| 8d438b4 | as sondas abaixo aceitaram `init_o_u` num ọ final, `consonif` numa vogal plena e `u_long_palat` num ŭ | posições verificadas: 1º núcleo átono antes da tônica; i, u ao lado de uma vogal; u que não é breve |

### Sondas (palavras fora de dev/test, script avulso, sem pasta em `runs/`)

| | NIGRUM antes | NIGRUM depois | MURUM depois |
|---|---|---|---|
| Chamadas | 45 | 34 | 30 |
| `finish=length` | 0 | 0 | 0 |
| Etapas aceitas | 2 | 4 | 3 |
| Forma final | [nī́grŭm] | [nī́grw] | [mū́Rẅm] |

- `amuis_m_final` passou a ser aceito em NIGRUM, com o alvo nomeado. Em MURUM, continuou `no_change`.
- As etapas erradas aceitas nas sondas (`init_o_u`, `consonif`, `u_long_palat`) motivaram o 8d438b4. Agora são rejeitadas.
- `latin_form` continua a escrever `ī` em NĬGRUM. A normalização não corrige quantidade.

### Não implementado nesta rodada

- Pular uma regra que já falhou na mesma forma, e a quantidade vocálica latina por pycollatinus: propostas, mas sem aprovação.
- Continuam pendentes: as duas datas de `ae_oe`, o âmbito de `labiales_impl`, a notação dos ditongos (D1-A), o tratamento genérico das 24 regras com contexto (D4) e a arquitetura autônoma.

## Execução dev de 19/12 (código 8d438b4)

Pasta `runs/agent/qwen8b_boost_v3_writer/20261219T033304791877Z_cc75a685`: 8 palavras × 3 repetições, 1.143 chamadas, cerca de 43 minutos.

| Métrica | Valor |
|---|---|
| `finish=length` | 3 de 1.143 (0,3%); antes, 73 de 367 (20%) |
| Chamadas por nó | latin 24, classificador 307, WRITER 812 |
| Resultados do WRITER | aceitas 80, `no_change` 444 (55% das chamadas), `check_rejected` 265, recusas 18, `invalid_form` 5, `origin_missing` 3, `no_longer_applicable` 2 |
| Classificador | 0 séculos perdidos, 3 respostas inválidas, 30 séculos reordenados por data |
| Forma latina certa | 5,3 de 8 (4–6) |
| Forma final certa | 0 de 8 nas três repetições |
| Recall / precisão das regras | 0,03 / 0,09 |
| Ordem / datas | 1,00 / 0,94 |

- **O truncamento está resolvido.** O gargalo agora é o WRITER, que devolve a forma sem mudança em mais da metade das chamadas.
- Exemplo: BONITATE parou em [bŏnĭtā́t] nas três repetições. Nenhuma regra vocálica conseguiu tirar as quantidades latinas da forma.
- **Etapas erradas ainda aceitas:**
  - `boulev_quant`, que só tem curinga: [púṅnōs] → [púṅnās], o ō virou ā;
  - `retab_fin`: [pekk̮ā́tō] → [pekk̮ā́tōr], restaurou um r que nunca existiu (o -s caiu);
- O nó latin escreveu [Rḗgĕm], com R uvular já no latim, numa das três repetições de REGEM.
- Não há termo de comparação com a V2 nesta execução. Nada aqui permite dizer que a V3 supera a V2.

## Decisões D-1 a D-8 e execução dev de 19–20/12

### Decisões e commits

| Item | Decisão | Commit |
|---|---|---|
| P1: regras oferecidas onde a posição não existe (100 de 278 `no_change` eram regras impossíveis) | verificar a posição de `loi_position`, `boulev_quant`, `velar_l`, `r_final`, `t_final_apres_C`, `amuis_m_final` | 896fbe2 |
| D-1: 65 repetições de (regra, forma) que já falhou, 130 chamadas, 0 sucessos | pular e registrar (`skipped_repeat`) | 800df3b |
| D-5: notação dos ditongos | alinhar ao gabarito: sem `̯` no 2º elemento em `bartsch_1`, `diph_cond_e`, `diph_cond_o`, `diph_fr_o` | 95c0a93 |
| D-3: `ae_oe` | duas regras: `ae_oe` (oe e ae caso 1 > ẹ, Ier s.) e `ae_ouv` (ae > ę, IIe s.), L p.10 | bce9b8d |
| D-4: `labiales_impl` | estrito: p, b, v + s, t > f > Ø; m + C > n | 8509e39 |
| D-2: quantidade por posição tomada como quantidade da vogal (NIGRUM, GENTEM) | corrigir só na V3 (`src/tools/latin_v3.py`); nenhuma palavra de dev muda | cfddc9d |
| D-8: o WRITER copiava a forma (444 de 812 chamadas) | edições por posição `{son, ancien, nouveau}`; o código monta a forma | 11244f0 |
| D-7 e D-6 | pipeline fixo mantido, V4 depois; verificações por regra mantidas | b15cb33 (ADR 0001) |
| Sonda pós-D-8: o modelo tirava o acento da tônica em `nouveau` (12 de 27 rejeições) | se a forma montada ficar sem tônica, o acento volta à 1ª vogal do `nouveau` | c7d3026 |
| docx | não usado | — |

Sondas fora de dev/test (nigrum, murum, tela, script avulso): `no_change` caiu de 55% para 8% das chamadas do WRITER com D-8; depois de c7d3026, as etapas aceitas subiram de 12 para 29. Prompt máximo: 1.080 tokens (+512 ≤ 3.072).

### Antes e depois (dev, 8 palavras × 3 repetições, mesmas métricas)

Antes: `20261219T033304791877Z_cc75a685` (código 8d438b4). Depois: `20261219T065632143102Z_1712db49` (código c7d3026). A 3ª repetição terminou só às 00:04 de 20/12: a máquina ficou suspensa no meio, então o tempo dela não vale como medida.

| Métrica | Antes | Depois |
|---|---|---|
| Chamadas | 1.143 | 920 |
| `finish=length` | 3 | 1 |
| Chamadas do WRITER | 812 | 575 |
| Etapas aceitas | 80 | 306 |
| `no_change` | 444 (55%) | 30 (5%) |
| `check_rejected` | 265 | 229 |
| Recusas do WRITER (certas / total) | 13 / 18 | 8 / 8 |
| Repetições de (regra, forma) que já falhou | 65 (130 chamadas) | 0 (26 puladas) |
| Forma latina certa | 5,3 / 8 | 5,3 / 8 |
| Forma final certa | 0 / 8 | 0 / 8 |
| Recall / precisão das regras | 0,03 / 0,09 | 0,05 / 0,05 |
| Ordem / datas | 1,00 / 0,94 | 1,00 / 0,97 |
| Média do score por palavra | 0,0678 (0,055–0,093) | 0,0702 (0,053–0,098) |

- **O WRITER deixou de ser o gargalo.** Ele escreve a mudança pedida, e as recusas ficaram todas certas.
- **O score não mudou.** A diferença (0,0024) está dentro da variação entre repetições. A precisão caiu porque agora passam mais etapas, e a maioria não está no gabarito.
- **O gargalo agora é o validador e a escolha das regras.** Brechas medidas em 1712db49:
  - regra de vogal átona aceita mudando a tônica: 11 etapas (`init_centr` 9, `affaib_fin` 1, `init_fermeture` 1), o que produz `é̥`, um e central tônico impossível; em cc75a685 eram 0;
  - ditongos com vogal inserida a mais aceitos (`ę́ę`, `ęę`): 14 formas;
  - regras com contexto: das 26 etapas aceitas, pelo menos 2 estão erradas (`denasal` [kẹ̃́ẹ̃nd] → [kẹ̃ẹ́nd], que move o acento; `epenthese` [kẹ́nrę] → [kẹ́nndrę], que duplica o n). Conforme o ADR 0001, D-6 fica reaberta;
  - das 38 etapas aceitas graças a c7d3026, 22 são `boulev_voc_*` na direção certa; só 1 pôs o acento num e̥ (`affaib_fin`).
- Sondas (fora de dev): `nasal_diph_*` aceita sem consoante nasal depois da vogal, `g_ou_amuis` em `gr`, `hiatus_e` sem hiato e `ě` (caron) aceito pela notação.
- Novas falhas mais frequentes do WRITER: `bascule` (30 rejeições, só diacrítico) e `retab_fin` (29 inserções erradas).
- Não há comparação com a V2. Nada aqui permite dizer que a V3 supera a V2.

## Próximo passo

1. Fechar as brechas do validador acima, bloqueando só violações certas: regra átona na tônica, e central tônico, vogal inserida a mais nos ditongos, nasalização sem consoante nasal, `ě` na notação.
2. Reabrir D-6 com os dois casos medidos.
3. Pendências de notação: `ou_eu`, `o_l_u`, `au_u_coalesc`, `trit_ie_i`, `trit_uo_i`, `trit_ie_u` ainda escrevem `̯`.
4. Hipóteses registradas: a redação da condição de `syncope_pen`; os filtros de `init_centr` e `init_fermeture` casam com `ē`.
5. Comparar V3 e V2 no mesmo split antes de qualquer afirmação; o split test continua reservado.
