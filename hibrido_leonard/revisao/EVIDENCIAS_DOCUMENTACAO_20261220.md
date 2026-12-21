# Evidências da revisão documental de 20/12/2026

## Escopo

Revisão solicitada após a Fase 1. Skills aplicadas: `create-docs` e
`leonard-phonetique-historique`. Foram alterados somente documentos Markdown
nesta tarefa. A implementação de proteção pendente no Git veio da Fase 1
anterior, já testada. Não houve nova avaliação de acertos, execução de modelo,
instalação, download de modelo ou alteração de configuração do Windows/Ollama.

## Comparação publicada

Consulta ao repositório público `sara-graca/agregation-agent` por conector GitHub.
Arquivo: `runs/comparison_dev.md`. Referência fixa:
`093a6d832b1987acbd00f806c55bae75bdee62e1`.

A API pública `GET /repos/sara-graca/agregation-agent/commits/main` devolveu:

```text
sha_main 093a6d832b1987acbd00f806c55bae75bdee62e1
data 2026-12-20T01:37:06Z
```

A árvore consultada era completa (`truncated=False`). A tabela contém as
configurações reproduzidas no guia, mas não uma avaliação do Loop 6.
Nenhum arquivo de dataset foi obtido pela consulta à árvore.

Valores principais do arquivo publicado:

```text
rules: 1 execução; final 4/8; recall 0.47; precisão 0.44; ordem 1.00; datas 0.96
gpt5_agent-period-ex: 3 execuções; final médio 3/8; recall 0.35; precisão 0.32
qwen14b_agent-latin: 3 execuções; final médio 2/8; recall 0.02; precisão 0.09
qwen27b_ipa-conversion: 3 execuções; final médio 3.7/8; recall 0.04; precisão 0.07
```

