# Relatório técnico: agentes de LLM para derivação fonética histórica do francês

**Experimento:** linhagens de agentes Sara (Loop1–Loop6, workflow), V3 local e Fireworks (Loop6-FW, V2, V2.1, V2.2)
**Modelos:** Qwen3 8B, Qwen3 14B, Qwen3 27B e GPT-5 (referência)
**Data do levantamento:** 21/12/2026
**Escopo:** análise das corridas e do código já existentes. Nenhuma corrida nova foi feita para este relatório.

---

## Sumário executivo

1. **A tarefa.** O agente parte de um étimo latino e deriva a forma do francês moderno. Cada etapa é uma regra de mudança sonora datada, escrita na notação de Bourciez. A avaliação usa um conjunto dev de 8 palavras: *cantare, bonitate, pugnos, regem, peccatos, cinerem, meliorem, calidum*.
2. **Modelos pequenos não fazem a derivação sozinhos, sem controle externo.** Nas arquiteturas em que o modelo decide quase tudo, os Qwen de 8B e 14B ficaram entre 0 % e 7 % de recall de etapas e acertaram 0 de 8 formas finais:
   - baseline;
   - Loop1–Loop4;
   - Loop5 e Loop6;
   - Loop6 rodando no Fireworks.

   Com a mesma arquitetura, o GPT-5 chegou a 25–44 % de recall e a 2–5 formas finais.
3. **Os resultados só mudaram de patamar quando o código passou a controlar o fluxo.** A linhagem Fireworks V2.1/V2.2 chegou a **43–58 % de recall e 4–7/8 formas finais** com Qwen de 8B e 14B. Nessas versões o código controla:
   - o avanço no tempo;
   - a elegibilidade das regras;
   - a escrita das formas;
   - a parada.

   O modelo só escolhe entre as regras que o motor já verificou como aplicáveis.
4. **O ganho não pode ser creditado ao modelo.** Na V2.2 cerca de **75 % dos turnos de regra são forçados**: só há uma regra pendente e o modelo apenas a confirma. Além disso, a V2 em diante usa uma **cópia corrigida do motor de derivação**. O motor determinístico original marca 47 % e 4/8; o motor corrigido não foi medido sozinho.
5. **A variabilidade é alta.** Num piloto de 2 palavras, a mesma configuração variou entre 30 % e 70 % de recall. A maior parte das configurações de 8 palavras tem **uma única corrida**. As mesmas 8 palavras serviram para ajustar e para avaliar.
6. **Recomendação principal.** Antes de atribuir mérito a qualquer versão, medir o motor corrigido sem LLM. Depois disso:
   - avaliar num conjunto de teste separado;
   - repetir cada corrida pelo menos 3 vezes com semente fixa;
   - não sobrepor corridas no mesmo deployment.

---

## 1. Objetivo e tarefa

O objetivo foi descobrir se um modelo aberto e pequeno (Qwen3 8B ou 14B) consegue fazer uma derivação fonética histórica auditável, quando apoiado por ferramentas e pela estrutura de controle certa. Derivação auditável quer dizer uma sequência de regras datadas, cada uma com a forma resultante.

Para cada palavra, o agente precisa:

1. fixar a **forma latina** de partida (quantidade vocálica e acento);
2. **avançar no tempo**, período a período ou século a século;
3. **selecionar** as regras de mudança que se aplicam em cada período;
4. **ordenar** as regras quando duas competem pelo mesmo segmento (por exemplo, síncope antes ou depois da sonorização);
5. **escrever** a forma depois de cada regra;
6. **parar** na forma do francês moderno;
7. **explicar** cada passo.

Na Figura 1, essas sete decisões são as colunas.

**Conjunto dev:** as 8 palavras listadas no sumário. A referência de cada palavra é uma derivação completa, etapa a etapa. As mesmas palavras foram usadas para desenvolver todas as versões; o projeto não tem conjunto de teste separado.

## 2. Métricas

