# Agentes de modelos de linguagem de pequeno porte na derivação fonética histórica do latim ao francês: uma análise comparativa de arquiteturas de controle

**Tipo de documento:** relatório técnico-científico (estudo exploratório)\
**Programa:** Mestrado em Linguística Computacional [instituição, programa e orientador: preencher]\
**Autor:** [nome do mestrando: preencher]\
**Data:** 21 de dezembro de 2026

---

## Resumo

Este trabalho investiga se modelos de linguagem abertos e de pequeno porte (Qwen3 8B e 14B) conseguem derivar, de forma auditável, a evolução fonética do latim ao francês moderno, e como a divisão de responsabilidades entre o modelo e o código determina o resultado. A derivação auditável é uma sequência de regras de mudança sonora datadas, cada uma com a forma resultante, escrita na notação de Bourciez e organizada segundo a tradição didática de Léonard (2019). Foram comparados 11 agentes de três linhagens: agentes ReAct (Loop1 a Loop6 e um workflow por século), um pipeline fixo local (V3) e controladores sobre um motor de regras (V2, V2.1 e V2.2). A avaliação usou um conjunto de desenvolvimento de 8 palavras, o recall exato de etapas, o número de formas finais corretas e um juiz baseado em modelo de linguagem. Quando o modelo decide quase tudo, os Qwen alcançaram de 0 % a 7 % de recall e 0 de 8 formas finais, enquanto o GPT-5, usado como referência, alcançou de 25 % a 44 %. Nos controladores V2.1 e V2.2, em que o código controla o avanço no tempo, a elegibilidade das regras, a escrita das formas e a parada, o recall subiu para 40 % a 58 %, com 4 a 7 formas finais corretas de 8. Contudo, cerca de 75 % dos turnos de regra da V2.2 são forçados, o motor corrigido que sustenta essas versões não foi medido isoladamente e a variabilidade entre repetições é alta. Conclui-se que o ganho se explica sobretudo pelo controle externo, e não por maior capacidade de planejamento do modelo. O estudo é exploratório, e o conjunto de 8 palavras serviu tanto para ajustar quanto para avaliar. O relatório propõe as ablações e o conjunto de teste necessários para isolar a contribuição do modelo.

**Palavras-chave:** fonética histórica; linguística computacional; agentes baseados em modelos de linguagem; Qwen3; derivação fonética; abordagens neurossimbólicas.

## Abstract

This report investigates whether small open language models (Qwen3 8B and 14B) can produce auditable derivations of the phonetic evolution from Latin to Modern French, and how the division of responsibilities between model and code shapes the outcome. An auditable derivation is a sequence of dated sound-change rules, each with its resulting form, written in Bourciez's notation and organised after the teaching tradition of Léonard (2019). We compared 11 agents from three lineages: ReAct agents (Loop1 to Loop6 and a per-century workflow), a local fixed pipeline (V3), and controllers built on a rule engine (V2, V2.1, V2.2). Evaluation used an 8-word development set, exact step recall, the number of correct final forms, and an LLM judge. When the model decides almost everything, the Qwen models reached 0% to 7% recall and 0 of 8 final forms, while GPT-5, used as a reference, reached 25% to 44%. In the V2.1 and V2.2 controllers, where code controls time advancement, rule eligibility, form writing and stopping, recall rose to 40%–58%, with 4 to 7 of 8 final forms correct. However, about 75% of the V2.2 rule turns are forced, the corrected engine behind these versions was never measured alone, and variability across repetitions is high. We conclude that the gain is explained mainly by external control rather than by better planning ability of the model. The study is exploratory, and the same 8 words were used for tuning and evaluation. We propose the ablations and the held-out test set needed to isolate the contribution of the model.

**Keywords:** historical phonetics; computational linguistics; LLM-based agents; Qwen3; phonetic derivation; neurosymbolic approaches.

## 1 Introdução

### 1.1 Contexto e motivação

A fonética histórica do francês descreve a passagem do latim ao francês moderno como uma cadeia de mudanças sonoras regulares, ordenadas e datadas. A tradição de referência reúne os manuais de Bourciez e Bourciez (1967), Pope (1952) e Zink (1986). No ensino e na preparação para concursos como o Capes e a Agrégation, essa matéria é treinada por meio de exercícios de derivação, nos quais o estudante parte de um étimo latino e justifica cada etapa até a forma moderna. Léonard (2019) é um exemplar dessa prática. A obra tem 13 capítulos e 90 fichas de derivação, muitas acompanhadas de atestações em textos medievais, e adota a notação fonética de Bourciez com equivalências no Alfabeto Fonético Internacional. A matéria depende de uma cronologia relativa: a ordem entre duas mudanças é, em geral, deduzida do resultado observado em francês, como na síncope pretônica e na sonorização das consoantes intervocálicas (LÉONARD, 2019, caps. 2, 8 e 10).

Esse tipo de tarefa é um bom teste para agentes baseados em modelos de linguagem de grande porte (LLMs), por quatro razões. Exige conhecimento especializado e uma notação precisa. Exige ordenação, porque uma regra só se aplica se outra já tiver se aplicado. Exige parada, porque o agente precisa saber quando a forma moderna foi atingida. E produz um resultado auditável etapa a etapa, o que permite avaliar o processo e não apenas a resposta final.

Modelos abertos e pequenos, como o Qwen3 8B e o 14B (YANG et al., 2025), são atraentes para esse uso. Podem ser executados localmente ou em implantações dedicadas, e têm custo baixo por chamada. Há inclusive o argumento de que modelos pequenos são suficientes e mais econômicos para muitas chamadas de um sistema agêntico (BELCAK et al., 2025).

### 1.2 Problema e lacuna

A linguística histórica computacional produziu métodos para reconstruir formas ancestrais a partir de cognatos e para modelar a mudança sonora, em abordagens probabilísticas (BOUCHARD-CÔTÉ et al., 2013) e neurais (MELONI; RAVFOGEL; GOLDBERG, 2021; HE; TOMLIN; KLEIN, 2023). Trabalhos recentes aplicam LLMs à indução de leis sonoras a partir de exemplos (NAIK et al., 2025). Esses estudos aprendem as regularidades a partir de dados de cognatos. O problema tratado aqui é diferente: dado um catálogo de regras curado por especialistas e datado, um agente deve derivar a forma francesa passo a passo, escolhendo regras, ordenando-as e escrevendo as formas. Nas buscas que realizamos (Consensus, Crossref e arXiv, em dezembro de 2026), não localizamos um estudo que comparasse, sob métricas comuns, arquiteturas de agentes de LLM para essa derivação direta e auditável. Reconhecemos que essas buscas foram limitadas.

### 1.3 Objetivos e questões de pesquisa

O objetivo geral é caracterizar como a distribuição de responsabilidades entre modelo e código afeta a capacidade de agentes baseados em Qwen3 de produzir derivações fonéticas históricas auditáveis. Os objetivos específicos são:

1. comparar o desempenho de 11 agentes sob métricas comuns;
2. medir quanto do espaço de decisão fica, de fato, com o modelo em cada arquitetura;
3. descrever como as derivações terminam e quão variável é o resultado;
4. identificar as ameaças à validade e as medidas necessárias para atribuir o desempenho ao modelo.

As questões de pesquisa são:

- **QP1.** Os modelos Qwen3 de 8B e 14B conseguem conduzir a derivação como agentes ReAct com ferramentas?
- **QP2.** Como a transferência de decisões do modelo para o código afeta o recall e as formas finais?
- **QP3.** Que parcela do desempenho dos controladores mais recentes pode ser atribuída ao modelo, e que parcela ao motor de regras e ao controle?
- **QP4.** Quão variável é o resultado e o que limita a inferência?

O estudo é exploratório. As expectativas sobre o efeito do controle externo foram formuladas depois de observadas as primeiras corridas, e portanto não constituem hipóteses confirmatórias. Os resultados devem ser lidos como evidência preliminar.

### 1.4 Contribuições

