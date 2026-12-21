# V2fireworks — motor independente

Esta versao possui suas proprias copias do motor, catalogo, ferramentas,
controlador, avaliador e conjunto `dev`, dentro de `V2fireworks/`.
Nao importa o motor original nem o controlador v1 durante a inferencia.
O ambiente de dependencias Pixi existente e compartilhado, evitando reinstalar
as bibliotecas em outro ambiente. Isso nao compartilha regras ou estado.

O lancador exclusivo e `executar_V2fireworks.py`, na raiz do repositorio.
O original `executar_qwen_fireworks.py` e a variante
`executar_qwen_fireworks_controlado.py` continuam disponiveis e inalterados.

## Ajustes do motor

| Grupo | Implementacao V2 |
| --- | --- |
| Ditongo tardio de l velar | Guarda a origem de u e separa assimilacao, velarizacao e monotongacao tardias do au latino |
| Grupos dentais | Assimila o grupo final θs em ts, sem apagar θ isolado indiscriminadamente |
| Ditongo nasal | Conserva marcas de semivogal e nasalidade e acrescenta o percurso nasal ọ̃ĩ > ṹẹ̃ |
| Grupos palatais | Simplifica a geminada e aplica epentese antes de despalatalizar o grupo pertinente |
| Silabas | Reconhece africadas como uma unidade e a lateral palatal como entrave no contexto revisado |
| Vogal inicial | Preserva a variante de ẹ antes da africada postalveolar; evita a centralizacao indevida nesse percurso |
| Consoante restabelecida | Guarda sua origem e permite reavaliar a abertura tonica depois do restabelecimento |
| Nasalidade final | Impede wę̃ > wã pela regra destinada ao contexto oral |
| Unicode | Preserva o caron da segunda parte de uma africada ligada em entradas NFC e NFD |
| Ordem | Respeita dependencias explicitas de eventos com a mesma data; rejeita ciclos |

As novas regras estao em `src/tools/rules.csv` e suas funcoes em
`src/rule_engine.py`. Nao ha tabela etimo -> final correto no motor.
As funcoes recebem segmentos e contexto; o gabarito so e consultado pela
auditoria e pela avaliacao posterior.

Esses ajustes sao experimentais, confrontados com os percursos das oito
palavras do corpus de ajuste. As dependencias nao autorizam aplicar uma regra
fora de seu periodo. Elas tambem nao tornam toda regra historica obrigatoria
para toda palavra.

## Resultado offline e limites

Veja [a auditoria de validacao da V2](auditorias/validacao_v2/resultado.md) e o
[registro detalhado](auditorias/validacao_v2/resultado.json).
O motor deterministico e verificado em dois cenarios: primeira leitura
oferecida pela ferramenta latina e inicio da referencia apenas para diagnostico.

As oito palavras participaram do ajuste. Um resultado de 8/8 nesse conjunto
nao e validacao independente, nao demonstra todas as etapas/datas corretas e
nao promete 8/8 com os modelos Fireworks. O modelo ainda precisa escolher a
leitura adequada e a sequencia de regras. Outros etimos exigem validacao nova.
O catalogo ainda contem escolhas herdadas que nao foram auditadas integralmente.

O controlador preserva os limites e diagnosticos da variante anterior:
12 periodos em anos, anticiclos, bloqueio de encerramento antecipado,
uma ferramenta por resposta, telemetria de todas as tentativas e separacao
entre concluidas, parciais, falhas e pendentes. Concluida nao significa correta.

## Preparacao no Windows PowerShell

```powershell
Set-Location -LiteralPath "C:\desenvolvimento\agenteqwen"
rtk python executar_V2fireworks.py --preparar
```

O preparo usa o manifesto e lockfile existentes em
`qwen14/projeto_093a6d8`. Nao chama a API. Se esse ambiente ja estiver preparado,
nao precisa instala-lo novamente. O codigo executado na analise e o da V2.
Nao e necessario Ollama, GPU local ou OpenCode aberto.

Defina a chave no mesmo terminal:

```powershell
$credencialFireworks = Read-Host "Cole sua chave Fireworks" -AsSecureString
$env:FIREWORKS_API_KEY = ([System.Net.NetworkCredential]::new("", $credencialFireworks).Password).Trim()
```

## Piloto recomendado

Comece por `cantare` (regressao de um caso ja resolvido pelo motor anterior) e
`calidum` (nova evolucao tardia e ambiguidade de leituras latinas):

```powershell
rtk python executar_V2fireworks.py --modelo qwen3:8b --etimos cantare calidum --thinking ligado
```

Esse comando faz chamadas pagas. Nao foi executado durante a implementacao.
Confirme no `status.json` a cobertura, os encerramentos e os acertos antes
de executar os lotes completos.

```powershell
rtk python executar_V2fireworks.py --modelo qwen3:8b --palavras 8 --thinking ligado
rtk python executar_V2fireworks.py --modelo qwen3:14b --palavras 8 --thinking ligado
```

Para comparar velocidade, execute separadamente, sem outro cliente no mesmo
deployment. Para desligar thinking, use `--thinking desligado`.
Os presets de amostragem sao registrados e sao diferentes entre os modos.

Limites opcionais, ajustaveis depois de examinar os diagnosticos:

```powershell
rtk python executar_V2fireworks.py --modelo qwen3:8b --etimos pugnos --thinking ligado --max-turnos 60 --tentativas-palavra 2
```

O padrao continua 40 turnos e uma tentativa por palavra. Cada chamada ao
lancador cria uma pasta nova; nao ha retomada automatica. Ctrl+C preserva
os registros ja gravados.

## Onde ficam os resultados

```text
V2fireworks/execucoes/<data_modelo_modo_quantidade>/
  config.json
  execucao.json
  data/dataset/phonetics/dev.json
  runs/<nome>/
    api_calls.jsonl
    dev_attempts.jsonl
    dev_responses.json
    status.json
    RESUMO.md
    dev_all_predictions.json
    dev_all_evaluation.json
    dev_all_report.md
    dev_completed_predictions.json
    dev_completed_evaluation.json
    dev_completed_report.md
```

Os conjuntos de avaliacao dependem da existencia de previsoes correspondentes.
`status.json` preserva o total solicitado mesmo quando faltam previsoes.
`config.json` registra hashes do motor e catalogo V2 para identificar a versao.
Os tokens incluem todas as tentativas que reportaram uso; chamadas sem
contagem sao identificadas, sem inventar consumo.

O codigo de saida e 0 quando todas as palavras concluem o percurso, 1 quando
ha falhas/parciais/pendentes e 130 em interrupcao. Acerto fonetico e outra medida.
O lancador nao cria, pausa ou altera deployments.

## Auditoria sem API

```powershell
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python C:/desenvolvimento/agenteqwen/V2fireworks/auditar.py
```

Nao exige chave nem envia dados para a Fireworks. Cria uma nova pasta em
`V2fireworks/auditorias`. Se o manifesto de referencias da v1 estiver presente,
confere tambem a preservacao dos arquivos originais.

Para executar os testes isolados:

```powershell
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python C:/desenvolvimento/agenteqwen/tests/test_V2fireworks.py
```

O relatorio `auditorias/validacao_v2/resultado.json` identifica os hashes das
fontes examinadas. Preserve a V2 validada antes de experimentar novas regras.