| Métrica | Definição | Origem |
|---|---|---|
| **Recall exato de etapas** | Fração das etapas da referência que o agente reproduziu exatamente: mesma regra e mesma forma resultante. | `dev_evaluation*.json` e `comparison_dev.md` |
| **Precisão exata** | Fração das etapas produzidas que coincidem com a referência. | idem |
| **Formas finais corretas** | Quantas das 8 palavras terminam na forma moderna correta. | idem |
| **Forma latina correta** | Quantas formas de partida coincidem com a referência. | idem |
| **Juiz LLM** | Percentual de etapas que um juiz (Claude Opus 5.5) considerou totalmente corretas: mudança, condições e aplicação. | `runs/judge_dev.md` (só linhagem Sara) |

O recall exato é rígido. Uma etapa certa escrita com notação levemente diferente conta como erro, e por isso o relatório também mostra o juiz LLM. Em compensação, o recall exato é determinístico e serve para comparar todas as linhagens.

---

## 3. Agentes estudados: arquitetura

As versões diferem sobretudo em **quem toma cada decisão**: o modelo livremente, o modelo escolhendo entre opções que o código restringe ou verifica, ou o próprio código. A Figura 1 resume essa divisão; as seções abaixo detalham cada arquitetura.

![Matriz com 11 linhas, uma por agente, e 7 colunas de decisão: forma latina, avanço no tempo, seleção de regras, escrita da forma, ordem entre regras, parada e explicação. Cada célula vale M (modelo decide livremente), R (modelo escolhe entre opções restritas ou verificadas) ou C (código decide). O baseline é M em tudo. As versões seguintes trocam M por R e depois por C, da esquerda para a direita, até a V2.2, que tem R em forma latina, seleção e ordem e C no resto.](figuras/fig1_matriz_responsabilidade.png)

**Figura 1. Quem toma cada decisão em cada arquitetura.**
- **M** (modelo): a decisão fica com o modelo, sem restrição.
- **R** (restrito): o modelo escolhe, mas só entre opções que o código ofereceu ou verificou.
- **C** (código): o código decide, e o modelo não participa.

A matriz foi classificada manualmente a partir do código-fonte listado no manifesto; não é uma métrica. *Como ler:* desça pelas linhas e veja a área "M" encolher. A transição entre o Loop6 e a V2.1 é onde avanço no tempo, escrita e parada passam ao código, e é também onde os resultados mudam de patamar (Figura 2).

### 3.1 Linhagem Sara (repositório `agregation-agent`, commit 093a6d8; resultados em d283c75)

| Agente | Padrão arquitetural | O que o modelo faz | O que as ferramentas e o código fazem |
|---|---|---|---|
| **Baseline** | Prompt único, sem ferramentas | Tudo: forma latina, regras, ordem, formas e explicação | Nada. A variante `ipa-conversion` só converte a notação depois |
| **Loop1** | ReAct com uma ferramenta | Tudo, exceto a forma latina | `latin_form` devolve a forma latina canônica |
| **Loop2** | ReAct com consulta de regras | Escolhe as regras de uma lista por período e escreve as formas | `rules_in_period(periodo)` lista as regras candidatas |
| **Loop3** | Loop2 + exemplo resolvido; no 14B, também `search_rules`/`get_rule` | Igual ao Loop2, guiado pelo exemplo *sancta > sainte* | Devolve as regras e o exemplo |
| **Loop4** | Loop3 + ferramenta de escrita | Decide a regra | `write_form` sugere como a forma fica |
| **Workflow por século** | Grafo LangGraph (`agent_steps.py`) | Em cada século, escolhe as regras e escreve a forma inteira | O código percorre os séculos e decide a parada |
| **Loop5** | ReAct com motor de derivação | Chama `start_derivation`, `apply_rule` e `submit`; escolhe a regra e a ordem | O **motor** aplica a regra e escreve a forma. O contexto cresce a cada turno (máx. 40) |
| **Loop6** | Loop5 com contexto reconstruído | Igual ao Loop5 | O prompt de cada turno é refeito a partir da tabela de derivação, em vez de acumular o histórico |

**Leitura arquitetural.** Do Loop1 ao Loop4, o modelo ganha *informação* (forma latina, catálogo de regras, exemplo), mas continua com o *controle*: decide quando avançar, quando parar e o que escrever. O Loop5 é o primeiro a tirar do modelo uma decisão inteira, a escrita da forma, que passa ao motor.