As contribuições são cinco: (i) uma taxonomia de responsabilidade em três categorias (modelo, restrito e código) aplicada a sete decisões da derivação; (ii) uma comparação de 11 agentes sob as mesmas métricas; (iii) uma medida do espaço de decisão que separa turnos forçados de turnos com escolha real; (iv) uma caracterização da variabilidade e das ameaças à validade; e (v) uma agenda de ablações e de avaliação com conjunto de teste separado.

### 1.5 Organização

A Seção 2 apresenta a fundamentação e os trabalhos relacionados. A Seção 3 descreve a tarefa, os modelos, as arquiteturas e as métricas. A Seção 4 traz os resultados, discutidos na Seção 5. A Seção 6 trata das ameaças à validade e das limitações. A Seção 7 conclui. A matriz de comparação das fases de desenvolvimento está no Apêndice D.

## 2 Fundamentação teórica e trabalhos relacionados

### 2.1 Fonética histórica do francês e a obra de Léonard

A derivação do latim ao francês é descrita como uma sucessão de mudanças regulares. Cada mudança tem uma data aproximada, um contexto de aplicação e um resultado. Os manuais clássicos apresentam o quadro geral (BOURCIEZ; BOURCIEZ, 1967; POPE, 1952; ZINK, 1986). Léonard (2019) o organiza como um caderno de exercícios, com capítulos sobre as noções de base, as vogais átonas e tônicas, as evoluções condicionadas por yod e por consoantes palatais, as ditongações e a coalescência, a nasalização, a vocalização de *l*, as consoantes intervocálicas e finais, as palatalizações verdadeiras e falsas e os fenômenos consonantânticos diversos, além de exercícios de síntese. O espectro temporal vai do século I a.C. ao século XVIII.

Três características da obra importam para este estudo. Primeiro, a cronologia é escalonada: uma mesma família de mudanças ocorre em datas diferentes e não pode ser aplicada toda de uma vez. Segundo, a cronologia relativa é deduzida de testes diagnósticos. Por exemplo, a presença de consoante surda em *bonté* (de *bonitate*) indica que a síncope da vogal pretônica ocorreu antes da sonorização das consoantes intervocálicas, no fim do século IV (LÉONARD, 2019, caps. 2, 8 e 10). Terceiro, a notação de Bourciez usa diacríticos que distinguem, por exemplo, vogais fechadas e abertas, glides átonos e consoantes palatalizadas. Essa notação é exigente para um modelo de linguagem, porque o erro de um símbolo muda a identidade da forma.

### 2.2 Linguística histórica computacional

Kaplan e Kay (1994) mostraram que sistemas de regras de reescrita fonológica, sob a restrição de que uma regra não reaplica sobre o próprio resultado, definem relações regulares e podem ser implementados como transdutores de estados finitos. Esse resultado sustenta a ideia de que uma cadeia de mudanças sonoras ordenadas é computável de modo determinístico, que é a base do motor de regras usado nas versões mais recentes deste estudo.

A reconstrução automática de formas ancestrais combina modelos probabilísticos de mudança sonora (BOUCHARD-CÔTÉ et al., 2013) e métodos de comparação automática de palavras (LIST; GREENHILL; GRAY, 2017). Jäger (2019) apresenta uma visão geral da área. Para o par latim e línguas românicas, há modelos neurais de reconstrução de protoformas (MELONI; RAVFOGEL; GOLDBERG, 2021; HE; TOMLIN; KLEIN, 2023; KIM et al., 2023; AKAVARAPU; BHATTACHARYA, 2023; LU; XIE; MORTENSEN, 2024) e a predição de cognatos tratada como tradução automática de poucos recursos (FOURRIER; BAWDEN; SAGOT, 2021). Lu, Xie e Mortensen (2024) incorporam um princípio do método comparativo: as protoformas devem poder ser transformadas de modo determinístico nas formas descendentes. Esse princípio aponta para a direção que investigamos, a derivação direta e determinística.

Na interseção com os LLMs, Naik et al. (2025) formulam a indução de leis sonoras como programação por exemplos e usam LLMs para gerar programas em Python que convertem protoformas em reflexos. Nosso problema inverte a relação: as leis, datadas e curadas, são dadas, e o agente deve aplicá-las na ordem correta.

### 2.3 Agentes baseados em modelos de linguagem

O padrão ReAct intercala raciocínio e ações com ferramentas externas (YAO et al., 2023). O Toolformer mostra que modelos podem aprender a usar ferramentas (SCHICK et al., 2023), e Sumers et al. (2024) propõem uma arquitetura cognitiva para descrever esses agentes. O raciocínio explícito em cadeia melhora tarefas de raciocínio (WEI et al., 2022), e a amostragem de vários caminhos com seleção da resposta mais consistente é uma técnica relacionada ao *best-of-N* (WANG et al., 2023). O refinamento iterativo com retorno do próprio modelo (MADAAN et al., 2023) é análogo ao laço de reparo usado em algumas versões deste estudo.

A Anthropic (2024) distingue **workflows**, em que modelos e ferramentas são orquestrados por caminhos de código predefinidos, de **agentes**, em que o modelo dirige dinamicamente o próprio processo e o uso de ferramentas. Essa distinção organiza a análise das arquiteturas deste trabalho.

Há evidências de que modelos de linguagem têm dificuldade em planejar sequências longas sem apoio externo (VALMEEKAM et al., 2023). Kambhampati et al. (2024) sustentam que LLMs não planejam nem se autoverificam de modo confiável, mas podem gerar candidatos úteis em arranjos "LLM-Modulo", nos quais verificadores externos checam as propostas. Esse arranjo é o que as versões V2.1 e V2.2 implementam na prática. Duas restrições técnicas também importam: o desempenho dos modelos cai quando a informação relevante está no meio de contextos longos (LIU et al., 2024), o que motiva a reconstrução do contexto a cada turno no Loop6, e a geração guiada por esquemas permite impor saídas estruturadas (WILLARD; LOUF, 2023), o que se relaciona à saída em JSON com esquema usada nas versões locais.

### 2.4 Avaliação e reprodutibilidade

O uso de um LLM como juiz é prática comum e tem boa concordância com avaliadores humanos, mas apresenta vieses, como os de posição, de verbosidade e de autopreferência (ZHENG et al., 2023). Gu et al. (2024) apresentam um levantamento da área. Sobre a avaliação em PLN, Dror et al. (2018) discutem testes de significância estatística, Dodge et al. (2019) propõem relatar o orçamento computacional e a variabilidade, Bouthillier et al. (2021) analisam as fontes de variância em comparações de modelos e Gorman e Bedrick (2019) questionam o uso de uma única partição padrão. Essas referências orientam a seção de ameaças à validade e as recomendações finais.

### 2.5 Síntese

A literatura mostra que a derivação fonética pode ser formalizada de modo determinístico (KAPLAN; KAY, 1994), que LLMs sozinhos têm limitações de planejamento e de verificação (VALMEEKAM et al., 2023; KAMBHAMPATI et al., 2024) e que arranjos com verificação externa são promissores. Falta, até onde pudemos verificar, uma comparação sistemática de arquiteturas de controle para a derivação latim–francês com modelos pequenos. É essa a lacuna que este trabalho aborda.

## 3 Materiais e métodos

### 3.1 Delineamento

Trata-se de uma análise secundária, quantitativa e descritiva, de corridas já realizadas. Nenhuma corrida nova foi feita para este relatório. Os dados foram consolidados a partir dos arquivos de avaliação existentes (Apêndice B). A evolução do projeto em cinco fases, de F0 a F4, é resumida na matriz do Apêndice D.

### 3.2 Tarefa e dados

Para cada palavra, o agente deve realizar sete decisões: (1) fixar a forma latina de partida, com quantidade vocálica e acento; (2) avançar no tempo, período a período ou século a século; (3) selecionar as regras aplicáveis em cada período; (4) ordenar as regras quando duas competem pelo mesmo segmento; (5) escrever a forma depois de cada regra; (6) parar na forma do francês moderno; e (7) explicar cada passo.

