# Resultados, tempo de execução e escolha do modelo

Documento para quem precisa decidir como usar o sistema, sem formação em Linguística.
As [definições dos agentes](DEFINICOES_DOS_AGENTES.md) detalham os componentes,
as ferramentas e a distribuição de responsabilidades de cada configuração.
Conferido em 20/12/2026. Código histórico de referência: commit interno `524482a`;
as alterações posteriores desta retomada são de proteção e documentação.

## 1. O que o programa deve entregar

O programa recebe uma palavra latina e reconstrói as mudanças de pronúncia que
levaram ao francês. Uma derivação é esse caminho completo. O resultado desejado
contém a forma inicial, cada mudança, o século, a regra, a página de Léonard e
a indicação de quem tomou a decisão: código ou, futuramente, modelo.

Pense em uma viagem com várias estações. Acertar a estação de chegada não prova
que o caminho está correto. Por isso avaliamos tanto a forma final quanto as
formas intermediárias. Também contamos estações inventadas: são as etapas a mais.

O livro de Monique Léonard é a referência escolhida. A skill é um resumo útil,
mas pode conter erros. Por exemplo, a mudança de `l` antes de uma consoante
precisa distinguir um contato que já existia no latim de outro criado depois
pela perda de uma vogal: o cap. 7, pp. 89–95, descreve momentos diferentes.
O motor precisa guardar essa história, assim como um prontuário guarda o que
aconteceu antes. Trocar letras sem guardar a origem pode dar a resposta errada.

### O que já existe e o que ainda falta

Há implementação histórica até o bloco A da Fase 4, com quatro lotes registrados.
Na retomada atual, a Fase 0 foi aprovada e a Fase 1 de proteção foi concluída.
Este pedido adicional atualiza a documentação; não inicia a Fase 2 nem o bloco B.

O motor atual trabalha somente com código. Ele consulta formas latinas já
cadastradas e aplica suas regras. Não consulta Ollama nem aceita atualmente um
parâmetro para escolher entre 8b e 14b. O nome “híbrido” descreve a arquitetura
planejada; a participação do modelo ainda não está integrada.

O rastro atual informa forma, regra, intervalo de datas e responsável. Ainda
não entrega, em cada passo, a página da fonte nem os cinco estados de regra
exigidos no plano. A entrada também não é uma palavra latina qualquer: ela
precisa estar cadastrada. O sistema ainda não deve ser apresentado como pronto.

## 2. Como ler as medidas

| Medida | Pergunta que responde | Exemplo didático, sem relação com o conjunto reservado |
|---|---|---|
| Forma final | A pronúncia de chegada está correta? | Acertar 6 de 10 finais significa 60% |
| Recall | Quantas etapas esperadas foram encontradas? | Encontrar 8 de 10 etapas dá recall 80% |
| Precisão | Quantas etapas produzidas estão corretas? | Se o programa produziu 20 e acertou 8, a precisão é 40% |
| Ordem | Os acertos aparecem na sequência correta? | Uma mudança tardia não deve anteceder sua causa |
| Datas | Os passos correspondem aos períodos esperados? | A forma pode estar correta e o século errado |
| Etapas a mais | Quantas formas produzidas não encontram correspondência no caminho esperado? | Produzir muitas alternativas pode elevar o recall sem melhorar a explicação |
| Tempo | Quanto o usuário espera? | Separar carregamento, cálculo e avaliação evita comparações enganosas |

Esse exemplo de recall e precisão explica a ideia. O avaliador original também
faz alinhamentos entre formas e oferece medidas graduais e medidas exatas.
Os números do GitHub abaixo preservam os rótulos `recall` e `precision` publicados;
não foram recalculados como `exact_recall` ou `exact_precision`.
Recall 0,47 significa 47% naquela métrica, não 47% de palavras finais corretas.

Uma taxa sobre as fichas de Léonard também não é automaticamente o recall do
avaliador do concurso. Mudam os alvos, a notação e o modo de contar os acertos.

