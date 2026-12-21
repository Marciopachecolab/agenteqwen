# Definições dos agentes e comparação dos sistemas

Revisão documental de 20/12/2026. Este texto explica as responsabilidades de
cada componente. Não cria novos agentes, não modifica regras e não autoriza
a execução de modelos ou o avanço das fases do plano.

## 1. Modelo, agente, ferramenta e avaliador

Um **modelo** é o mecanismo que produz uma resposta a partir de um pedido.
`qwen3:8b`, `qwen3:14b` e GPT-5 são modelos. O tamanho do modelo não define
quem controla a derivação: isso depende do programa que o utiliza.

Um **agente**, neste projeto, é um programa no qual o modelo pode escolher
uma ação, consultar uma ferramenta, observar o resultado e escolher a próxima
ação. Esse ciclo se repete até uma entrega ou um limite de tentativas.

Uma **ferramenta** é uma função com uma tarefa definida, como analisar o latim
ou aplicar uma regra. Uma ferramenta executada por código não é outro modelo
e não constitui, por si só, um segundo agente.

Um **motor de regras** percorre operações programadas e calcula as formas.
Não depende de um modelo para decidir o próximo passo. É a base do híbrido atual.

O **avaliador** compara a resposta com as formas esperadas e calcula medidas.
Ele não decide as regras durante a derivação. Conhecer o resultado da avaliação
não autoriza ajustar o motor com base nas palavras reservadas.

Uma analogia: o modelo é um consultor; a ferramenta é um instrumento; o agente
é a organização do trabalho; o avaliador é a correção posterior da prova.
Trocar o consultor não significa trocar os instrumentos nem a maneira de corrigir.

## 2. Visão geral: quem faz o quê

| Sistema | Quem escolhe a próxima regra? | Quem escreve a nova forma? | Quem determina o encerramento? | Participação do modelo |
|---|---|---|---|---|
| Híbrido no estado atual | Código, pela ordem implementada | Código | Fim da lista programada | Nenhuma |
| Híbrido previsto no plano | Código, por século, condição e dependência | Código | Código, depois do último século | Só poderá escolher opções em casos incertos aprovados |
| Loop 6 local | Modelo, consultando ferramentas | Código, por `apply_rule` | Modelo pede `submit`; código também impõe limite de turnos | Conduz a sequência de ações |
| Motor original só de código | Código, por ordem cronológica e ordem da tabela | Código | Fim da lista programada | Nenhuma |
| Resposta direta publicada | Modelo propõe a sequência na resposta | Modelo | Fim da geração da resposta | Produz a derivação |
| Loops 1–3 publicados | Modelo, com as ferramentas disponíveis em cada configuração | Modelo escreve a derivação entregue | Modelo chama `submit_answer`, sujeito ao limite de turnos | Conduz e redige |
| Loop 4 publicado | Modelo escolhe a regra | Ferramenta `write_form` consulta modelo para escrever e extrair a forma | Modelo entrega a resposta, sujeito ao limite de turnos | Conduz e participa da escrita |

“Código escreve” não significa “resultado garantidamente correto”. Uma função
pode aplicar uma regra mal implementada ou em momento inadequado. Por isso os
testes de construção, os negativos e a validação são necessários.

### Verificar uma operação é diferente de avaliar a resposta

| Sistema | Verificação durante a produção | Avaliação posterior |
|---|---|---|
| Híbrido atual e motor original | Condições implementadas nas funções de regra | Comparação com as fichas ou com o conjunto autorizado |
| Loop 6 | `apply_rule` testa as condições que o código conhece e pode recusar; a configuração não inclui `check_step` separado | Avaliador original compara a entrega com o esperado |
| Loops 1–3 nas configurações descritas | `submit_answer` confere campos e estrutura; isso não certifica a fonética | Avaliador mede a qualidade depois |
| Loop 4 nas configurações Qwen conferidas | A escrita é consultada ao modelo; não há `check_step` entre as três ferramentas selecionadas | Avaliador mede a qualidade depois |
| Híbrido previsto | Código registra também incerteza, origem e fonte, conforme os requisitos ainda pendentes | Avaliação separada, sem usar os erros reservados para construir regras |

Uma entrega aceita pelo programa pode estar linguisticamente errada. A
aceitação de formato, a aplicação de uma função e o acerto na avaliação
são verificações diferentes.