O conjunto de desenvolvimento (dev) tem 8 palavras: *cantare, bonitate, pugnos, regem, peccatos, cinerem, meliorem* e *calidum*. A referência de cada palavra é uma derivação completa, etapa a etapa, proveniente do repositório-base (SARA-GRACA, 2026). A procedência editorial dessas derivações não foi auditada neste trabalho, o que é uma limitação (Seção 6). Não há conjunto de teste separado, e as mesmas palavras orientaram o desenvolvimento de todas as versões.

Os catálogos de regras são arquivos CSV com datas. O catálogo da V3 (`rules_v3.csv`) foi auditado, e as regras acrescentadas a ele remetem a páginas de Léonard (2019), segundo o histórico do repositório. A origem das regras da linhagem Fireworks, que parte do catálogo original e acrescenta ajustes no motor, não foi auditada aqui.

### 3.3 Modelos e infraestrutura

A Tabela 1 resume os modelos. As versões dos modelos seguem as configurações do repositório. A identificação exata da versão do modelo de 27B não foi verificada.

**Tabela 1 – Modelos, provedores e parâmetros de geração**

| Modelo | Uso | Provedor ou infraestrutura | Parâmetros |
|---|---|---|---|
| Qwen3 8B | Agentes de todas as linhagens | Kaggle (Sara), Ollama local (V3), Fireworks em implantação dedicada | Thinking ligado (T = 0,6) ou desligado (T = 0,7) no Fireworks; T = 0,3 e `num_predict` 512 na V3 |
| Qwen3 14B | Agentes das linhagens Sara e Fireworks | Kaggle, Fireworks em implantação dedicada | Idem |
| Qwen 27B | Linhas de base de prompt único | Groq | Conforme a configuração do repositório |
| GPT-5 | Referência | Azure | Conforme a configuração do repositório |
| Claude Opus 5.5 | Juiz de etapas (linhagem Sara) | – | – |

**Fonte:** elaborado pelo autor, a partir dos arquivos de configuração. Qwen3 é descrito por Yang et al. (2025), com modos de raciocínio e de resposta direta.

Nas corridas do Fireworks não foi fixada semente. O juiz é um modelo da família Claude e avaliou apenas as saídas da linhagem Sara.

### 3.4 Arquiteturas avaliadas

As arquiteturas diferem sobretudo em **quem toma cada decisão**. Para descrevê-las, usamos três categorias: **M** (o modelo decide livremente), **R** (o modelo escolhe entre opções restritas ou verificadas pelo código) e **C** (o código decide). A classificação, feita manualmente a partir do código-fonte, está na Figura 1. Ela não é uma métrica.

**Figura 1 – Quem toma cada decisão em cada arquitetura**

![ALT:figuras/fig1_matriz_responsabilidade.png](figuras/fig1_matriz_responsabilidade.png)

**Fonte:** elaborado pelo autor, por classificação manual a partir do código-fonte. As colunas são as sete decisões da Seção 3.2. M: o modelo decide sem restrição. R: o modelo escolhe, mas só entre opções que o código ofereceu ou verificou. C: o código decide.

Descrevemos a seguir as três linhagens.

**Linhagem Sara** (repositório `agregation-agent`, commit 093a6d8 para o código e d283c75 para os resultados; SARA-GRACA, 2026). A Tabela 2 resume os agentes.

**Tabela 2 – Agentes da linhagem Sara**

| Agente | Padrão arquitetural | O que o modelo faz | O que as ferramentas e o código fazem |
|---|---|---|---|
| Baseline | Prompt único, sem ferramentas | Tudo: forma latina, regras, ordem, formas e explicação | Nada. A variante `ipa-conversion` só converte a notação depois |
| Loop1 | ReAct com uma ferramenta | Tudo, exceto a forma latina | `latin_form` devolve a forma latina canônica |
| Loop2 | ReAct com consulta de regras | Escolhe as regras de uma lista por período e escreve as formas | `rules_in_period(periodo)` lista as regras candidatas |
| Loop3 | Loop2 mais exemplo resolvido; no 14B, também `search_rules` e `get_rule` | Igual ao Loop2, guiado pelo exemplo *sancta > sainte* | Devolve as regras e o exemplo |
| Loop4 | Loop3 mais ferramenta de escrita | Decide a regra | `write_form` sugere como a forma fica |
| Workflow por século | Grafo LangGraph (`agent_steps.py`) | Em cada século, escolhe as regras e escreve a forma inteira | O código percorre os séculos e decide a parada |
| Loop5 | ReAct com motor de derivação | Chama `start_derivation`, `apply_rule` e `submit`; escolhe a regra e a ordem | O motor aplica a regra e escreve a forma. O contexto cresce a cada turno (máximo de 40) |
| Loop6 | Loop5 com contexto reconstruído | Igual ao Loop5 | O prompt de cada turno é refeito a partir da tabela de derivação |

**Fonte:** elaborado pelo autor, a partir do código-fonte.

Do Loop1 ao Loop4, o modelo ganha informação (forma latina, catálogo de regras, exemplo), mas conserva o controle: decide quando avançar, quando parar e o que escrever. O Loop5 é o primeiro a retirar do modelo uma decisão inteira, a escrita da forma, que passa ao motor. Ele ainda deixa ao modelo duas decisões críticas, o avanço no tempo e a parada, pois o `submit` só verifica se a palavra existe e aceita derivações incompletas. O Loop6 ataca outro problema, a degradação por contexto longo (LIU et al., 2024), mas não muda quem decide. Por isso Loop5 e Loop6 aparecem iguais na Figura 1.

**V3 local** (`src/agent_boost_v3_writer.py`, registro de decisão arquitetural 0001). É um pipeline fixo por século: um classificador escolhe as regras candidatas, um *writer* aplica uma regra de cada vez e o verificador `check_v3` confere o resultado. O avanço e a parada ficam com o código, e a ordem também é fixa. O modelo ainda escreve as formas.

**Linhagem Fireworks.** Roda os modelos Qwen3 em implantações dedicadas. A Tabela 3 resume as versões.

**Tabela 3 – Versões da linhagem Fireworks**

| Versão | Padrão arquitetural | Mudança em relação à anterior |
|---|---|---|
| Loop6-FW (`executar_qwen_fireworks.py`) | O Loop6 da linhagem Sara, sem alterações, no Fireworks | Só muda a infraestrutura: o mesmo agente ReAct, agora com Qwen |
| controlado_v1 | Primeira tentativa de controlador | Implementada, mas nunca executada; fica fora dos resultados |
| V2 (`V2fireworks/controlado.py`) | Controlador com 12 períodos programáticos | Usa uma cópia corrigida do motor. `advance_period` só é aceito quando o período atual se esgotou, e `submit` só depois do último período |
| V2.1 | Controlador com pré-verificação | Cada regra é testada numa cópia do estado, e só as aplicáveis são oferecidas ao modelo. O avanço de período passa a ser automático |
| V2.2 (`historical.py`) | Controlador com relógio histórico | As regras ganham intervalo de datas, e um relógio impede retroceder no tempo. Somam-se dependências entre regras, detecção de conflito de origem, a ferramenta `defer_rule` para adiar uma regra como hipótese e explicações factuais geradas pelo motor |

**Fonte:** elaborado pelo autor, a partir do código-fonte.

Do Loop6-FW à V2.2, o sistema deixa de ser um agente ReAct e passa a ser um **workflow determinístico com um nó de decisão LLM**, no sentido de Anthropic (2024), e a se aproximar do arranjo LLM-Modulo de Kambhampati et al. (2024). Na V2.1, o código fecha a elegibilidade, e o modelo só vê as regras que o motor já confirmou como aplicáveis. Na V2.2, o código também impõe a cronologia relativa entre regras e gera a explicação. O modelo fica com a escolha entre regras elegíveis e concorrentes e com a decisão de adiar uma delas.

### 3.5 Métricas

**Tabela 4 – Métricas de avaliação**