### Medido, estimado e não verificado

- **Medido:** existe execução ou relatório identificado que sustenta o número.
- **Estimado:** cálculo condicionado a hipóteses explícitas; pode não ocorrer.
- **Não verificado:** faltam dados para atribuir um número com responsabilidade.

Não há justificativa para preencher uma célula desconhecida com um resultado
que esperamos obter. Uma meta é uma exigência futura; não é uma previsão.

## 3. Estado atual: comparação nas fichas de Léonard

Estes números foram reproduzidos em memória na Fase 0 usando os arquivos
históricos de construção. Não são uma nova medição do dev nem da validação.

| Medida | Motor original do Loop 6, sem modelo | Motor atual do hibrido_leonard, sem modelo |
|---|---:|---:|
| Palavras de construção | 24 | 24 |
| Finais avaliados | 23 | 23 |
| Finais corretos | 1/23, ou 4,3% | 2/23, ou 8,7% |
| Intermediárias corretas | 35/320 | 67/320 |
| Percentual sobre todos os alvos | 10,9% | 20,9% |
| Taxa que exclui perdas classificadas como resumidas | 11,9% | 22,4% |
| Etapas a mais | 266 | 231 |
| Casos negativos satisfeitos | 6/13 | 11/13 |

Os casos negativos verificam quando uma regra deve ficar quieta. Melhorar de
6 para 11 nesses casos mostra menos aplicações indevidas nos exemplos testados.
Não prova que o sistema generalize para outras palavras.

Há uma ressalva essencial: o histórico excluiu AMATUM da medida final e cinco
formas intermediárias por dúvidas na fonte. Também adotou uma taxa que deixa
de contar algumas perdas resumidas. A retomada mantém esses números como
registro, mas não aprova silenciosamente a redução da meta para 19/23.
A revisão da Fase 2 precisa resolver as exclusões com fonte e decisão registrada.

As exigências atuais continuam sendo **20/24 finais, 80% das intermediárias e
60% na validação**. A validação histórica já foi utilizada e não deve ser repetida
ou examinada por palavra sem nova decisão. O híbrido ainda não tem medição
atual autorizada no dev.

Fontes internas: [decisões D-6, D-11, D-13 a D-16](DECISOES.md),
[linha de base](medicoes/linha_de_base_latim_20261220T091300Z.json) e
[fim do lote 4](medicoes/construcao_fase4_lote4_20261220T100302Z.json).
Esses dois JSON contêm detalhes somente da construção e dos negativos.

## 4. O que os resultados publicados no GitHub dizem