[Fonte permanente](https://github.com/sara-graca/agregation-agent/blob/093a6d832b1987acbd00f806c55bae75bdee62e1/runs/comparison_dev.md).
O guia preserva os rótulos publicados e não os substitui por medidas exatas.

## Registros locais do Loop 6

Fontes somente leitura no projeto principal:

- `qwen14/execucoes/20261220_023102_315336_qwen3_8b_ctx16384_1palavras/ollama.log`;
- seu `runs/react/loop6/qwen3_8b_loop6/dev_summary.md`;
- campos agregados `usage`, `turns`, `finish`, `timestamp` de `dev_responses.jsonl`;
- `qwen14/execucoes/20261220_011333_610217_qwen3_14b_ctx4096_1palavras/ollama.log`;
- configurações e código do lançador, sem executá-los.

Os conteúdos das derivações não foram usados para construir ou ajustar regras.
Não se executou o avaliador; os valores de qualidade vieram do resumo existente.

Extração dos logs, somente linhas HTTP e contagem de avisos:

```text
qwen3_14b_ctx4096: chamadas 34; soma_segundos 4435.94; truncamentos 31
primeira chamada terminou 01:14:46; última terminou 02:30:03
servidor: configuração 01:13:33.661; última linha HTTP 02:30:04

qwen3_8b_ctx16384: chamadas 22; soma_segundos 2216.82; truncamentos 0
primeira chamada terminou 02:31:51; última terminou 03:09:37
servidor: configuração 02:31:02.417; última linha HTTP 03:09:40
```

Horários locais dos logs em 20/12/2026. A duração das chamadas é a soma do
campo de tempo das linhas `[GIN]` que terminam em `/v1/chat/completions`.
As janelas aproximadas do servidor são 76 min 30 s e 38 min 38 s; não são
tempos puros de inferência nem certificam a conclusão do 14b.

```text
8b: prompt_tokens 47350; completion_tokens 40482; turns 22; finish submitted
timestamp final 2026-12-20T06:09:37.432222+00:00
resumo avaliado: final 0/1; recall 0.00; precisão 0.00
14b: nenhum dev_summary/dev_evaluation/dev_responses final encontrado
```

Hardware registrado em ambas as tentativas: RTX 4060 Laptop, 8 GiB.
Camadas na GPU: 8b 31/37; 14b 26/41. Não é leitura atual do hardware.
O 14b registrou pedidos de 5.795 tokens reduzidos a 2.050 tokens.

## Tempo do motor atual, sem modelo

Comando executado a partir de `hibrido_leonard`, sem gravar arquivo:

```powershell
rtk C:/Users/marci/Desktop/venv/Scripts/python.exe -X utf8 -B -c "import time,json,statistics; from pathlib import Path; t=time.perf_counter(); from motor.derivacao import derivar; derivar('SACRAMENTUM'); print('importacao_e_primeira_derivacao_s',round(time.perf_counter()-t,6)); words=[p['id'] for p in json.loads(Path('fichas/construcao.json').read_text(encoding='utf-8'))['palavras']]; values=[];
for _ in range(10):
 t=time.perf_counter(); [derivar(w) for w in words]; values.append(time.perf_counter()-t)
print('palavras_por_lote',len(words),'lotes',len(values)); print('lote_s_min_mediana_max',*[round(x,6) for x in (min(values),statistics.median(values),max(values))]); print('mediana_ms_por_palavra',round(statistics.median(values)*1000/len(words),4)); print('chamadas_modelo',0); print('sem_avaliar_acertos_sem_gravar_arquivos')"
```

Saída, código de retorno 0:

```text
importacao_e_primeira_derivacao_s 0.04388
palavras_por_lote 24 lotes 10
lote_s_min_mediana_max 0.025621 0.027299 0.028314
mediana_ms_por_palavra 1.1375
chamadas_modelo 0
sem_avaliar_acertos_sem_gravar_arquivos
```

O timer inclui importação e primeira consulta na primeira linha; nos lotes,
mede apenas as derivações sequenciais. Não inclui início do interpretador,
impressão, avaliação nem verificação de integridade. Não usa validação ou dev.

## Comportamento da API atual

Conferidos `motor/derivacao.py`, `motor/escritor.py` e a função `derive` de
`motor/regras.py`. Consulta conferida:

```text
NUMERUM 13 [nǫ̃́bR]
passo_chaves ['forma', 'forma_bruta', 'regra', 'periodo', 'decidido_por']
```

Isso confirma que página e estado da regra não fazem parte de cada passo atual.
O uso de cadastro e contexto global também é visível no código. Não se testou
concorrência nem se atribuiu ao sistema uma CLI de modelos que ele não tem.

## Fontes operacionais consultadas

- [Ollama 8b](https://ollama.com/library/qwen3:8b): 5,2 GB, Q4_K_M;
- [Ollama 14b](https://ollama.com/library/qwen3:14b): 9,3 GB, Q4_K_M;
- [Ollama FAQ](https://docs.ollama.com/faq): contexto e divisão CPU/GPU;
- [API generate](https://docs.ollama.com/api/generate): tempos e contadores;
- [Colab FAQ](https://research.google.com/colaboratory/faq.html): recursos variáveis.

São referências consultadas para explicar operação. Não fornecem um benchmark
de fonética para a máquina local ou para o Colab. Os exemplos de orçamento
no guia são ilustrativos; não são previsões.

## Proteção e publicação

Revisão dos documentos: três documentos com links foram conferidos; nenhum
link local inválido. `git diff --check` retornou código 0. A proteção da Fase 1
foi registrada separadamente no commit interno `e3338f8`, sem alterações novas
de código durante a elaboração documental. Antes do commit,
`git -C hibrido_leonard rev-parse --show-toplevel` confirmou
`C:/desenvolvimento/agenteqwen/hibrido_leonard`.

Verificação inicial desta tarefa:

```powershell
rtk C:/Users/marci/Desktop/venv/Scripts/python.exe -X utf8 -B protecao/integridade.py verificar
```

```text
OK: 755 arquivos e 0 links iguais; branch, HEAD e stash iguais.
```

Destino autorizado pelo usuário: `Marciopachecolab/hibrido_leonard`, privado.
O Git interno ainda não tinha remoto. A tentativa `gh repo create` retornou
HTTP 401 por ausência de autenticação. O conector não expõe criação de repositório;
o navegador automatizado também estava indisponível. Não se deve declarar a
publicação concluída sem comprovação da criação privada e do commit remoto.