| Métrica | Definição | Origem |
|---|---|---|
| Recall exato de etapas | Fração das etapas da referência que o agente reproduziu exatamente: mesma regra e mesma forma resultante | `dev_evaluation*.json` e `comparison_dev.md` |
| Precisão exata | Fração das etapas produzidas que coincidem com a referência | Idem |
| Formas finais corretas | Quantas das 8 palavras terminam na forma moderna correta | Idem |
| Forma latina correta | Quantas formas de partida coincidem com a referência | Idem |
| Juiz LLM | Percentual de etapas que um juiz (Claude Opus 5.5) considerou totalmente corretas: mudança, condições e aplicação | `runs/judge_dev.md` (só linhagem Sara) |

**Fonte:** elaborado pelo autor.

O recall exato é rígido: uma etapa certa escrita com notação levemente diferente conta como erro. Por isso o juiz LLM complementa a análise, com as ressalvas de Zheng et al. (2023) sobre vieses. Em compensação, o recall exato é determinístico e permite comparar todas as linhagens.

### 3.6 Procedimento de análise

Os números foram recalculados a partir dos arquivos de avaliação, por um script de consolidação (Apêndice B). Foram excluídas duas corridas: 20261221_003439, por erro HTTP 404 e ausência de avaliação, e 20261221_012711, um piloto incompleto com o 14B. Apresentamos médias, faixas e corridas individuais. Não foram feitos testes de significância, pois a maioria das configurações de 8 palavras tem uma única corrida, e a variabilidade observada é maior que várias das diferenças entre versões (Seção 4.5). Seguimos as recomendações de relato de Dodge et al. (2019) e de Bouthillier et al. (2021) ao mostrar as corridas individuais sempre que existem.

As figuras usam a paleta de Okabe e Ito, adequada a daltônicos, com a cor reforçada por marcador, preenchimento ou hachura (WONG, 2011). Os eixos de barras começam em zero.

## 4 Resultados

### 4.1 Desempenho por arquitetura

A Figura 2 mostra o recall exato e as formas finais corretas para cada combinação de arquitetura e modelo.

**Figura 2 – Recall exato e formas finais corretas no conjunto dev (8 palavras)**

![ALT:figuras/fig2_desempenho_por_arquitetura.png](figuras/fig2_desempenho_por_arquitetura.png)

**Fonte:** elaborado pelo autor, a partir de `dados_relatorio.json`. O marcador grande é a média, a linha horizontal é o intervalo mínimo–máximo e os pontos pequenos são corridas individuais, quando existem. Marcador vazado indica thinking desligado, e *n* é o número de corridas. As linhas tracejadas marcam o motor determinístico original (47 %, 4/8). As linhas vindas de `comparison_dev.md` só trazem média e faixa. Foi excluída a corrida 20261221_003439.

A distância entre famílias de arquitetura é muito maior que a distância entre modelos dentro da mesma família. A Tabela 5 apresenta os valores.

**Tabela 5 – Lotes de 8 palavras, por versão e configuração**

| Linhagem | Configuração | Recall exato | Formas finais | Corridas |
|---|---|---|---|---|
| Sara, Loop2 | GPT-5 | 25 % | 2/8 | – |
| Sara, Loop3 | GPT-5 | 35 % | 3/8 | – |
| Sara, Loop1 a Loop4 | Qwen 8B/14B | ≤ 2 % | 0/8 | – |
| Sara, Loop5 | Qwen 8B | 1,3–2,6 % (média 1,8) | 0/8 | 3 |
| Sara, Loop5 | GPT-5 | 44,4 % | 5/8 | 1 |
| Sara, Loop6 | Qwen 8B | 2,1–6,9 % (média 4,3) | 0/8 | 3 |
| Sara, Loop6 | GPT-5 | 38,6 % | 2/8 | 1 |
| Motor determinístico | – | 47 % | 4/8 | – |
| V3 local | Qwen 8B | 3,0–5,4 % | 0/8 | 6 |
| Loop6-FW | 8B, thinking ligado | 4,5 % | 0/8 | 1 |
| Loop6-FW | 14B, thinking ligado | 1,1 % | 0/8 | 1 |
| Loop6-FW | 8B, thinking desligado | 1,3 % (7 de 8 avaliadas) | 0/8 | 1 |
| Loop6-FW | 14B, thinking desligado | 0,0 % (7 de 8 avaliadas) | 0/8 | 1 |
| V2 | 8B, ligado | 40,3 % | 0/8 | 1 |
| V2 | 8B, desligado | 10,9 % | 0/8 | 1 |
| V2 | 14B, ligado | 27,9 % | 3/8 | 1 |
| V2 | 14B, desligado | 33,6 % | 0/8 | 1 |
| V2.1 | 8B, ligado | 56,5 % | 7/8 | 1 |
| V2.1 | 8B, desligado | 40,0–49,1 % (média 43,5) | 4–5/8 | 3 |
| V2.1 | 14B, ligado | 58,4 % | 6/8 | 1 |
| V2.1 | 14B, desligado | 51,6 % | 6/8 | 1 |
| V2.2 | 8B, ligado | 55,4 % | 7/8 | 1 |
| V2.2 | 8B, desligado | 43,0 % | 5/8 | 2 (idênticas) |
| V2.2 | 14B, ligado | 51,4 % | 6/8 | 1 |
| V2.2 | 14B, desligado | 57,6 % | 7/8 | 2 (idênticas) |

**Fonte:** elaborado pelo autor, a partir de `dados_relatorio.json`. Os valores do GPT-5 e das linhas Sara vêm de `comparison_dev.md`.

Quatro observações decorrem da Tabela 5:

- **Da V2 à V2.1 o salto é grande.** A V2 já tinha recall razoável (de 11 % a 40 %), mas quase não produzia formas finais, porque a maioria das palavras esgotou o limite de turnos (cerca de 320 chamadas; Figura 5). Só o 14B com thinking chegou a 3/8. Quando a V2.1 passou a oferecer só regras aplicáveis e a avançar o período automaticamente, as derivações passaram a terminar.
- **A V2.2 não supera a V2.1 de forma consistente.** Ganha no 14B sem thinking (57,6 % contra 51,6 %), perde no 14B com thinking (51,4 % contra 58,4 %) e empata, dentro da variabilidade, no 8B (55,4 % contra 56,5 % com thinking e 43,0 % contra 43,5 % sem). Com uma corrida por célula, essas diferenças não se separam do ruído.
- **O efeito do thinking não é consistente.** No 8B, ligar o thinking ajuda (V2: 40 % contra 11 %; V2.1: 56 % contra 44 %; V2.2: 55 % contra 43 %). No 14B o sinal se inverte em duas de três versões. Como ligar o thinking também muda a temperatura, os efeitos não se separam.
- **A V2.1 e a V2.2 passam do motor determinístico original** (47 %), mas usam um motor corrigido. A comparação justa seria com o motor corrigido rodando sem LLM, que não foi medido (Seção 6).

### 4.2 Qualidade das etapas segundo o juiz

A Figura 3 apresenta a avaliação do juiz para a linhagem Sara.

**Figura 3 – Percentual de etapas totalmente corretas segundo o juiz**

![ALT:figuras/fig6_juiz_llm.png](figuras/fig6_juiz_llm.png)

**Fonte:** elaborado pelo autor, a partir de `runs/judge_dev.md`. O percentual é calculado sobre as etapas em que houve mudança (corretas em relação às julgadas, entre parênteses). Os rótulos estão em inglês porque foram copiados da fonte. A métrica olha a qualidade de cada etapa, não a derivação inteira: um agente que faz poucas etapas, mas certas, pontua bem aqui e mal no recall.

O GPT-5 acerta de 83 % a 92 % das etapas que produz, qualquer que seja a ferramenta, e seu limite é a cobertura. Os Qwen ficam entre 3 % e 32 %: o 14B entre 14 % e 32 % e o 8B entre 3 % e 15 %. Acrescentar ferramentas não melhora o 8B de forma monotônica, e o exemplo resolvido o leva a 3 %. A exceção é o workflow por século com 8B (42 %), a melhor configuração Qwen da linhagem Sara. É também a única dessa linhagem em que o código controla o avanço no tempo e a parada. O padrão coincide com o que a linhagem Fireworks confirmaria depois.

### 4.3 Quanto o modelo realmente decide