O Loop5 ainda deixa ao modelo duas decisões críticas. A primeira é avançar no tempo. A segunda é parar: em `derivation.py`, o `submit` só verifica se a palavra existe e aceita derivações incompletas. O Loop6 ataca outro problema, a degradação por contexto longo, mas **não muda quem decide**. Por isso Loop5 e Loop6 aparecem iguais na Figura 1.

### 3.2 V3 local (`src/agent_boost_v3_writer.py`, ADR 0001)

A V3 é um **pipeline fixo** por século:

1. um classificador escolhe as regras candidatas;
2. um *writer* aplica uma regra de cada vez;
3. `check_v3` verifica o resultado.

O avanço e a parada ficam com o código, e a ordem também é fixa. O modelo, porém, ainda **escreve** as formas (o writer), e é aí que a V3 falha: o modelo de 8B não escreve corretamente a notação de Bourciez, e cada erro se propaga para as etapas seguintes. Resultado: 3–5 % de recall e 0/8 formas finais em 6 corridas.

A V3 mostra que **controlar o fluxo não basta se a escrita continua com o modelo.**

### 3.3 Linhagem Fireworks

As versões Fireworks rodam os modelos Qwen3 em deployments dedicados (`qwen3-8b-h200`, `qwen3-14b`), com thinking ligado (temperatura 0,6) ou desligado (0,7), sem semente fixa.

| Versão | Padrão arquitetural | Mudança em relação à anterior |
|---|---|---|
| **Loop6-FW** (`executar_qwen_fireworks.py`) | O Loop6 da Sara, sem alterações, no Fireworks | Só muda a infraestrutura: o mesmo agente ReAct, agora com Qwen |
| **controlado_v1** | Primeira tentativa de controlador | Implementada, mas nunca executada; fica fora dos resultados |
| **V2** (`V2fireworks/controlado.py`) | Controlador com **12 períodos programáticos** | Usa uma cópia **corrigida** do motor. `advance_period` só é aceito quando o período atual se esgotou. `submit` só é aceito depois do último período |
| **V2.1** | Controlador com **pré-verificação** | Cada regra é testada numa *deepcopy* do estado e só as aplicáveis são oferecidas ao modelo. O avanço de período passa a ser automático |
| **V2.2** (`historical.py`, `HistoricalMixin`) | Controlador com **relógio histórico** | As regras ganham intervalo de datas, e um relógio `earliest_feasible_year` impede retroceder no tempo. Somam-se dependências entre regras, restrições `RELATIVE_BEFORE`, detecção de conflito de origem (ex.: `nasal_oi`), a ferramenta `defer_rule` para adiar uma regra como hipótese, e explicações factuais geradas a partir das transições do motor |

**Leitura arquitetural.** Do Loop6-FW à V2.2, o sistema deixa de ser um **agente ReAct** e passa a ser um **workflow determinístico com um nó de decisão LLM**:

- **Loop6-FW:** o modelo escolhe a próxima ação num espaço aberto (qualquer ferramenta, qualquer regra, em qualquer momento).
- **V2:** o código fecha o tempo (12 períodos, avanço controlado) e a parada, mas o modelo ainda pode propor regras que não se aplicam.
- **V2.1:** o código também fecha a elegibilidade. O modelo só vê regras que o motor já confirmou como aplicáveis no estado atual.
- **V2.2:** o código passa a impor a cronologia relativa entre regras e a gerar a explicação. O modelo fica com a escolha entre regras elegíveis e concorrentes e com a decisão de adiar uma delas.

---

## 4. Resultados

### 4.1 Desempenho por arquitetura

![Gráfico de pontos em dois painéis com 36 linhas, uma por combinação de arquitetura e modelo, agrupadas por família: Sara, Fixo, ReAct no Fireworks e Controlador no Fireworks. O painel A mostra o recall exato (%) e o painel B as formas finais corretas de 0 a 8. Linhas tracejadas marcam o motor determinístico (47 %, 4/8). Os Qwen das famílias Sara, Fixo e ReAct ficam entre 0 e 7 % e 0/8. O GPT-5 fica entre 25 e 44 %. A V2 com Qwen fica entre 11 e 40 %, com 0 a 3 formas finais. As linhas V2.1 e V2.2 com Qwen ficam entre 40 e 58 % e de 4 a 7 formas finais.](figuras/fig2_desempenho_por_arquitetura.png)