## 3. Híbrido atual: definição dos componentes existentes

O estado histórico chega ao bloco A da Fase 4. Na retomada, apenas o
reconhecimento e a revisão da proteção foram concluídos. As autorizações
vigentes e as pendências estão em [ESTADO.md](ESTADO.md).

### Entrada latina: cadastro, ainda sem escolha por modelo

`motor/derivacao.py::derivar(palavra)` recebe uma identificação latina em texto,
como `NUMERUM`, e a procura no cadastro existente. Lê a forma de entrada em
`fichas/latim.json` e, quando houver, a marca de prefixo em `fichas/prefixos.json`.
Essa função não chama o analisador Collatinus nem oferece opções ao Qwen.

Entradas fora do cadastro podem gerar `KeyError`. Portanto, a interface atual
não equivale à promessa futura de analisar qualquer palavra latina.

### Motor: escolhe e aplica as operações

`motor/regras.py` representa a palavra por segmentos e guarda informações
usadas nas mudanças seguintes. O programa percorre a ordem que está implementada.
Não pede ao modelo que invente formas ou escolha quando parar.

Há avisos de incerteza, mas eles não são um serviço de consulta ao modelo.
Os cinco estados exigidos no plano — `APLICADA`, `SEM_MUDANCA_VISIVEL`,
`NAO_SE_APLICA`, `INCERTA` e `NAO_IMPLEMENTADA` — ainda não são entregues em
cada passo pela interface atual. Também não há garantia de implementação
completa de todas as dependências e desempates previstos no plano.

### Escritor: normalização por código

`motor/escritor.py::escrever` recebe uma forma e ajusta sua escrita conforme
a convenção implementada para os elementos dos ditongos. É uma função Python,
não um modelo de linguagem. A forma anterior à normalização é preservada
como `forma_bruta`.

O leitor não precisa dominar esses sinais para entender a responsabilidade:
essa função decide como apresentar um resultado já calculado; ela não escolhe
livremente uma nova história para a palavra.

### Rastro: registro do que foi calculado

Cada passo atual contém `forma`, `forma_bruta`, `regra`, `periodo` e
`decidido_por`. A página da fonte ainda não é um campo de cada passo.
O retorno também inclui a forma final, a entrada latina, o prefixo e as notas.
O motivo e a página precisam ser consultados nos registros de revisão.

### Avaliador: mede depois da derivação

`avaliacao.py` compara as formas produzidas com as fichas de construção.
Usa a comparação de formas do avaliador original do Loop 6 e acrescenta
a contagem em ordem, as etapas a mais e as categorias históricas de perdas.
Isso não transforma a taxa sobre as fichas de Léonard no recall do dev publicado.

### Situação do modelo neste estado

Há **zero chamadas a modelo** na consulta atual. Nem qwen3:8b nem qwen3:14b
tem papel ativo nessa interface. Local e Colab são locais de execução;
não são tipos diferentes de agente. A futura integração do modelo depende
da Fase 7 e não está autorizada por este pedido documental.

## 4. Híbrido previsto: responsabilidades que ainda são requisitos

| Papel previsto | Responsabilidade | Limite |
|---|---|---|
| Análise latina | Produzir análises possíveis e conservar a informação de quantidade | Não ocultar uma quantidade desconhecida como se fosse confirmada |
| Condutor por código | Percorrer os séculos e testar regras por data e dependência | Não encerrar antes do último século |
| Regra implementada | Verificar condições e calcular a transformação | Consulta de aplicabilidade não deve alterar o estado |
| Escritor por código | Produzir cada forma a partir dos segmentos | O modelo nunca escreve formas |
| Consultor de incertezas | Escolher um código entre opções fechadas, quando autorizado | Sem decisão livre sobre o caminho inteiro |
| Registro de auditoria | Guardar estado, século, regra, página, antes, depois e responsável | Não esconder empate ou resposta inválida |
| Avaliação | Medir resultado e comparar modelo com código por tipo de dúvida | Não construir regras a partir do dev ou da validação |

O primeiro modelo previsto para o teste é o qwen3:8b instalado, com resposta
curta e raciocínio desligado. O 14b é um candidato para comparação futura,
não um substituto já aprovado. Se não demonstrar ganho, o sistema permanece
somente com código. Menos de dez casos de um tipo significa dados insuficientes.