A Figura 4 separa as chamadas ao modelo conforme ofereçam ou não uma escolha real.

**Figura 4 – Chamadas ao modelo por palavra e quantas oferecem escolha real**

![ALT:figuras/fig3_espaco_de_decisao.png](figuras/fig3_espaco_de_decisao.png)

**Fonte:** elaborado pelo autor, a partir das corridas Fireworks (lotes de 8 palavras). No Loop6-FW e na V2, todas as chamadas contam como decisões livres. Na V2.1 e na V2.2, os turnos de regra se dividem em forçados (exatamente uma regra pendente) e com escolha (mais de uma regra pendente). O restante são turnos sem regra pendente (avanço, adiamento, encerramento). Os valores do Loop6-FW e da V2 vêm do total de chamadas HTTP, com repetições incluídas.

Na V2.2, de cerca de 134 turnos de regra por lote de 8 palavras, 101 são forçados e 33 têm escolha. Na V2.1, são 82 forçados e 51 com escolha. O controlador da V2.2 reduz a escolha real a cerca de 4 decisões por palavra, e nas outras cerca de 13 o modelo apenas confirma a única opção válida. Grande parte do desempenho da V2.2 é, portanto, determinada pelo motor e pelas restrições históricas. O modelo pesa num número pequeno de pontos de ramificação, justamente os mais difíceis, como a ordem entre síncope e sonorização em *bonitate*.

### 4.4 Como cada palavra termina

A Figura 5 mostra o motivo de término das 8 palavras em cada configuração.

**Figura 5 – Motivo de término de cada palavra**

![ALT:figuras/fig4_terminacao.png](figuras/fig4_terminacao.png)

**Fonte:** elaborado pelo autor, a partir da última tentativa de cada palavra nas corridas de 8 palavras. Na V2.1 8B sem thinking foi usada a primeira de três corridas, e na V2.2 sem thinking, a primeira de duas corridas idênticas. Cor e hachura codificam o motivo: `submitted`, `max_turns` e `max_turns_saved`, `partial_max_turns` e `invalid`.

"Submetida" não significa "correta". No Loop6-FW com thinking, as 8 palavras foram submetidas e nenhuma forma final ficou correta, porque o `submit` original aceita derivações incompletas. Sem thinking, o modelo se perde e esgota os turnos: no 8B, 7 palavras por `max_turns_saved` e 1 por `max_turns`; no 14B, 2 submetidas, 5 `saved` e 1 `max_turns`. Na V2, as falhas trocam de lado: o `submit` fica bloqueado até o último período, e o modelo, que propõe regras não aplicáveis e não avança, esgota cerca de 320 turnos. No 8B, as 8 palavras terminam por `partial_max_turns`, com e sem thinking. No 14B com thinking, 3 foram submetidas, 3 pararam por limite e 2 foram inválidas. No 14B sem thinking, 7 pararam por limite e 1 foi inválida. Na V2.1 e na V2.2, todas as palavras são submetidas, porque a pré-verificação e o avanço automático eliminam os dois modos de falha.

### 4.5 Variabilidade

A Figura 6 mostra a dispersão entre repetições de uma mesma configuração.

**Figura 6 – Recall de cada repetição, com a mesma configuração e as mesmas palavras**

![ALT:figuras/fig5_variabilidade.png](figuras/fig5_variabilidade.png)

**Fonte:** elaborado pelo autor, a partir das corridas repetidas. Cada ponto é uma corrida, e pontos iguais foram deslocados só para ficarem visíveis. O painel A é o piloto de 2 palavras (*bonitate* e *pugnos*), e o painel B são lotes de 8 palavras repetidos. Foi excluída a corrida 20261221_012711.

A Tabela 6 traz o recall de cada corrida do piloto de 2 palavras com thinking ligado.

**Tabela 6 – Recall por corrida no piloto *bonitate* e *pugnos* (thinking ligado)**

| Versão | 8B | 14B |
|---|---|---|
| V2 | 70,2 · 26,9 | – |
| V2.1 | 69,8 · 30,2 · 29,8 | 33,1 · 33,1 · 63,1 · 59,8 |
| V2.2 | 36,1 · 66,1 · 36,1 | 79,4 · 79,4 · 72,7 |

**Fonte:** elaborado pelo autor. Valores em porcentagem.

No 8B, a mesma configuração vai de cerca de 30 % a cerca de 70 %. A distribuição é bimodal: ou o modelo acerta a ordem crítica em *bonitate* (síncope pretônica antes ou depois da sonorização) e a derivação inteira segue certa, ou erra e o erro se propaga em cascata. O 14B na V2.2 é a única configuração estável no piloto (73 % a 79 %), coerente com o papel do `defer_rule`, mas são apenas 3 corridas. Nos lotes de 8 palavras, a V2.1 8B sem thinking varia 9 pontos entre 3 corridas (40,0 % a 49,1 %). As duas corridas de cada configuração sem thinking da V2.2 deram resultados idênticos. Isso não basta para afirmar determinismo com temperatura 0,7, e pode ser coincidência num espaço de decisão pequeno.

As fontes de variação identificadas são: a amostragem sem semente; a ordem entre regras sobrepostas, como `syncope_pret` contra `sonorisation` em *bonitate*; as cascatas, em que uma escolha errada cedo invalida as etapas seguintes; os poucos pontos de ramificação reais, de modo que cada um pesa muito; e a infraestrutura, com *cold starts* (HTTP 503) e 14 pares de corridas da V2.2 sobrepostas no mesmo deployment, o que torna os tempos de execução não comparáveis.

### 4.6 Loop6 e V2.2: a diferença arquitetural

**Tabela 7 – Comparação entre o Loop6 e a V2.2**

| Dimensão | Loop6 (Sara e Fireworks) | V2.2 Fireworks |
|---|---|---|
| Padrão | Agente ReAct: o modelo escolhe a próxima ferramenta e os argumentos em cada turno | Workflow determinístico com nó de decisão LLM: o código percorre os estados, e o modelo só é chamado num ponto de escolha |
| Avanço no tempo | Modelo | Código (relógio de data viável mais antiga e períodos automáticos) |
| Regras oferecidas | Todas as do período; o modelo pode pedir regras inaplicáveis | Só as aplicáveis, pré-verificadas numa cópia e filtradas por datas e dependências |
| Ordem entre regras | Modelo, sem restrições | Modelo, mas restrito por dependências e conflitos de origem; pode adiar com `defer_rule` |
| Escrita das formas | Motor original | Motor corrigido |
| Parada | Modelo (`submit` aceita derivação incompleta) | Código (`submit` só depois do último período) |
| Explicação | Modelo | Gerada a partir das transições do motor |
| Contexto | Reconstruído a cada turno a partir da tabela | Estado mínimo com as regras elegíveis |
| Modos de falha típicos | Submeter cedo; perder-se e esgotar turnos | Erro de ordem num ponto de ramificação, que se propaga |
| Resultado com Qwen 8B | 2–7 % de recall, 0/8 | 43–55 % de recall, 5–7/8 |

**Fonte:** elaborado pelo autor, a partir do código-fonte e dos resultados da Seção 4.

## 5 Discussão

### 5.1 QP1: Qwen3 como agentes ReAct

Nas arquiteturas em que o modelo decide quase tudo (baseline, Loop1 a Loop6 e Loop6 no Fireworks), os Qwen de 8B e 14B ficaram entre 0 % e 7 % de recall e acertaram 0 de 8 formas finais. Com a mesma arquitetura, o GPT-5 chegou a 25 %–44 % e a 2–5 formas finais. A resposta à QP1 é negativa para esses modelos e esse conjunto de arquiteturas. O resultado é coerente com as limitações de planejamento e de autoverificação descritas na literatura (VALMEEKAM et al., 2023; KAMBHAMPATI et al., 2024). Os modos de falha observados também: o modelo submete cedo, com derivação incompleta, ou se perde e esgota os turnos (Seção 4.4).

### 5.2 QP2: transferir decisões ao código