**Figura 2. Recall exato e formas finais corretas no conjunto dev (8 palavras).**
- O marcador grande é a média; a linha horizontal, o intervalo mínimo–máximo; os pontos pequenos, corridas individuais, quando existem.
- Marcador vazado = thinking desligado.
- `n` = número de corridas.
- Linhas tracejadas = motor determinístico original da Sara (47 %, 4/8).
- As linhas vindas de `comparison_dev.md` só trazem média e faixa, sem pontos individuais.
- Foi excluída a corrida 20261221_003439 (erro HTTP 404, sem avaliação).

*Como ler:* compare linhas dentro de uma família (mesma arquitetura, modelo diferente) e entre famílias (mesmo modelo, arquitetura diferente). A distância entre famílias é muito maior que a distância entre modelos da mesma família.

**Tabela 1. Lotes de 8 palavras, por versão e configuração.**

| Linhagem | Configuração | Recall exato | Formas finais | Corridas |
|---|---|---|---|---|
| Sara, Loop2 | GPT-5 | 25 % | 2/8 | — |
| Sara, Loop3 | GPT-5 | 35 % | 3/8 | — |
| Sara, Loop1–Loop4 | Qwen 8B/14B | ≤ 2 % | 0/8 | — |
| Sara, Loop5 | Qwen 8B | 1,3–2,6 % (média 1,8) | 0/8 | 3 |
| Sara, Loop5 | GPT-5 | 44,4 % | 5/8 | 1 |
| Sara, Loop6 | Qwen 8B | 2,1–6,9 % (média 4,3) | 0/8 | 3 |
| Sara, Loop6 | GPT-5 | 38,6 % | 2/8 | 1 |
| Motor determinístico | — | 47 % | 4/8 | — |
| V3 local | Qwen 8B | 3,0–5,4 % | 0/8 | 6 |
| Loop6-FW | 8B, thinking on | 4,5 % | 0/8 | 1 |
| Loop6-FW | 14B, thinking on | 1,1 % | 0/8 | 1 |
| Loop6-FW | 8B, thinking off | 1,3 % (7 de 8 avaliadas) | 0/8 | 1 |
| Loop6-FW | 14B, thinking off | 0,0 % (7 de 8 avaliadas) | 0/8 | 1 |
| V2 | 8B, on | 40,3 % | 0/8 | 1 |
| V2 | 8B, off | 10,9 % | 0/8 | 1 |
| V2 | 14B, on | 27,9 % | 3/8 | 1 |
| V2 | 14B, off | 33,6 % | 0/8 | 1 |
| V2.1 | 8B, on | 56,5 % | 7/8 | 1 |
| V2.1 | 8B, off | 40,0–49,1 % (média 43,5) | 4–5/8 | 3 |
| V2.1 | 14B, on | 58,4 % | 6/8 | 1 |
| V2.1 | 14B, off | 51,6 % | 6/8 | 1 |
| V2.2 | 8B, on | 55,4 % | 7/8 | 1 |
| V2.2 | 8B, off | 43,0 % | 5/8 | 2 (idênticas) |
| V2.2 | 14B, on | 51,4 % | 6/8 | 1 |
| V2.2 | 14B, off | 57,6 % | 7/8 | 2 (idênticas) |

**Observações.**

- **Da V2 à V2.1 o salto é grande.** A V2 já tinha recall razoável (11–40 %), mas quase não produzia formas finais, porque a maioria das palavras esgotou o limite de turnos (cerca de 320 chamadas; ver Figura 4). Só o 14B com thinking chegou a 3/8. Quando a V2.1 passou a oferecer só regras aplicáveis e a avançar o período automaticamente, as derivações passaram a terminar.
- **A V2.2 não supera a V2.1 de forma consistente.**
  - Ganha em 14B off (57,6 contra 51,6).
  - Perde em 14B on (51,4 contra 58,4).
  - Empata, dentro da variabilidade, em 8B (55,4 contra 56,5 com thinking; 43,0 contra 43,5 sem).

  Com uma corrida por célula, essas diferenças não se separam do ruído (Seção 6).
- **O efeito do thinking não é consistente.** No 8B, ligar o thinking ajuda (V2: 40 contra 11; V2.1: 56 contra 44; V2.2: 55 contra 43). No 14B o sinal se inverte em duas de três versões.
- **A V2.1 e a V2.2 passam do motor determinístico original** (47 %), mas usam um motor corrigido. A comparação justa seria com o motor corrigido rodando sem LLM, que não foi medido (Seção 8).