Léonard é a referência escolhida. A skill auxilia a localizar o conteúdo,
mas não é um “agente especialista” capaz de certificar uma transformação.
Uma informação do resumo precisa ser conferida na fonte quando houver dúvida.
Como exemplo geral, o cap. 1, pp. 9–11, distingue quantidade clássica, timbre
e duração posterior: são informações relacionadas, mas não intercambiáveis.

## 5. Loop 6 da pasta local: definição operacional

O lançador `C:\desenvolvimento\agenteqwen\executar_qwen14b_local.py` usa a
cópia completa em `qwen14\projeto_093a6d8`. A pasta `qwen14\loop6` também
existe, mas não é o destino apontado por esse lançador. O menu oferece 8b e
14b, apesar do nome do arquivo mencionar somente 14b.

A configuração de base é `qwen8b_agent-period-apply-rebuilt.json`:
`agent=true`, `context=rebuilt`, limite de 40 turnos e cinco ferramentas.
Um turno é uma chamada do condutor ao modelo; ela pode pedir mais de uma
ferramenta. Não significa um século nem uma transformação.

### Condutor, executor e memória

`src/agent.py` organiza o ciclo com LangGraph. O modelo solicita ferramentas;
o código executa as solicitações e devolve os resultados. Quando não há chamada
de ferramenta, o programa lembra ao modelo que deve utilizá-las, enquanto
houver turnos disponíveis.

`src/tools/derivation.py::Derivation` guarda a entrada escolhida, os segmentos,
os passos, as regras usadas, as recusas e os períodos consultados. No modo
`rebuilt`, `context()` reconstrói o pedido usando esse estado a cada turno,
em vez de reenviar toda a conversa acumulada. O estado continua existindo;
o modelo recebe um resumo dele.

| Ferramenta | Entrada | Saída e responsabilidade |
|---|---|---|
| `latin_form` | Palavra latina | Análises e formas iniciais calculadas com dados do Collatinus; o modelo escolhe uma |
| `start_derivation` | Uma das formas retornadas | Fixa a forma inicial; no Loop 6 ela não deve ser escolhida de novo depois de fixada |
| `rules_in_period` | Ano inicial e final | Lista regras do catálogo compatíveis com o período consultado |
| `apply_rule` | Identificador da regra e explicação | Código testa a regra, calcula formas e registra os passos visíveis |
| `submit` | Sem argumentos | Entrega os passos salvos e encerra a derivação quando aceita |

`applied` significa que houve mudança visível; `no_visible_change` significa
que não se gravou uma nova forma; `refused` indica recusa; `error` indica erro.
Esses retornos originais não devem ser confundidos com os cinco estados
padronizados exigidos para o híbrido futuro.

### Encerramento e limites

`submitted` indica entrega pelo agente. Não certifica a correção linguística
nem comprova que todos os séculos foram examinados. Se o limite for atingido,
o executor pode terminar com `max_turns` ou preservar passos parciais como
`max_turns_saved`. Essas distinções são importantes ao interpretar os relatórios.

O código original permite advertências por ordem cronológica e tem limitações
de registro interno. Aplicação por código não garante que uma consulta seja
isenta de efeitos internos: a proteção contra isso é requisito da nova base.

As formas escolhidas e os períodos consultados dependem do modelo. Por isso,
um motor capaz de escrever uma regra corretamente pode produzir uma derivação
ruim quando o condutor escolhe regras inadequadas ou encerra cedo.

### Entradas, arquivos e falhas

O lançador local oferece modelo, contexto e quantidade de palavras. Usa Ollama
e o endereço `KAGGLE_BASE_URL` para o servidor compatível, mesmo em execução
local. O nome dessa variável não comprova que o processamento ocorreu no Kaggle.

Ele cria pastas de execução em `qwen14/execucoes`, usa dev e pode descarregar
modelos já carregados. Por isso não foi executado nesta revisão. O notebook
Colab acrescenta preparação do ambiente e armazenamento no Drive; não muda
a definição do Loop 6 se o código e a configuração forem os mesmos.