O desempenho só mudou de patamar quando o código passou a controlar o fluxo. A V3 mostra o limite dessa estratégia: o pipeline fixo controla o avanço e a parada, mas o modelo de 8B ainda escreve as formas e não escreve corretamente a notação de Bourciez, e cada erro se propaga às etapas seguintes. O resultado é 3 % a 5 % de recall e 0 de 8 formas finais em 6 corridas. Controlar o fluxo não basta se a escrita continua com o modelo. As versões V2.1 e V2.2 retiram do modelo a escrita, o avanço e a parada, e oferecem só regras já verificadas. Aí o recall sobe para 40 %–58 %, e as formas finais, para 4–7 de 8.

### 5.3 QP3: atribuição do ganho

O ganho não pode ser creditado ao modelo. Há três razões. Primeiro, na V2.2 cerca de 75 % dos turnos de regra são forçados: só há uma regra pendente, e o modelo apenas a confirma (Seção 4.3). Segundo, da V2 em diante usa-se uma cópia corrigida do motor de derivação, e o motor determinístico original marca 47 % e 4/8. O motor corrigido não foi medido sozinho, e parte do ganho pode vir apenas das correções. Terceiro, a V2.1 e a V2.2 foram ajustadas nas mesmas 8 palavras em que foram avaliadas.

Em termos do arranjo LLM-Modulo (KAMBHAMPATI et al., 2024), o desempenho observado é o de um sistema em que o verificador e o motor fazem quase todo o trabalho e o modelo resolve poucos pontos de ramificação. A V2.2 não é um agente melhor: ela retira do modelo quase todas as decisões em que ele errava. O Loop6 pede que o modelo planeje, execute e verifique uma derivação longa. A V2.2 pede que escolha, poucas vezes por palavra, entre alternativas válidas. Isso serve ao objetivo prático, uma derivação correta, mas limita o que se pode concluir sobre a capacidade do modelo. Para isolar a contribuição do LLM, é preciso compará-lo, no mesmo motor corrigido, com uma política trivial (sempre a primeira regra elegível) e com uma política aleatória entre as regras elegíveis.

### 5.4 QP4: variabilidade e limites da inferência

A variabilidade é alta e bimodal no 8B, e a maior parte das configurações de 8 palavras tem uma única corrida. Diferenças como as observadas entre a V2.1 e a V2.2 não se separam do ruído. Esse quadro é o que a literatura sobre avaliação em PLN recomenda evitar: relato de corrida única, ausência de testes e de repetições (DROR et al., 2018; DODGE et al., 2019; BOUTHILLIER et al., 2021).

### 5.5 Implicações para a linguística computacional

Três implicações merecem registro. A primeira é que a ordenação cronológica, e não a aplicação isolada de uma regra, é o ponto difícil: os erros se concentram nos pontos de ramificação, como a ordem entre síncope e sonorização em *bonitate*, que a tradição didática resolve por testes diagnósticos de cronologia relativa (LÉONARD, 2019). Isso sugere que codificar esses testes no verificador pode ser mais eficaz do que esperar que o modelo os infira. A segunda é que um catálogo de regras curado e datado, com remissões a fontes (no caso da V3, às páginas de Léonard), é um ativo reutilizável e auditável, ao contrário de regularidades aprendidas implicitamente. A terceira é a relação com o trabalho de Naik et al. (2025): enquanto eles usam LLMs para induzir as leis a partir de exemplos, aqui as leis são dadas, e o desafio é aplicá-las na ordem certa. Os dois problemas são complementares, e um sistema completo poderia combiná-los.

## 6 Ameaças à validade e limitações

**Validade interna.**

1. **Ajuste e avaliação no mesmo conjunto.** As 8 palavras do dev orientaram as correções do motor, as restrições históricas e as regras de conflito (por exemplo, `nasal_oi`). Os resultados da V2.x são, por construção, otimistas, e o risco de sobreajuste é alto (GORMAN; BEDRICK, 2019).
2. **Motor corrigido não medido sozinho.** A referência de 47 % e 4/8 é o motor original. Parte do ganho da V2 em diante pode vir das correções do motor.
3. **Thinking confundido com temperatura.** Ligar o thinking também muda a temperatura (0,6 com e 0,7 sem), de modo que os efeitos não se separam.
4. **Infraestrutura.** As corridas sobrepostas no mesmo deployment e os *cold starts* invalidam a comparação de tempos. Os tempos do Loop6-FW (cerca de 31 minutos no 8B e 15 no 14B) são aproximados.

**Validade estatística.**

5. **n = 1 na maioria das células.** Das configurações de 8 palavras da linhagem Fireworks, só a V2.1 8B sem thinking (3 corridas) e a V2.2 sem thinking (2 corridas cada) foram repetidas. Sem semente e sem testes de significância, a variabilidade observada é maior que várias das diferenças entre versões.

**Validade de construto.**

6. **A métrica exata é rígida.** Etapas corretas com grafia diferente contam como erro. O juiz LLM só existe para a linhagem Sara e é um modelo da família Claude, com os vieses descritos por Zheng et al. (2023).
7. **Procedência das referências não auditada.** Não verificamos se as derivações de referência do repositório-base estão de acordo com Léonard (2019) ou com outra fonte, nem a origem das regras da linhagem Fireworks.
8. **A Figura 1 é uma classificação manual** feita a partir da leitura do código, e não uma medição.

**Validade externa.**

9. **Escopo.** Foram usadas 8 palavras e modelos de duas faixas de tamanho. Os resultados não se generalizam a outros modelos, a outras palavras nem a outras línguas.
10. **Dados faltantes.** No Loop6-FW sem thinking, uma das 8 palavras não foi avaliada (7/8). O motivo de término do Loop6-FW teve de ser recuperado por busca textual, porque `dev_predictions.json` não tem o campo `finish`.

## 7 Conclusão e trabalhos futuros

Este estudo comparou 11 agentes baseados em Qwen3 na derivação fonética histórica do latim ao francês. Os resultados indicam que modelos de 8B e 14B não conduzem sozinhos a derivação, pois ficam entre 0 % e 7 % de recall como agentes ReAct. Indicam também que o desempenho só mudou de patamar (40 % a 58 % de recall, 4 a 7 de 8 formas finais) quando o código assumiu o avanço no tempo, a elegibilidade das regras, a escrita das formas e a parada. O ganho, porém, é em grande parte do controle externo e do motor: cerca de 75 % dos turnos de regra da V2.2 são forçados, o motor corrigido não foi medido isoladamente, e a avaliação foi feita no mesmo conjunto usado no ajuste.

Os trabalhos futuros, em ordem de prioridade, são:

1. **Separar um conjunto de teste** de palavras nunca usadas no desenvolvimento, de preferência com mais de 30 palavras e cobrindo os fenômenos difíceis (síncope, palatalização, nasalização), e congelá-lo. As fichas de derivação de Léonard (2019) são uma fonte natural de itens, sujeita às condições de uso da obra.
2. **Medir as ablações no mesmo motor corrigido:** motor sem LLM, política trivial (sempre a primeira regra elegível), política aleatória entre as regras elegíveis e a V2.2 com Qwen 8B e 14B. Só a diferença entre a V2.2 e essas referências mede a contribuição do modelo.
3. **Repetir cada configuração ao menos 3 vezes**, com semente fixa quando o provedor permitir, e relatar média e intervalo (DODGE et al., 2019; BOUTHILLIER et al., 2021).
4. **Separar thinking de temperatura**, testando ligado e desligado com a mesma temperatura.
5. **Isolar a infraestrutura**, sem rodar duas corridas ao mesmo tempo no mesmo deployment.
6. **Tornar o `defer_rule` mais criterioso**, registrando quando o adiamento muda o resultado e testando uma regra explícita de desempate para pares conhecidos.
7. **Investigar *peccatos*** e as demais palavras que falham com frequência, uma a uma, para separar erro do motor de erro de decisão.
8. **Estender o juiz LLM à linhagem Fireworks** e auditar a procedência das derivações de referência.
9. **Construir uma V4 autônoma**, em que o modelo escolhe a ação e decide quando parar, somente depois de congelar a V3 e compará-la com a V2 no mesmo conjunto de teste.