### 4.2 Qualidade das etapas segundo o juiz LLM (linhagem Sara)

![Barras horizontais com o percentual de etapas totalmente corretas segundo o juiz, por configuração. GPT-5: de 83 a 92 %. Qwen 14B: de 14 a 32 %. Qwen 8B: de 3 a 15 %, exceto o workflow por século, com 42 %.](figuras/fig6_juiz_llm.png)

**Figura 6. Percentual de etapas que o juiz considerou totalmente corretas** (mudança, condições e aplicação), em relação às etapas em que houve mudança. Os rótulos estão em inglês porque foram copiados de `judge_dev.md`. Entre parênteses: etapas corretas / etapas julgadas. *Como ler:* esta métrica olha a qualidade de cada etapa, não a derivação inteira. Um agente que faz poucas etapas, mas certas, pontua bem aqui e mal no recall.

- O **GPT-5** acerta 83–92 % das etapas que produz, qualquer que seja a ferramenta. O limite dele é a cobertura (quantas etapas produz), não a correção de cada uma.
- Os **Qwen** ficam entre 3 % e 32 %. Acrescentar ferramentas *não* melhora o 8B de forma monotônica: o exemplo resolvido o leva a 3 %.
- O **workflow por século com 8B (42 %)** é a melhor configuração Qwen da linhagem Sara. É também a única dessa linhagem em que o código controla o avanço no tempo e a parada. O padrão é o mesmo que a linhagem Fireworks confirmaria depois.

---

## 5. Mecanismos: por que a V2.1 e a V2.2 funcionam

### 5.1 Quanto o modelo realmente decide

![Barras empilhadas de chamadas ao modelo por palavra. Loop6-FW: 26,6 (8B) e 11,6 (14B), todas tratadas como livres. V2: 40,0 (8B) e 33,2 (14B), todas livres. V2.1 8B: 18,6 no total, das quais 6,4 com escolha real e 10,2 forçadas. V2.2: cerca de 19 no total, das quais cerca de 4 com escolha real e cerca de 13 forçadas.](figuras/fig3_espaco_de_decisao.png)

**Figura 3. Chamadas ao modelo por palavra e quantas oferecem escolha real** (linhagem Fireworks, lotes de 8 palavras). No Loop6-FW e na V2 todas as chamadas contam como decisões livres. Na V2.1 e na V2.2, os turnos de regra se dividem em:

- **forçados:** exatamente uma regra pendente;
- **com escolha:** mais de uma regra pendente.

O restante são turnos sem regra pendente (avanço, adiamento, encerramento). Valores do Loop6-FW e da V2 vêm do total de chamadas HTTP, retries incluídos. *Como ler:* só o segmento "com escolha" (e, no Loop6-FW e na V2, a barra inteira) corresponde a turnos em que a resposta do modelo pode mudar o resultado.

- Na **V2.2**, de cerca de 134 turnos de regra por lote de 8 palavras, **101 são forçados e 33 têm escolha**. Na **V2.1** são 82 forçados e 51 com escolha.
- O controlador da V2.2 **reduz a escolha real a cerca de 4 decisões por palavra**. Nas outras ~13 o modelo só confirma a única opção válida.
- **Consequência para a análise:** grande parte do desempenho da V2.2 é determinada pelo motor e pelas restrições históricas. O modelo pesa num número pequeno de pontos de ramificação. Esses pontos são justamente os mais difíceis, como a ordem entre síncope e sonorização em *bonitate*.

### 5.2 Como cada palavra termina

![Barras horizontais empilhadas com o motivo de término das 8 palavras por configuração. Loop6-FW com thinking: 8 submetidas. Loop6-FW sem thinking: a maioria por limite de turnos (no 14B, 2 submetidas). V2: quase todas por limite de turnos, e o 14B on tem 3 submetidas e 2 inválidas. V2.1 e V2.2: 8 de 8 submetidas.](figuras/fig4_terminacao.png)

**Figura 4. Motivo de término de cada palavra** (última tentativa) nas corridas de 8 palavras. Na V2.1 8B off foi usada a primeira de três corridas; na V2.2 off, a primeira de duas corridas idênticas. Cor e hachura codificam o motivo:

- `submitted`;
- `max_turns` e `max_turns_saved`;
- `partial_max_turns`;
- `invalid`.

*Como ler:* "submitted" não quer dizer "correto". No Loop6-FW com thinking, as 8 palavras foram submetidas e mesmo assim nenhuma forma final ficou correta. Isso acontece porque o `submit` original aceita derivações incompletas.

- **Loop6-FW com thinking:** o modelo submete cedo e com derivação incompleta: 8 submetidas, 0 corretas. **Sem thinking:** ele se perde e esgota os turnos:
  - 8B: 7 por `max_turns_saved` e 1 por `max_turns`;
  - 14B: 2 submetidas, 5 `saved` e 1 `max_turns`.
- **V2:** as falhas trocam de lado. O `submit` passa a ser bloqueado até o último período, e o modelo, que propõe regras não aplicáveis e não avança, esgota os ~320 turnos:
  - 8B: 8 de 8 palavras com `partial_max_turns`, com e sem thinking;
  - 14B on: 3 submetidas, 3 por limite e 2 inválidas;
  - 14B off: 7 por limite e 1 inválida.
- **V2.1 e V2.2:** **todas as palavras são submetidas**, porque a pré-verificação e o avanço automático eliminam os dois modos de falha.

---

## 6. Variabilidade

![Painel A: recall de cada repetição do piloto bonitate + pugnos com thinking ligado, para V2, V2.1 e V2.2 com 8B (círculos azuis) e 14B (quadrados laranja); um traço marca a média. Os pontos do 8B se espalham entre 27 e 70 % em todas as versões. Os do 14B na V2.2 se concentram entre 73 e 79 %. Painel B: recall das corridas repetidas de 8 palavras. Loop5, Loop6 e V3 com 8B ficam entre 1 e 7 %. A V2.1 8B off fica entre 40 e 49 %. A V2.2 8B off está em 43 % (2 corridas) e a V2.2 14B off em 58 % (2 corridas).](figuras/fig5_variabilidade.png)

**Figura 5. Recall de cada repetição com a mesma configuração e as mesmas palavras.** Cada ponto é uma corrida; pontos iguais foram deslocados só para ficarem visíveis.
- Painel A: piloto de 2 palavras, *bonitate* e *pugnos*.
- Painel B: lotes de 8 palavras repetidos.
- Excluída: corrida 20261221_012711 (piloto 14B incompleto).

*Como ler:* a dispersão horizontal dentro de uma linha é o ruído de uma configuração fixa. Ela deve ser comparada com a diferença entre versões antes de se concluir que uma versão é melhor.

**Piloto *bonitate* + *pugnos* (thinking on), recall por corrida:**

| Versão | 8B | 14B |
|---|---|---|
| V2 | 70,2 · 26,9 | — |
| V2.1 | 69,8 · 30,2 · 29,8 | 33,1 · 33,1 · 63,1 · 59,8 |
| V2.2 | 36,1 · 66,1 · 36,1 | 79,4 · 79,4 · 72,7 |

- **No 8B, a mesma configuração vai de ~30 % a ~70 %.** A distribuição é bimodal: ou o modelo acerta a ordem crítica em *bonitate* (síncope pretônica antes ou depois da sonorização) e a derivação inteira segue certa, ou erra e o erro se propaga em cascata. Com poucos pontos de ramificação (Seção 5.1), um único erro decide o resultado.
- **O 14B na V2.2 é a única configuração estável no piloto** (73–79 %). Isso é coerente com o `defer_rule`, que deixa adiar a regra em disputa. São só 3 corridas, porém.
- **Nos lotes de 8 palavras**, a V2.1 8B off varia 9 pontos entre 3 corridas (40,0–49,1). As duas corridas de cada configuração off da V2.2 deram resultados idênticos. Isso não basta para afirmar determinismo com temperatura 0,7: pode ser coincidência num espaço de decisão pequeno.

**Fontes de variação identificadas:**