Fonte conferida: [tabela do projeto original](https://github.com/sara-graca/agregation-agent/blob/093a6d832b1987acbd00f806c55bae75bdee62e1/runs/comparison_dev.md).
O commit `093a6d832b1987acbd00f806c55bae75bdee62e1` também era a ponta de `main`
na consulta. Cada execução usa oito palavras de dev. Valores fracionários de
finais são médias entre execuções, não frações de uma palavra individual.

| Configuração publicada | Execuções | Finais corretos, média por 8 | Recall | Precisão |
|---|---:|---:|---:|---:|
| Só código, `rules` | 1 | 4,0 | 0,47 | 0,44 |
| GPT-5, resposta direta `gpt5-v4` | 3 | 0,0 | 0,01 | 0,01 |
| GPT-5, Loop 1 | 3 | 0,0 | 0,02 | 0,02 |
| GPT-5, Loop 2 | 3 | 2,0 | 0,25 | 0,24 |
| GPT-5, Loop 3 com exemplos | 3 | 3,0 | 0,35 | 0,32 |
| Qwen 8b, resposta direta | 3 | 0,0 | 0,00 | 0,00 |
| Qwen 8b, conversão de notação | 3 | 0,7 | 0,01 | 0,03 |
| Qwen 8b, Loop 1 | 3 | 0,7 | 0,01 | 0,04 |
| Qwen 8b, Loop 2 | 3 | 0,0 | 0,02 | 0,06 |
| Qwen 8b, Loop 3 | 2 | 0,5 | 0,02 | 0,08 |
| Qwen 8b, Loop 4 | 1 | 0,0 | 0,01 | 0,02 |
| Qwen 8b, fluxo por séculos | 1 | 0,0 | 0,01 | 0,02 |
| Qwen 14b, Loop 1 | 3 | 2,0 | 0,02 | 0,09 |
| Qwen 14b, Loop 2 | 3 | 0,7 | 0,02 | 0,09 |
| Qwen 14b, Loop 3 | 3 | 0,7 | 0,01 | 0,02 |
| Qwen 14b, Loop 4 | 1 | 0,0 | 0,01 | 0,04 |
| Qwen 27b, resposta direta | 3 | 0,0 | 0,00 | 0,00 |
| Qwen 27b, conversão de notação | 3 | 3,7 | 0,04 | 0,07 |

São os nomes das configurações do projeto original. Não representam todos o
mesmo modelo, servidor, contexto ou método. Não se deve renomear Qwen 27b para
qwen3:14b, nem usar esses dados para prever o 14b no Colab.

O motor só de código teve, nessa tabela, recall 0,47, precisão 0,44, ordem 1,00
e datas 0,96. Ele encontrou mais etapas que as configurações com modelo ali
publicadas, mas ainda acertou só metade dos finais. Mesmo uma boa ordem entre
os poucos passos encontrados não garante um caminho completo.

O Qwen 27b com conversão quase alcança quatro finais corretos, mas seu recall
é 0,04. Isso ilustra a diferença entre chegar à resposta e explicar o percurso.

**A tabela publicada não contém resultado do Loop 6.** Não se deve apresentar
o recall 0,02 de outro loop como resultado do Loop 6. A referência aproximada
0,05 citada no pedido para o Loop 6 não foi confirmada nesta tabela. O relatório
local da V3 registra recall/precisão 0,05/0,05 e zero finais em três execuções;
a V3 também é outro sistema, com `qwen3-vl:8b`, não o `qwen3:8b` solicitado.
Fonte dessa última informação: `auditoria_rules_v3/auditoria_traces_2026-12-18.md`,
seção “Decisões D-1 a D-8 e execução dev de 19–20/12”, no projeto principal.

## 5. Loop 6 local: o que realmente aconteceu

O Loop 6 é um agente: o modelo escolhe análises e regras e decide quando
terminar; o código aplica as transformações. Seu contexto é reconstruído a
cada turno a partir do estado salvo. Isso é diferente do híbrido planejado,
no qual o código conduz a execução até o último século.

A cópia completa usada pelo lançador local está em
`C:\desenvolvimento\agenteqwen\qwen14\projeto_093a6d8`.
Também existe `qwen14\loop6`, mas o lançador `executar_qwen14b_local.py`
aponta para a primeira. O nome do arquivo não restringe o modelo: ele oferece
8b e 14b no menu. Não executamos esse lançador nesta revisão.

| Observação histórica | qwen3:8b local | qwen3:14b local |
|---|---:|---:|
| Palavras solicitadas | 1 | 1 |
| Contexto solicitado | 16.384 tokens | 4.096 tokens |
| Chamadas de chat registradas no servidor | 22 | 34 |
| Soma da duração dessas chamadas | 2.216,82 s, ou 36,95 min | 4.435,94 s, ou 73,93 min |
| Janela aproximada incluindo início e encerramento do servidor | 38 min 38 s | 76 min 30 s |
| Avisos de corte do pedido ao modelo | 0 | 31 |
| Relatório final de avaliação | Existe | Não encontrado |
| Resultado avaliado disponível | Final 0/1; recall 0,00; precisão 0,00 | Não verificado |

Os tempos são extraídos dos logs existentes. A soma é tempo das requisições
HTTP no servidor, não tempo puro de geração de texto. A janela do servidor
também inclui carregamento, preparação, intervalos e encerramento. Para o 14b,
é tempo consumido em tentativa incompleta, não latência de uma derivação concluída.

No 8b, o registro final contém 22 turnos, 47.350 tokens de entrada somados
entre chamadas e 40.482 tokens de saída. Essa soma de entrada não é o tamanho
de um único contexto: o modelo recebe instruções novamente a cada chamada.
O encerramento `submitted` significa que o agente entregou uma resposta;
não significa que ela estava correta.

No 14b, os avisos mostram pedidos de cerca de 5.795 tokens reduzidos a um limite
efetivo de 2.050 naquela chamada. O contexto solicitado ao carregar o servidor
não garante que toda chamada posterior receba o mesmo espaço útil.
Perder parte das instruções compromete a comparação. Não há base para concluir
que o 14b conhece menos fonética que o 8b a partir desses registros.

### Memória e velocidade

Os dois logs identificam uma RTX 4060 Laptop com 8 GiB de memória gráfica.
O 8b carregou 31 de 37 camadas na GPU; o 14b, 26 de 41. Ambos usaram também
memória do computador. Esses registros descrevem aquelas execuções; não são
uma inspeção do hardware em tempo real.

As páginas oficiais consultadas mostram arquivos de aproximadamente 5,2 GB
para o [qwen3:8b](https://ollama.com/library/qwen3:8b) e 9,3 GB para o
[qwen3:14b](https://ollama.com/library/qwen3:14b), em Q4_K_M. O tamanho do arquivo
não é toda a memória necessária: ainda há espaço para o contexto e o cálculo.
Um contexto maior pode reduzir cortes e, ao mesmo tempo, aumentar a pressão
de memória. A [documentação do Ollama](https://docs.ollama.com/faq) explica como
verificar a divisão entre CPU e GPU. Nenhum modelo foi baixado nesta revisão.

## 6. O que esperar em cada cenário

| Cenário | Resultado e recall que podemos afirmar | Tempo que podemos afirmar |
|---|---|---|
| Híbrido atual, somente código | 2/23 finais e 67/320 intermediárias na construção histórica; recall atual no dev desconhecido | Medição isolada de cálculo abaixo |
| Híbrido atual com intenção de usar qwen3:8b local | A escolha ainda não existe na interface; o motor continua só de código | Zero chamadas ao modelo no motor atual |
| Híbrido atual com intenção de usar qwen3:14b local | Mesma limitação; um modelo maior não altera regras que não o consultam | Zero chamadas ao modelo no motor atual |
| Loop 6 com qwen3:8b local | Um resultado medido; 0/1 final, recall 0,00; amostra insuficiente | Cerca de 38 minutos naquela tentativa |
| Loop 6 com qwen3:14b local | Sem avaliação final; cortes de contexto invalidam uma comparação justa | Cerca de 76 minutos consumidos, sem final avaliado |
| Loop 6 com qwen3:8b no Colab | Não há resultado concluído do Colab identificado nos arquivos examinados | Não verificado; depende da GPU, memória, contexto e número de turnos |
| Loop 6 com qwen3:14b no Colab | Não há resultado concluído identificado nem configuração 14b pronta no notebook examinado | Não verificado; capacidade de executar deve ser conferida antes de medir |
| Motor só de código no Colab | Com os mesmos dados e dependências, espera-se o mesmo cálculo; isso ainda não foi testado lá | GPU não é usada pelo motor atual; tempo no Colab não medido |
| Híbrido futuro com modelo, local ou no Colab | Depende de demonstrar ganho nos casos incertos; não há recall projetável | Tempo do código mais as consultas efetivamente realizadas |

Mudar de computador pode reduzir a espera. Isso, por si só, não corrige uma
regra, uma data ou uma escolha de análise. Preservar o modelo e as opções é
necessário para comparar ambientes; ainda assim, quantização, servidor e
amostragem podem mudar a resposta. Não há garantia de resultados idênticos
com modelos de linguagem.

### Tempo medido do motor atual sem modelo

Uma medição de tempo, sem avaliar acertos, executou dez lotes das 24 palavras
de construção no venv Python 3.13.5 desta máquina:

```text
importação e primeira derivação: 0,043880 s
lote de 24, mínimo / mediana / máximo: 0,025621 / 0,027299 / 0,028314 s
mediana por palavra: 1,1375 ms
chamadas ao modelo: 0
```

O cronômetro começou dentro do processo Python. Não inclui abrir o terminal,
iniciar o interpretador, imprimir todo o caminho, avaliar as formas ou conferir
os 755 arquivos protegidos. Os lotes usaram o processo já aquecido e o cadastro
em memória. É uma medição do cálculo atual, não uma promessa de tempo para
qualquer palavra nem uma comparação controlada com as execuções do agente.

### Como estimar o tempo do Colab sem inventar uma velocidade

A [FAQ oficial do Colab](https://research.google.com/colaboratory/faq.html)
informa que recursos e limites variam; GPU e disponibilidade não são garantidas.
O notebook existente solicita uma GPU e configura contexto de 32.768 tokens,
mas isso não comprova que o modelo caiba completamente na GPU disponível.
Também acompanha `main`, em vez de fixar o commit: duas execuções podem usar
códigos diferentes. Para uma comparação futura, será necessário fixar a versão.

Uma conta de orçamento é:

**tempo total = preparação + carregamento + soma do tempo de cada consulta + avaliação.**

Exemplo exclusivamente ilustrativo: se uma derivação fizer 22 consultas e cada
uma consumir em média 5 segundos, serão 110 segundos de consultas. Com 20 segundos
por consulta, serão 440 segundos; com 100, serão 2.200 segundos. Esses valores
não são medições de Colab nem previsões para 8b ou 14b. Servem para mostrar por
que precisamos medir consultas, não adivinhar a duração pelo nome do modelo.

Não se deve multiplicar a única palavra local por 8 ou 24 e chamar isso de
previsão confiável. Outras palavras podem exigir outro número de turnos ou falhar.

## 7. Por que o modelo será testado apenas nos casos incertos

O plano dá ao modelo uma tarefa menor: escolher entre opções já preparadas
pelo código. Ele não escreverá as formas. É semelhante a pedir uma segunda
opinião em uma bifurcação, sem entregar a direção de toda a viagem.

Na Fase 7, o primeiro candidato autorizado pelo plano é o `qwen3:8b` instalado,
com raciocínio desligado e resposta curta. O uso do 14b exige comparação própria;
este documento não autoriza executá-lo nem baixar modelos. Para cada tipo de
dúvida, serão comparados código e modelo. Com menos de dez casos, a conclusão
será “dados insuficientes”. Se não houver ganho, a recomendação será manter só código.

Respostas inválidas ou pedidos cortados devem manter a escolha do código e
registrar o ocorrido. Essa proteção é requisito futuro: não está comprovada
pela implementação atual. As medidas de duração e tokens disponíveis na
[API do Ollama](https://docs.ollama.com/api/generate) podem apoiar essa avaliação,
mas o registro precisa incluir também o tempo percebido pelo usuário.

## 8. Entrada, saída e uso atual

### Consultar uma palavra cadastrada

Dentro de `C:\desenvolvimento\agenteqwen\hibrido_leonard`, use o Python do venv:

```powershell
rtk C:/Users/marci/Desktop/venv/Scripts/python.exe -X utf8 -B -c "from motor.derivacao import derivar; d=derivar('NUMERUM'); print(d['id'], len(d['passos']), d['final'])"
```

Saída conferida nesta revisão:

```text
NUMERUM 13 [nǫ̃́bR]
```

Para inspecionar o caminho, sem gravar arquivo:

```powershell
rtk C:/Users/marci/Desktop/venv/Scripts/python.exe -X utf8 -B -c "import json; from motor.derivacao import derivar; print(json.dumps(derivar('NUMERUM'), ensure_ascii=False, indent=2))"
```

| Entrada ou saída | Significado |
|---|---|
| `derivar(palavra: str)` | Identificador latino cadastrado; maiúsculas e minúsculas são aceitas |
| `id`, `latim` | Identificador e forma latina usada como ponto de partida |
| `formas`, `passos` | Formas produzidas e rastro de cada transformação visível |
| `forma`, `forma_bruta` em cada passo | Escrita normalizada e escrita anterior à normalização |
| `regra`, `periodo`, `decidido_por` | Regra, intervalo numérico de anos e responsável |
| `final`, `final_bruta` | Última forma nas duas escritas |
| `prefixo`, `notas` | Informação morfológica cadastrada e avisos de incerteza |

A consulta acima não exige variáveis de ambiente de modelo nem gera arquivos.
O módulo lê o cadastro latino e as marcas de prefixo existentes. A página da
fonte ainda precisa ser consultada nos documentos; não há campo de página no passo.

### Falhas e limites que o usuário deve conhecer

| Situação | Comportamento atual ou orientação |
|---|---|
| Palavra não cadastrada | A consulta pode gerar `KeyError`; não há ainda uma mensagem amigável de análise indisponível |
| Cadastro ausente ou JSON inválido | A leitura lança erro de arquivo ou de JSON; não há recuperação automática nessa função |
| Forma final existe, mas a derivação está errada | A existência da resposta não certifica acerto; consultar as métricas e a fonte |
| Incerteza fonética | Há avisos em `notas`; não é uma decisão validada por modelo |
| Duas consultas simultâneas | O motor usa contexto global mutável; uso concorrente não foi validado; os exemplos são sequenciais |
| Arquivo protegido alterado | O verificador retorna falha; parar e mostrar a diferença, sem regenerar o manifesto |
| Falta de espaço | Parar abaixo de 5 GB, conforme a regra do projeto |
| Tentativa de executar o lançador original agora | Ele usa dev, grava em qwen14 e pode descarregar modelos; sua execução não integra esta revisão documental |
| Notebook Colab existente | Contém instalação, download de modelo e uso de dev; não foi executado nem alterado nesta tarefa |

## 9. Próxima decisão do projeto

O resultado útil imediato é uma documentação que permita distinguir três coisas:
o que o código já faz, o que foi medido e o que continua sendo um objetivo.
Agora a revisão das fichas deve resolver notação, exclusões e contaminação.
Depois o catálogo pode avançar por etapas, com regressões e etapas extras visíveis.

O recall histórico de 0,47 do motor original justifica investigar código como
base. Os 2/23 finais atuais mostram que a implementação de Léonard ainda exige
trabalho substancial. Nem o modelo maior nem o Colab substituem essa revisão.

## 10. Fontes e rastreabilidade

- [Evidências e comandos desta revisão](revisao/EVIDENCIAS_DOCUMENTACAO_20261220.md).
- [Estado e limites de autorização](ESTADO.md).
- [Decisões preservadas](DECISOES.md).
- [Comparação original no GitHub, versão fixa](https://github.com/sara-graca/agregation-agent/blob/093a6d832b1987acbd00f806c55bae75bdee62e1/runs/comparison_dev.md).
- [Definição do Loop 6 original](https://github.com/sara-graca/agregation-agent/blob/093a6d832b1987acbd00f806c55bae75bdee62e1/configs/qwen8b_agent-period-apply-rebuilt.json).

Não foram abertas fichas de test, nem executadas novas avaliações de dev ou
validação. Os relatórios históricos serviram para documentação, não para criar regras.
