# V2.1Fireworks

Variante independente da V2 para Qwen3 8B e 14B em deployments Fireworks. O nome da pasta e do pacote Python e `V21Fireworks`; o nome apresentado nas corridas e `V2.1Fireworks`.

## O que mudou

- Antes de apresentar uma regra ao modelo, o controlador executa uma previa numa copia integral da derivacao. A derivacao real permanece intacta.
- Apenas regras que alteram a forma ou o estado interno relevante sao oferecidas. Quantidade vocalica, origem dos segmentos e pre-requisitos fazem parte da verificacao. Uma atualizacao interna pode ser necessaria mesmo quando a ferramenta responde `refused` ou `no_visible_change`.
- O cache depende do periodo e do estado relevante. Uma regra pode voltar a ser considerada quando esse estado muda.
- O modelo escolhe a leitura latina, a ordem entre as regras elegiveis e o encerramento. O programa avanca automaticamente pelos periodos sem pendencias; esses avancos nao consomem turnos do modelo.
- `advance_period` nao e oferecido ao modelo. Uma tentativa de usa-lo recebe feedback com a acao exigida e os IDs pendentes.
- Os periodos aparecem em anos e seculos. Os intervalos inclusivos da V2 foram preservados: por exemplo, 400–599 inclui o ultimo ano do seculo IV e parte dos seculos V e VI. A exibicao nao altera as datas do catalogo.
- Se uma pre-verificacao falhar, o controlador interrompe a palavra sem autorizar o avanco. A aplicacao real ocorre numa segunda copia e so e confirmada se seu estado e status corresponderem a previa.
- Os resultados registram avancos locais, classificacoes das regras e contadores por etapa. Falhas HTTP 412 interrompem o lote e preservam a causa, assim como os demais erros fatais de credencial/modelo.

O motor, as ferramentas, o catalogo e o conjunto de oito palavras foram copiados da V2. Nao foram alteradas as condicoes foneticas. `referencia_v2.json` registra hashes de 23 arquivos da fonte V2 para verificar sua preservacao.

O limite padrao continua em **40 turnos por palavra**, com uma tentativa por palavra e ate seis retries HTTP por chamada. Um retry HTTP nao e um novo turno do modelo. Tres acoes invalidas consecutivas ainda encerram a tentativa.

| Parametro | Thinking ligado | Thinking desligado |
| --- | --- | --- |
| temperature | 0.6 | 0.7 |
| top_p | 0.95 | 0.8 |
| top_k / min_p | 20 / 0 | 20 / 0 |
| max_tokens por resposta | 8192 | 2048 |
| parallel_tool_calls | false | false |

Esses valores foram mantidos iguais aos da V2 para facilitar a comparacao. A V2.1 nao corrige automaticamente uma leitura latina mal escolhida e nao consulta as formas do gabarito durante a selecao de regras. O alvo frances e fornecido como na V2; o gabarito completo permanece reservado a avaliacao.

## Preparar e executar no PowerShell

Execute na raiz do projeto:

```powershell
Set-Location -LiteralPath 'C:\desenvolvimento\agenteqwen'
rtk python --version
rtk pixi --version
```

Se o Pixi instalado em seu perfil nao estiver no PATH desta janela:

```powershell
$env:Path = "$env:USERPROFILE\.pixi\bin;$env:Path"
rtk pixi --version
```

O ambiente usado e o mesmo das corridas anteriores, definido em `qwen14\projeto_093a6d8\pixi.toml`. O lancador usa `pixi run --as-is`. **Se a V2 ja funciona, nao e necessario preparar novamente.** O comando abaixo instala/verifica o ambiente bloqueado e deve ser reservado ao primeiro preparo, sem corridas utilizando esse ambiente:

```powershell
rtk python executar_V21Fireworks.py --preparar
```

Esse preparo nao chama a Fireworks. O modelo remoto nao exige Ollama nem GPU local.

Se a chave ja estiver salva como variavel de usuario, carregue-a nesta janela sem exibi-la:

```powershell
$env:FIREWORKS_API_KEY = [Environment]::GetEnvironmentVariable('FIREWORKS_API_KEY', 'User')
```

Caso precise informa-la somente nesta sessao:

```powershell
$credencialFireworks = Read-Host 'Cole sua chave Fireworks' -AsSecureString
$env:FIREWORKS_API_KEY = [System.Net.NetworkCredential]::new('', $credencialFireworks).Password
```

Verifique apenas se foi preenchida:

```powershell
if ([string]::IsNullOrWhiteSpace($env:FIREWORKS_API_KEY)) {
    throw 'FIREWORKS_API_KEY nao foi preenchida.'
}
```

O deployment correspondente precisa estar disponivel na Fireworks. Os IDs configurados estao em `settings.py`. Uma conta suspensa ou uma chave invalida continua impedindo a execucao.

### Piloto comparavel, com cronometro

Comece pelos mesmos etimos e mantenha o limite de 40 turnos:

```powershell
$cronometroFireworks = [System.Diagnostics.Stopwatch]::StartNew()
rtk python executar_V21Fireworks.py --modelo qwen3:8b --etimos bonitate pugnos --thinking ligado --max-turnos 40
$codigoFireworks = $LASTEXITCODE
$cronometroFireworks.Stop()
Write-Host 'V2.1 8B ligado | Duracao:' $cronometroFireworks.Elapsed '| Codigo:' $codigoFireworks
```

Para conferir o outro piloto:

```powershell
rtk python executar_V21Fireworks.py --modelo qwen3:8b --etimos cantare calidum --thinking ligado --max-turnos 40
```

Para as quatro combinacoes completas:

```powershell
rtk python executar_V21Fireworks.py --modelo qwen3:8b --palavras 8 --thinking ligado
rtk python executar_V21Fireworks.py --modelo qwen3:8b --palavras 8 --thinking desligado
rtk python executar_V21Fireworks.py --modelo qwen3:14b --palavras 8 --thinking ligado
rtk python executar_V21Fireworks.py --modelo qwen3:14b --palavras 8 --thinking desligado
```

Esses comandos executam sequencialmente se colados juntos. Outra janela pode usar o outro modelo, com sua propria variavel de ambiente. Cada corrida recebe uma pasta unica. Compartilhar um deployment entre corridas pode alterar latencia e limitar a comparabilidade dos tempos.

`--etimos` seleciona os nomes explicitamente e preserva a ordem informada; `--palavras N` seleciona as primeiras N entradas do conjunto. As duas opcoes sao mutuamente exclusivas. O padrao e oito palavras com thinking ligado. `--max-turnos` aceita 20 a 120; `--tentativas-palavra` aceita 1 a 3. Aumentar tentativas aumenta o trabalho e deve ser registrado na comparacao.

## Onde ficam os resultados

As corridas reais ficam exclusivamente em:

```text
C:\desenvolvimento\agenteqwen\V21Fireworks\execucoes\<data>_<modelo>_V2.1Fireworks_...
```

Dentro de `runs\<nome da corrida>`, consulte:

- `status.json` e `RESUMO.md`: concluidas, parciais, falhas, pendentes, tempo, acertos e custos em tokens reportados.
- `api_calls.jsonl`: cada tentativa HTTP, incluindo retries, respostas e erros. Uma chamada sem uso reportado e marcada como tal.
- `dev_attempts.jsonl`: todas as tentativas por palavra, com `trace`, `control_events` e `counters`.
- `dev_responses.json`: registros selecionados para avaliacao.
- `dev_all_evaluation.json` / `dev_all_report.md`: avaliacao que inclui previsoes parciais.
- `dev_completed_evaluation.json` / `dev_completed_report.md`: somente percursos concluidos; nao sao gerados quando nao ha previsoes concluidas.

O `config.json` inclui hashes do controlador, motor e catalogo para identificar a versao utilizada. O codigo nao e congelado integralmente em cada corrida: evite editar esta variante enquanto ela estiver em uso. A V2 anterior pode continuar em execucao durante a criacao desta copia, pois seus arquivos nao foram modificados.

`latin_calls + rule_calls + completion_calls` corresponde aos turnos do modelo em todas as tentativas. `recovery_calls` e um subconjunto dessas chamadas, portanto nao deve ser somado novamente. `automatic_period_advances` conta avancos locais; `eligibility_checks` conta previas locais, sem API. `api_calls` inclui retries HTTP.

Codigo 0 significa que todos os percursos solicitados foram submetidos; nao comprova acerto fonetico. Codigo 1 indica corrida incompleta ou falha; 130 indica interrupcao tratada por Ctrl+C. Mesmo apos uma falha, consulte os arquivos preservados.

## Validacao offline e beneficio esperado

Os testes usam transporte simulado e ferramentas locais reais. Nao geram chamadas pagas:

```powershell
rtk python -B tests/test_V21Fireworks.py
rtk python -B V21Fireworks/auditar.py
```

Se faltarem dependencias no Python do sistema, execute com o ambiente existente:

```powershell
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python -B tests/test_V21Fireworks.py
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python -B V21Fireworks/auditar.py
```

A auditoria deterministica verifica o motor, separado do comportamento de escolha do modelo. As oito palavras foram usadas nos ajustes anteriores; seu resultado nao constitui validacao independente nem garante as etapas intermediarias.

No teste do controlador que escolhe sempre a primeira regra elegivel, `bonitate` e `pugnos` terminaram em 18 e 19 chamadas, sem acoes invalidas, contra o limite de 40 por palavra atingido no piloto V2 fornecido. Isso demonstra o mecanismo de economia, **nao mede o desempenho do Qwen**. Nesse teste simulado, uma das duas formas finais acertou; a ordem escolhida continua relevante.

O beneficio esperado e reduzir recusas mecanicas, pedidos invalidos de avanco e parciais causadas por desperdicio de turnos. Ainda nao foi medido o ganho de tempo ou acerto dos modelos reais. Compare ao menos tres repeticoes por configuracao, mantendo etimos, thinking, limite e amostragem; registre conclusao, acertos finais sobre solicitadas, etapas, chamadas, tokens e tempo. Nao aumente o limite na primeira comparacao.

Nenhum ambiente Pixi nem deployment foi alterado durante a implementacao.