1. amostragem sem semente (temperatura 0,6 ou 0,7);
2. ordem entre regras sobrepostas (por exemplo, `syncope_pret` contra `sonorisation` em *bonitate*);
3. cascatas: uma escolha errada cedo invalida as etapas seguintes;
4. poucos pontos de ramificação reais, de modo que cada um pesa muito;
5. infraestrutura: *cold starts* com HTTP 503 e **14 pares de corridas V2.2 sobrepostas no mesmo deployment**, o que torna os tempos de execução não comparáveis.

---

## 7. Loop6 e V2.2: a diferença arquitetural

| Dimensão | Loop6 (Sara / Fireworks) | V2.2 Fireworks |
|---|---|---|
| Padrão | **Agente ReAct**: o modelo escolhe a próxima ferramenta e os argumentos em cada turno | **Workflow determinístico com nó de decisão LLM**: o código percorre os estados; o modelo só é chamado num ponto de escolha |
| Avanço no tempo | Modelo | Código (relógio `earliest_feasible_year`, períodos automáticos) |
| Regras oferecidas | Todas as do período; o modelo pode pedir regras inaplicáveis | Só as aplicáveis, pré-verificadas numa *deepcopy* e filtradas por datas e dependências |
| Ordem entre regras | Modelo, sem restrições | Modelo, mas restrito por `RELATIVE_BEFORE` e conflitos de origem; pode adiar com `defer_rule` |
| Escrita das formas | Motor original | Motor corrigido |
| Parada | Modelo (`submit` aceita derivação incompleta) | Código (`submit` só depois do último período) |
| Explicação | Modelo | Gerada a partir das transições do motor |
| Contexto | Reconstruído a cada turno a partir da tabela | Estado mínimo com as regras elegíveis |
| Modos de falha típicos | Submeter cedo; perder-se e esgotar turnos | Erro de ordem num ponto de ramificação, que se propaga |
| Resultado com Qwen 8B | 2–7 % de recall, 0/8 | 43–55 % de recall, 5–7/8 |

**Em resumo:** a V2.2 não é um agente melhor; ela tira do modelo quase todas as decisões em que ele errava. O Loop6 pede ao modelo que planeje, execute e verifique uma derivação longa. A V2.2 pede que escolha, poucas vezes por palavra, entre alternativas já válidas. Isso funciona para o objetivo prático, uma derivação correta, mas limita o que se pode concluir sobre a capacidade do modelo. Para isolar a contribuição do LLM, é preciso comparar a V2.2 com uma política trivial (sempre a primeira regra elegível) no mesmo motor corrigido.

---

## 8. Limitações e ameaças à validade

1. **Ajuste e avaliação no mesmo conjunto.** As 8 palavras do dev orientaram as correções do motor, as restrições históricas e as regras de conflito (ex.: `nasal_oi`). Os resultados da V2.x são, por construção, otimistas, e o risco de sobreajuste é alto.
2. **O motor corrigido nunca foi medido sozinho.** A referência de 47 %/4/8 é o motor original. Parte do ganho da V2 em diante pode vir só das correções do motor.
3. **n = 1 na maioria das células.** Das configurações de 8 palavras da linhagem Fireworks, só V2.1 8B off (3 corridas) e V2.2 off (2 corridas cada) foram repetidas. A variabilidade observada (Seção 6) é maior que várias das diferenças entre versões.
4. **Thinking confundido com temperatura.** Ligar o thinking também muda a temperatura (0,6 com, 0,7 sem), então os efeitos não se separam.
5. **Infraestrutura.** As corridas sobrepostas no mesmo deployment e os *cold starts* (HTTP 503) invalidam a comparação de tempos. Os tempos do Loop6-FW (~31 min no 8B, ~15 min no 14B) são aproximados.
6. **Dados faltantes.** No Loop6-FW off, uma das 8 palavras não foi avaliada (7/8). O motivo de término do Loop6-FW teve de ser recuperado por busca textual, porque `dev_predictions.json` não tem o campo `finish`.
7. **A métrica exata é rígida.** Etapas corretas com grafia diferente contam como erro. O juiz LLM só existe para a linhagem Sara.
8. **A Figura 1 é uma classificação manual** feita a partir da leitura do código, não uma medição.

## 9. Recomendações