## Declarações

**Disponibilidade de código e dados.** O código-base da linhagem Sara é público (SARA-GRACA, 2026). Os scripts de consolidação e de geração das figuras, os dados consolidados e o manifesto das figuras estão em `work/relatorio-tecnico/` do repositório do autor (Apêndice B).

**Uso de ferramentas de IA.** A análise secundária dos dados, a geração das figuras e a redação deste texto foram feitas com o auxílio de um assistente de IA (Claude Code, da Anthropic), a partir dos arquivos de avaliação do projeto. As referências bibliográficas foram conferidas em bases públicas (Apêndice C). O autor deve revisar o conteúdo, ler as obras citadas e responder por ele.

## Referências

ANTHROPIC. **Building effective agents**. [S. l.]: Anthropic, 19 dez. 2024. Disponível em: https://www.anthropic.com/research/building-effective-agents. Acesso em: 21 dez. 2026.

AKAVARAPU, V. S. D. S. Mahesh; BHATTACHARYA, Arnab. Cognate Transformer for automated phonological reconstruction and cognate reflex prediction. In: CONFERENCE ON EMPIRICAL METHODS IN NATURAL LANGUAGE PROCESSING, 2023, Singapore. **Proceedings** [...]. [S. l.]: Association for Computational Linguistics, 2023. p. 6852–6862. DOI: 10.18653/v1/2023.emnlp-main.423.

BELCAK, Peter et al. **Small language models are the future of agentic AI**. [S. l.]: arXiv, 2025. arXiv:2506.02153. Disponível em: https://arxiv.org/abs/2506.02153. Acesso em: 21 dez. 2026.

BOUCHARD-CÔTÉ, Alexandre; HALL, David; GRIFFITHS, Thomas L.; KLEIN, Dan. Automated reconstruction of ancient languages using probabilistic models of sound change. **Proceedings of the National Academy of Sciences**, Washington, DC, v. 110, n. 11, p. 4224–4229, 2013. DOI: 10.1073/pnas.1204678110.

BOURCIEZ, Édouard; BOURCIEZ, Jean. **Phonétique française**: étude historique. Paris: Klincksieck, 1967.

BOUTHILLIER, Xavier et al. **Accounting for variance in machine learning benchmarks**. [S. l.]: arXiv, 2021. arXiv:2103.03098. Disponível em: https://arxiv.org/abs/2103.03098. Acesso em: 21 dez. 2026.

DODGE, Jesse et al. Show your work: improved reporting of experimental results. In: CONFERENCE ON EMPIRICAL METHODS IN NATURAL LANGUAGE PROCESSING AND INTERNATIONAL JOINT CONFERENCE ON NATURAL LANGUAGE PROCESSING, 2019, Hong Kong. **Proceedings** [...]. [S. l.]: Association for Computational Linguistics, 2019. p. 2185–2194. DOI: 10.18653/v1/D19-1224.

DROR, Rotem et al. The hitchhiker's guide to testing statistical significance in natural language processing. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 56., 2018, Melbourne. **Proceedings** [...]. [S. l.]: Association for Computational Linguistics, 2018. p. 1383–1392. DOI: 10.18653/v1/P18-1128.

FOURRIER, Clémentine; BAWDEN, Rachel; SAGOT, Benoît. Can cognate prediction be modelled as a low-resource machine translation task? In: FINDINGS OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS: ACL-IJCNLP 2021, 2021, [online]. **Findings** [...]. [S. l.]: Association for Computational Linguistics, 2021. p. 847–861. DOI: 10.18653/v1/2021.findings-acl.75.

GORMAN, Kyle; BEDRICK, Steven. We need to talk about standard splits. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 57., 2019, Florence. **Proceedings** [...]. [S. l.]: Association for Computational Linguistics, 2019. p. 2786–2791. DOI: 10.18653/v1/P19-1267.

GU, Jiawei et al. **A survey on LLM-as-a-judge**. [S. l.]: arXiv, 2024. arXiv:2411.15594. Disponível em: https://arxiv.org/abs/2411.15594. Acesso em: 21 dez. 2026.

HE, Andre; TOMLIN, Nicholas; KLEIN, Dan. Neural unsupervised reconstruction of protolanguage word forms. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 61., 2023, Toronto. **Proceedings** [...]. Volume 1: long papers. [S. l.]: Association for Computational Linguistics, 2023. p. 1636–1649. DOI: 10.18653/v1/2023.acl-long.91.

JÄGER, Gerhard. Computational historical linguistics. **Theoretical Linguistics**, Berlin, v. 45, n. 3–4, p. 151–182, 2019. DOI: 10.1515/tl-2019-0011.

KAMBHAMPATI, Subbarao et al. LLMs can't plan, but can help planning in LLM-Modulo frameworks. In: INTERNATIONAL CONFERENCE ON MACHINE LEARNING, 41., 2024, Vienna. **Proceedings** [...]. [S. l.]: PMLR, 2024. (Proceedings of Machine Learning Research, v. 235). Disponível em: https://arxiv.org/abs/2402.01817. Acesso em: 21 dez. 2026.

KAPLAN, Ronald M.; KAY, Martin. Regular models of phonological rule systems. **Computational Linguistics**, Cambridge, MA, v. 20, n. 3, p. 331–378, 1994. Disponível em: https://aclanthology.org/J94-3001/. Acesso em: 21 dez. 2026.

KIM, Young Min et al. Transformed protoform reconstruction. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 61., 2023, Toronto. **Proceedings** [...]. Volume 2: short papers. [S. l.]: Association for Computational Linguistics, 2023. p. 24–38. DOI: 10.18653/v1/2023.acl-short.3.

LÉONARD, Monique. **Exercices de phonétique historique**. Paris: Armand Colin, 2019. (Cursus). ISBN 978-2-200-62544-3.

LIST, Johann-Mattis; GREENHILL, Simon J.; GRAY, Russell D. The potential of automatic word comparison for historical linguistics. **PLOS ONE**, [S. l.], v. 12, n. 1, e0170046, 2017. DOI: 10.1371/journal.pone.0170046.

LIU, Nelson F. et al. Lost in the middle: how language models use long contexts. **Transactions of the Association for Computational Linguistics**, Cambridge, MA, v. 12, p. 157–173, 2024. DOI: 10.1162/tacl_a_00638.

LU, Liang; XIE, Peirong; MORTENSEN, David. Semisupervised neural proto-language reconstruction. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 62., 2024, Bangkok. **Proceedings** [...]. Volume 1: long papers. [S. l.]: Association for Computational Linguistics, 2024. p. 14715–14759. DOI: 10.18653/v1/2024.acl-long.788.

MADAAN, Aman et al. **Self-Refine**: iterative refinement with self-feedback. [S. l.]: arXiv, 2023. arXiv:2303.17651. Disponível em: https://arxiv.org/abs/2303.17651. Acesso em: 21 dez. 2026.

MELONI, Carlo; RAVFOGEL, Shauli; GOLDBERG, Yoav. Ab antiquo: neural proto-language reconstruction. In: CONFERENCE OF THE NORTH AMERICAN CHAPTER OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS: HUMAN LANGUAGE TECHNOLOGIES, 2021, [online]. **Proceedings** [...]. [S. l.]: Association for Computational Linguistics, 2021. p. 4460–4473. DOI: 10.18653/v1/2021.naacl-main.353.

NAIK, Atharva et al. Programming by example meets historical linguistics: a large language model based approach to sound law induction. In: ANNUAL MEETING OF THE ASSOCIATION FOR COMPUTATIONAL LINGUISTICS, 63., 2025, Vienna. **Proceedings** [...]. Volume 1: long papers. [S. l.]: Association for Computational Linguistics, 2025. p. 29628–29647. DOI: 10.18653/v1/2025.acl-long.1432.

POPE, Mildred K. **From Latin to Modern French with especial consideration of Anglo-Norman**: phonology and morphology. 2. ed. Manchester: Manchester University Press, 1952.