Falhas de rede, argumentos inválidos, ausência de ferramenta, contexto cortado
ou limite de turnos podem impedir uma entrega completa. O 14b local registrou
cortes de contexto; a ausência de relatório final não equivale a recall zero.

## 6. Configurações do GitHub: o nome do agente precisa da versão

As configurações e os resultados de referência pertencem ao commit
`093a6d832b1987acbd00f806c55bae75bdee62e1` de
[sara-graca/agregation-agent](https://github.com/sara-graca/agregation-agent/tree/093a6d832b1987acbd00f806c55bae75bdee62e1).

| Família | Definição e ferramentas | Quem produz a resposta entregue |
|---|---|---|
| Resposta direta | Pedido ao modelo, sem ciclo de escolha de ferramentas | Modelo |
| Conversão de notação | Geração pelo modelo com etapa de conversão de representação; não é o motor de regras | Modelo e conversão de notação |
| Loop 1 | Condutor com `latin_form`; Qwen 8b/14b têm limite de seis turnos nas configurações conferidas | Modelo, por `submit_answer` |
| Loop 2 | Condutor com análise latina e regras por período; configurações Qwen conferidas têm 15 turnos | Modelo, por `submit_answer` |
| Loop 3 | Acrescenta instruções com exemplos; as ferramentas dependem da configuração e da versão | Modelo, por `submit_answer` |
| Loop 4 | Análise latina, regras por período e `write_form`; configurações Qwen conferidas têm 15 turnos | Modelo condutor, apoiado pela escrita consultada ao modelo |
| Loop 5 | Introduz `start_derivation`, `apply_rule` e `submit`; código passa a escrever e guardar as formas; 40 turnos na configuração conferida | Passos mantidos pelo código sob condução do modelo |
| Loop 6 | Mantém as ferramentas do Loop 5 e reconstrói o contexto a cada turno; 40 turnos | Passos mantidos pelo código sob condução do modelo |
| Fluxo por séculos | Programa fixa etapas por período e consulta o modelo; é diferente do ciclo livre do Loop 6 | Resposta construída com participação do modelo |
| `rules_baseline` | `agent=rules`, `provider=none`; análise inicial e transformações por código | Motor original, sem chamadas de modelo |

Na ferramenta `write_form` do Loop 4, o código faz duas consultas ao modelo:
uma para escrever e explicar a forma e outra para extrair a forma do texto.
O “escritor” dessa configuração é diferente do escritor Python do híbrido.

Há uma diferença histórica que afeta reprodução: o relatório
`qwen14b_agent-latin-rules-ex` guarda uma configuração com `search_rules` e
`get_rule`. Já `gpt5_agent-period-ex` usa apenas análise latina e regras por
período. As ferramentas antigas não estão no catálogo atual de `src/agent.py`
conferido. Não se deve afirmar que todos os Loop 3 são o mesmo experimento
nem prometer reproduzir uma configuração antiga sem a versão correspondente.

O avaliador é separado do agente. Ele mede formas, ordem e datas depois da
entrega. Não é um “juiz linguista” que autoriza regras durante a derivação.
Também não há evidência aqui de uma equipe de modelos independentes debatendo:
o fluxo observado é um condutor com ferramentas e, em alguns casos, consultas
adicionais ao modelo para escrita.

## 7. Comparação dos resultados por definição de sistema

Os números abaixo são **medidos historicamente**, sem nova execução de dev.
As métricas de recall e precisão do GitHub conservam os rótulos publicados;
não foram convertidas para medidas exatas.

| Sistema ou configuração | Conjunto | Resultado final | Etapas ou recall | Precisão |
|---|---|---|---|---|
| Híbrido atual, só código | Construção de Léonard | 2/23 avaliados | 67/320 intermediárias, 20,9% bruto | Não equiparada à métrica do GitHub |
| Motor original, só código | Mesma construção de Léonard | 1/23 avaliados | 35/320 intermediárias, 10,9% bruto | Não equiparada à métrica do GitHub |
| Motor original `rules`, só código | Dev publicado, oito palavras | 4/8 | Recall 0,47 | 0,44 |
| GPT-5 Loop 3 com exemplos | Dev publicado, três execuções | Média 3/8 | Recall 0,35 | 0,32 |
| Qwen 14b Loop 1 | Dev publicado, três execuções | Média 2/8 | Recall 0,02 | 0,09 |
| Qwen 14b Loop 2 | Dev publicado, três execuções | Média 0,7/8 | Recall 0,02 | 0,09 |
| Qwen 8b Loop 2 | Dev publicado, três execuções | Média 0/8 | Recall 0,02 | 0,06 |
| Qwen 8b Loop 4 | Dev publicado, uma execução | 0/8 | Recall 0,01 | 0,02 |
| Qwen 27b com conversão | Dev publicado, três execuções | Média 3,7/8 | Recall 0,04 | 0,07 |
| Loop 6 local, qwen3:8b | Tentativa de uma palavra | 0/1 | Recall 0,00 | 0,00 |
| Loop 6 local, qwen3:14b | Tentativa sem avaliação final | Não verificado | Não verificado | Não verificado |

Na construção do híbrido há exclusões históricas ainda em revisão. A meta atual
continua 20/24 finais; o registro 2/23 não modifica essa exigência. A tabela
do GitHub não contém resultado do Loop 6. Outros loops não preenchem essa lacuna.
A comparação completa, as etapas extras e as fontes estão no
[guia de resultados e desempenho](GUIA_RESULTADOS_E_DESEMPENHO.md).

O motor só de código teve os melhores recall e precisão entre as configurações
da tabela publicada. Isso sustenta a investigação de código como base,
mas não prova que o híbrido atual já seja superior aos modelos: faltam uma
avaliação comparável e a revisão dos alvos históricos de Léonard.

### O que muda entre 8b, 14b, local e Colab

Trocar 8b por 14b altera o modelo consultado. Executar no Colab altera o
ambiente. Nenhuma dessas mudanças transfere automaticamente a direção do
modelo para o código, nem implementa as regras que faltam.

No híbrido atual, não há consulta a nenhum deles. No Loop 6, ambos podem
conduzir o mesmo tipo de ciclo, mas os resultados locais disponíveis não
constituem uma comparação controlada: o contexto e a conclusão das tentativas
foram diferentes. Tempos e ressalvas estão no guia; não há novo recall estimado
para Colab ou para o consultor de incertezas previsto no plano.

## 8. Fluxos resumidos

```mermaid
flowchart TD
    A[Palavra cadastrada] --> B[Codigo escolhe e aplica regras]
    B --> C[Codigo normaliza a escrita]
    C --> D[Formas e rastro atuais]
    E[Palavra no Loop 6] --> F[Modelo escolhe uma ferramenta]
    F --> G[Codigo executa e guarda o estado]
    G --> H[Contexto reconstruido para o modelo]
    H --> F
    F --> I[Modelo solicita submit ou atinge limite]
    I --> J[Resposta completa ou parcial]
    K[Resposta direta] --> L[Modelo escreve a derivacao]
    L --> M[Avaliador compara a resposta depois]
```

Os fluxos representam alternativas de arquitetura; não são agentes executando
juntos. No futuro, o híbrido poderá acrescentar uma consulta em uma dúvida
específica. Até demonstrar ganho, essa consulta permanece um requisito em estudo.

## 9. Fontes verificadas e alcance da revisão

- Código local: `motor/derivacao.py`, `motor/regras.py`, `motor/escritor.py`,
  `avaliacao.py` e os arquivos de passagem já conferidos.
- Loop 6 original: `src/agent.py`, `src/tools/derivation.py` e
  [configuração fixa](https://github.com/sara-graca/agregation-agent/blob/093a6d832b1987acbd00f806c55bae75bdee62e1/configs/qwen8b_agent-period-apply-rebuilt.json).
- [Comparação publicada](https://github.com/sara-graca/agregation-agent/blob/093a6d832b1987acbd00f806c55bae75bdee62e1/runs/comparison_dev.md),
  novamente consultada nesta revisão.
- Configurações locais de Loop 1–5, `rules_baseline.json`, GPT-5 Loop 3 e
  `runs/react/loop3/qwen14b_agent-latin-rules-ex/config.json`.
- Skill de Léonard fornecida pelo usuário: apoio terminológico e referência
  às fontes, sem uso de exemplos reservados para construção de regras.

Não houve alteração de código, criação de exemplos linguísticos ou nova
medição. A publicação no GitHub depende de autenticação válida e da confirmação
de que o repositório criado tem visibilidade privada.