1. **Separar um conjunto de teste** de palavras nunca usadas no desenvolvimento, de preferência com mais de 30 palavras e cobrindo os fenômenos difíceis (síncope, palatalização, nasalização), e congelá-lo.
2. **Medir as ablações que faltam**, no mesmo motor corrigido:
   - motor sem LLM;
   - política trivial (sempre a primeira regra elegível);
   - política aleatória entre as regras elegíveis;
   - V2.2 com Qwen 8B e 14B.

   Só a diferença entre a V2.2 e essas referências mede a contribuição do modelo.
3. **Repetir cada configuração pelo menos 3 vezes**, com semente fixa quando o provedor permitir, e reportar média e intervalo.
4. **Separar thinking de temperatura:** testar on e off com a mesma temperatura.
5. **Isolar a infraestrutura:** nunca rodar duas corridas ao mesmo tempo no mesmo deployment e registrar *cold starts* separadamente.
6. **Tornar o `defer_rule` mais criterioso:** hoje ele é usado cerca de uma vez por corrida. Registrar quando o adiamento muda o resultado e testar uma regra explícita de desempate para pares conhecidos (síncope contra sonorização).
7. **Investigar *peccatos*** e as outras palavras que falham com frequência, uma a uma, para separar o que é erro do motor do que é erro de decisão.
8. **Estender o juiz LLM à linhagem Fireworks**, para medir a qualidade das etapas e não só a coincidência exata.

---

## 10. Proveniência e reprodutibilidade

Todos os números deste relatório foram recalculados a partir dos arquivos de avaliação existentes. Nenhum valor foi copiado de relatórios intermediários sem conferência.

| Artefato | Função |
|---|---|
| `consolidar_dados.py` | Lê `comparison_dev.md`, `judge_dev.md`, `remote-summaries.json`, as avaliações da V3 e as execuções Fireworks, e gera `dados_relatorio.json` |
| `dados_relatorio.json` | Dados consolidados: 18 linhas Sara, 13 do juiz, 8 de Loop5/Loop6, 6 da V3 e 46 corridas Fireworks |
| `runs_fireworks.json` | Uma entrada por corrida Fireworks (46) |
| `figuras.py` | Gera as 6 figuras (PNG a 200 dpi e SVG) e o manifesto |
| `figuras/figuras_manifesto.json` | Fontes e transformações de cada figura |

**Regenerar** (a partir de `work/relatorio-tecnico/`):

```powershell
python consolidar_dados.py <raiz-do-repositorio> dados_relatorio.json runs_fireworks.json
python -I figuras.py dados_relatorio.json figuras
```

**Corridas excluídas:**
- 20261221_003439 (HTTP 404, sem avaliação);
- 20261221_012711 (piloto 14B incompleto).

**Escolhas de visualização:**
- paleta Okabe-Ito, com a cor sempre reforçada por marcador, preenchimento ou hachura;
- eixos de barras começando em zero;
- corridas individuais mostradas sempre que disponíveis;
- texto alternativo e legenda explicativa para cada figura.

---

## Referências

- Bourciez, E.; Bourciez, J. *Phonétique française: étude historique.* Paris: Klincksieck. (Notação e regras de referência.)
- Repositório `sara-graca/agregation-agent`, commit 093a6d8 (código) e d283c75 (resultados: `runs/comparison_dev.md`, `runs/judge_dev.md`).
- Kassis, T., Agarwal, V., He, Y., Patel, D., & Brueckner, A. M. (2026). *Scientific Agent Skills: A Library of Procedural Knowledge for Research Agents.* arXiv:2609.00065. https://doi.org/10.48550/arXiv.2609.00065. (Biblioteca de habilidades usada para orientar a construção das figuras.)
- Okabe, M.; Ito, K. (2008). *Color Universal Design (CUD): How to make figures and presentations that are friendly to colorblind people.*

## Apêndice A: glossário

- **ReAct:** padrão em que o modelo alterna raciocínio e chamadas de ferramenta, escolhendo a próxima ação em cada turno.
- **Workflow com nó LLM:** fluxo de controle fixo, definido em código, em que o modelo só é consultado em pontos específicos de decisão.
- **Turno forçado:** turno em que só uma regra está pendente; a resposta do modelo não altera o resultado.
- **Pré-verificação:** teste de aplicabilidade de uma regra numa cópia do estado, feito antes de oferecê-la ao modelo.
- **`defer_rule`:** ferramenta da V2.2 que adia uma regra elegível, tratando a ordem como hipótese.