SARA-GRACA. **agregation-agent**: an LLM agent tackling the historical phonetics question of the French Agrégation exam. [S. l.]: GitHub, 2026. Software. Commits 093a6d8 (código) e d283c75 (resultados). Disponível em: https://github.com/sara-graca/agregation-agent. Acesso em: 21 dez. 2026.

SCHICK, Timo et al. **Toolformer**: language models can teach themselves to use tools. [S. l.]: arXiv, 2023. arXiv:2302.04761. Disponível em: https://arxiv.org/abs/2302.04761. Acesso em: 21 dez. 2026.

SUMERS, Theodore R. et al. Cognitive architectures for language agents. **Transactions on Machine Learning Research**, [S. l.], 2024. arXiv:2309.02427. Disponível em: https://arxiv.org/abs/2309.02427. Acesso em: 21 dez. 2026.

VALMEEKAM, Karthik et al. **On the planning abilities of large language models**: a critical investigation with a proposed benchmark. [S. l.]: arXiv, 2023. arXiv:2302.06706. Disponível em: https://arxiv.org/abs/2302.06706. Acesso em: 21 dez. 2026.

WANG, Xuezhi et al. Self-consistency improves chain of thought reasoning in language models. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS, 11., 2023, Kigali. **Proceedings** [...]. [S. l.]: ICLR, 2023. arXiv:2203.11171. Disponível em: https://arxiv.org/abs/2203.11171. Acesso em: 21 dez. 2026.

WEI, Jason et al. **Chain-of-thought prompting elicits reasoning in large language models**. [S. l.]: arXiv, 2022. arXiv:2201.11903. Disponível em: https://arxiv.org/abs/2201.11903. Acesso em: 21 dez. 2026.

WILLARD, Brandon T.; LOUF, Rémi. **Efficient guided generation for large language models**. [S. l.]: arXiv, 2023. arXiv:2307.09702. Disponível em: https://arxiv.org/abs/2307.09702. Acesso em: 21 dez. 2026.

WONG, Bang. Points of view: color blindness. **Nature Methods**, [S. l.], v. 8, p. 441, 2011. DOI: 10.1038/nmeth.1618.

YANG, An et al. **Qwen3 technical report**. [S. l.]: arXiv, 2025. arXiv:2505.09388. Disponível em: https://arxiv.org/abs/2505.09388. Acesso em: 21 dez. 2026.

YAO, Shunyu et al. ReAct: synergizing reasoning and acting in language models. In: INTERNATIONAL CONFERENCE ON LEARNING REPRESENTATIONS, 11., 2023, Kigali. **Proceedings** [...]. [S. l.]: ICLR, 2023. arXiv:2210.03629. Disponível em: https://arxiv.org/abs/2210.03629. Acesso em: 21 dez. 2026.

ZHENG, Lianmin et al. Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In: ADVANCES IN NEURAL INFORMATION PROCESSING SYSTEMS, 36., 2023, New Orleans. **Proceedings** [...]. Datasets and Benchmarks Track. [S. l.]: NeurIPS, 2023. arXiv:2306.05685. Disponível em: https://arxiv.org/abs/2306.05685. Acesso em: 21 dez. 2026.

ZINK, Gaston. **Phonétique historique du français**. Paris: Presses Universitaires de France, 1986.

## Apêndice A: Glossário

- **ReAct:** padrão em que o modelo alterna raciocínio e chamadas de ferramenta, escolhendo a próxima ação em cada turno (YAO et al., 2023).
- **Workflow com nó LLM:** fluxo de controle fixo, definido em código, em que o modelo só é consultado em pontos específicos de decisão (ANTHROPIC, 2024).
- **LLM-Modulo:** arranjo em que o LLM propõe candidatos e verificadores externos os checam (KAMBHAMPATI et al., 2024).
- **Recall exato de etapas:** fração das etapas da referência reproduzidas com a mesma regra e a mesma forma resultante.
- **Turno forçado:** turno em que só uma regra está pendente, de modo que a resposta do modelo não altera o resultado.
- **Pré-verificação:** teste de aplicabilidade de uma regra numa cópia do estado, feito antes de oferecê-la ao modelo.
- **`defer_rule`:** ferramenta da V2.2 que adia uma regra elegível, tratando a ordem como hipótese.
- **Cronologia relativa:** ordem entre duas mudanças sonoras, deduzida do resultado observado (LÉONARD, 2019).
- **Notação de Bourciez:** sistema de transcrição com diacríticos usado nos manuais franceses de fonética histórica, com equivalências no Alfabeto Fonético Internacional.
- **M, R, C:** categorias de responsabilidade da Seção 3.4: modelo, restrito e código.

## Apêndice B: Proveniência e reprodutibilidade

Todos os números do texto foram recalculados a partir dos arquivos de avaliação existentes. Nenhum valor foi copiado de relatórios intermediários sem conferência. Os artefatos estão em `work/relatorio-tecnico/`.

**Tabela B.1 – Artefatos de reprodutibilidade**

| Artefato | Função |
|---|---|
| `consolidar_dados.py` | Lê `comparison_dev.md`, `judge_dev.md`, `remote-summaries.json`, as avaliações da V3 e as execuções Fireworks, e gera `dados_relatorio.json` |
| `dados_relatorio.json` | Dados consolidados: 18 linhas Sara, 13 do juiz, 8 de Loop5 e Loop6, 6 da V3 e 46 corridas Fireworks |
| `runs_fireworks.json` | Uma entrada por corrida Fireworks (46) |
| `figuras.py` | Gera as 6 figuras (PNG a 200 dpi e SVG) e o manifesto |
| `figuras/figuras_manifesto.json` | Fontes e transformações de cada figura |

**Fonte:** elaborado pelo autor.

Para regenerar os dados e as figuras, a partir de `work/relatorio-tecnico/`:

```powershell
python consolidar_dados.py <raiz-do-repositorio> dados_relatorio.json runs_fireworks.json
python -I figuras.py dados_relatorio.json figuras
```

## Apêndice C: Verificação das referências

As referências foram conferidas em 21 de dezembro de 2026 em bases públicas. A conferência confirma a existência da obra e os metadados bibliográficos (autores, título, veículo, ano, páginas e DOI). Ela não substitui a leitura da obra.

**Tabela C.1 – Fontes de verificação**

| Referências | Fonte de verificação |
|---|---|
| Léonard (2019) | Open Library (ISBN 978-2-200-62544-3, Armand Colin, 15/05/2019) e ficha técnica da obra |
| Zink (1986) | Open Library (primeira publicação em 1986, PUF) |
| Bourciez e Bourciez (1967) e Pope (1952) | Catálogos de bibliotecas (CAVAL, Universidade de Brest, TAMU, CiNii) |
| Kaplan e Kay (1994) | ACL Anthology (J94-3001, BibTeX) |
| Bouchard-Côté et al. (2013), List et al. (2017), Jäger (2019), Liu et al. (2024), Wong (2011) | Crossref (DOI) |
| Meloni et al. (2021), Fourrier et al. (2021), He et al. (2023), Kim et al. (2023), Lu et al. (2024), Naik et al. (2025), Akavarapu e Bhattacharya (2023), Gorman e Bedrick (2019), Dodge et al. (2019), Dror et al. (2018) | Crossref e BibTeX do ACL Anthology (local e editora dos anais) |
| Yao et al. (2023), Yang et al. (2025), Zheng et al. (2023), Schick et al. (2023), Wei et al. (2022), Wang et al. (2023), Kambhampati et al. (2024), Valmeekam et al. (2023), Sumers et al. (2024), Willard e Louf (2023), Belcak et al. (2025), Gu et al. (2024), Madaan et al. (2023), Bouthillier et al. (2021) | API do arXiv (título, autores, data e comentário de publicação) |
| Anthropic (2024) e Sara-Graca (2026) | Página do artigo (publicado em 19/12/2024) e API do GitHub (repositório público e os dois commits citados) |

**Fonte:** elaborado pelo autor. Alguns trabalhos citados como pré-publicações do arXiv podem ter sido publicados em veículos com revisão por pares depois da versão consultada; convém conferir antes da submissão.

## Apêndice D: Matriz de comparação dos agentes por fase (F0 a F4)
