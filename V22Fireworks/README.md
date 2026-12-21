# V2.2Fireworks

Variante independente para Qwen3 8B e 14B em deployments Fireworks. Lancador: `executar_V22Fireworks.py`. Resultados: `V22Fireworks/execucoes`. A V2.1 e suas corridas nao foram alteradas.

## Mudancas

O motor, o catalogo, as ferramentas de transformacao e o avaliador sao copias byte a byte da V2.1. A mudanca esta no controlador e em `historical.py`:

1. **Intervalos historicos:** cada aplicacao atualiza um limite inferior de data viavel. Uma regra cujo intervalo terminou antes desse limite nao pode ser aplicada a uma configuracao criada posteriormente, mesmo dentro do mesmo bloco de 200 anos. O limite nao representa uma data observada exata; e uma restricao computacional de consistencia.
2. **Prioridade e dependencias:** entre candidatas mecanicas, o controlador prioriza o inicio viavel mais antigo e respeita dependencias quando a regra anterior tambem esta aplicavel. Regras com a mesma prioridade continuam sendo escolhidas pelo modelo. A prioridade por inicio e uma hipotese padrao, nao uma demonstracao historica.
3. **Adiamento explicito:** quando duas regras conflitantes tem intervalos sobrepostos, o modelo pode pedir `defer_rule`, indicando a regra, a regra que deve precede-la, a forma atual e a justificativa. O programa verifica a sobreposicao, a disponibilidade e o conflito entre as duas ordens em copias da derivacao. A plausibilidade linguistica da justificativa permanece **nao verificada** e fica sinalizada para revisao. Isso permite uma hipotese de sincope tardia sem impor que toda sincope deva preceder a sonorizacao.
4. **Origem dos segmentos:** a abertura de nasais simples do seculo XI nao e transferida automaticamente ao nucleo proveniente de `nasal_oi`. A origem e considerada alem da transcricao visivel.
5. **Fases distintas:** a sincope de penultima tardia nao e antecipada para o periodo latino apenas porque as duas fases compartilham um ID no catalogo.
6. **Conflito de africada final:** quando ambas estao aplicaveis, a reducao da africada precede a perda de `-s`. A dependencia nao obriga aplicar uma regra cujas condicoes nao sejam satisfeitas.
7. **Explicacoes factuais:** cada etapa exportada descreve as formas adjacentes e a mudanca realmente executada pelo motor. O texto do modelo fica em `model_explanation`, com `model_explanation_verified: false`. Uma regra com duas formas intermediarias recebe uma descricao propria para cada etapa.

A pre-verificacao continua transacional e falha de modo conservador: um erro de verificacao nao autoriza avanco de periodo. Os avancos sem pendencias continuam locais, sem chamadas a API. Regras excluidas por intervalo ou origem ficam em `control_events`, com o motivo; nao desaparecem silenciosamente.

Uma hipotese alternativa pode mudar o resultado. `historical_review_required` registra as palavras com adiamento explicito, mesmo quando o percurso foi submetido. Nao existe descarte livre de regras por uma justificativa arbitraria.

## Fundamento e limites

A politica usa o catalogo existente e a skill local [leonard-phonetique-historique](../.agents/skills/leonard-phonetique-historique/SKILL.md), especialmente o [capitulo de nasalizacao](../.agents/skills/leonard-phonetique-historique/chapters/ch06-nasalisation.md) e os criterios de cronologia relativa por sonorizacao. Abertura de vogais simples e abertura posterior a reducao de ditongos nao sao intercambiaveis.

Os criterios sao gerais; nao ha teste de nome `bonitate` ou `pugnos` na politica. A inferencia nao recebe as etapas nem as formas latinas/finais do gabarito. O alvo frances continua sendo fornecido como nas variantes anteriores. As referencias completas sao usadas depois, pelo avaliador.

Esta variante nao corrige todas as limitacoes foneticas do motor ou do catalogo. Intervalos largos, leituras latinas alternativas e dependencias incompletas ainda podem produzir percursos inadequados. A regra de prioridade e uma escolha metodologica explicita, nao um consenso comprovado para todo vocabulario.

## Preparo no PowerShell

Execute na raiz:

```powershell
Set-Location -LiteralPath 'C:\desenvolvimento\agenteqwen'
rtk python --version
rtk pixi --version
```

Se o Pixi instalado no perfil nao estiver no PATH desta janela:

```powershell
$env:Path = "$env:USERPROFILE\.pixi\bin;$env:Path"
rtk pixi --version
```

O ambiente compartilhado continua definido em `qwen14\projeto_093a6d8\pixi.toml`. Se a V2.1 ja executa, **nao e necessario preparar novamente**. Para o primeiro preparo, sem outras corridas usando o ambiente:

```powershell
rtk python executar_V22Fireworks.py --preparar
```

Esse comando usa o lock existente e nao chama a Fireworks. Nao e necessario Ollama nem GPU local. A implementacao nao executou o preparo nem alterou o ambiente.

Se a chave ja estiver definida nesta janela, conserve-a. Para carregar uma chave previamente salva como variavel de usuario:

```powershell
if ([string]::IsNullOrWhiteSpace($env:FIREWORKS_API_KEY)) {
    $env:FIREWORKS_API_KEY = [Environment]::GetEnvironmentVariable('FIREWORKS_API_KEY', 'User')
}
```

Se ainda precisar informa-la:

```powershell
$credencialFireworks = Read-Host 'Cole sua chave Fireworks' -AsSecureString
$env:FIREWORKS_API_KEY = [System.Net.NetworkCredential]::new('', $credencialFireworks).Password
```

Antes de executar:

```powershell
if ([string]::IsNullOrWhiteSpace($env:FIREWORKS_API_KEY)) {
    throw 'FIREWORKS_API_KEY nao foi preenchida.'
}
```

O deployment deve estar disponivel na Fireworks. Os IDs permanecem em `settings.py`: `qwen3-8b-h200` e `qwen3-14b` da conta ja configurada. Erros de chave, suspensao ou deployment continuam sendo reportados e preservados.

## Piloto com cronometro

Mantenha os mesmos dois etimos, thinking e limite do piloto V2.1:

```powershell
$cronometroFireworks = [System.Diagnostics.Stopwatch]::StartNew()
rtk python executar_V22Fireworks.py --modelo qwen3:8b --etimos bonitate pugnos --thinking ligado --max-turnos 40
$codigoFireworks = $LASTEXITCODE
$cronometroFireworks.Stop()
Write-Host 'V2.2 8B ligado | Duracao:' $cronometroFireworks.Elapsed '| Codigo:' $codigoFireworks
```

Para o 14B:

```powershell
$cronometroFireworks = [System.Diagnostics.Stopwatch]::StartNew()
rtk python executar_V22Fireworks.py --modelo qwen3:14b --etimos bonitate pugnos --thinking ligado --max-turnos 40
$codigoFireworks = $LASTEXITCODE
$cronometroFireworks.Stop()
Write-Host 'V2.2 14B ligado | Duracao:' $cronometroFireworks.Elapsed '| Codigo:' $codigoFireworks
```

Os dois modelos podem ser executados em janelas distintas, cada uma com a chave em seu ambiente. Uma pasta unica e criada por corrida. A copia V2.2 pode coexistir com corridas V2.1; evite editar a V2.2 enquanto ela estiver em uso e nao reinstale o ambiente compartilhado durante corridas.

Depois do piloto:

```powershell
rtk python executar_V22Fireworks.py --modelo qwen3:8b --palavras 8 --thinking ligado
rtk python executar_V22Fireworks.py --modelo qwen3:14b --palavras 8 --thinking ligado
rtk python executar_V22Fireworks.py --modelo qwen3:8b --palavras 8 --thinking desligado
rtk python executar_V22Fireworks.py --modelo qwen3:14b --palavras 8 --thinking desligado
```

`--etimos` seleciona nomes do conjunto dev em ordem explicita; `--palavras N` seleciona as primeiras N entradas. Nao use as duas opcoes juntas. Os nove etimos adicionais dos testes offline nao foram adicionados ao conjunto dev do lancador.

Os padroes foram preservados: oito palavras, thinking ligado, 40 turnos por palavra, uma tentativa por palavra e ate seis retries HTTP por chamada. `--max-turnos` aceita 20 a 120; `--tentativas-palavra` aceita 1 a 3. Adiamentos e recuperacoes consomem turnos. Um retry HTTP nao e um novo turno do modelo.

| Parametro | Thinking ligado | Thinking desligado |
| --- | --- | --- |
| temperature | 0.6 | 0.7 |
| top_p | 0.95 | 0.8 |
| top_k / min_p | 20 / 0 | 20 / 0 |
| max_tokens por resposta | 8192 | 2048 |
| parallel_tool_calls | false | false |

## Resultados e auditoria

As corridas ficam em `V22Fireworks\execucoes\<data>_<modelo>_V2.2Fireworks_...`. Em `runs\<nome>`:

- `status.json` e `RESUMO.md`: conclusao, acertos, chamadas, tokens reportados e palavras com hipoteses para revisao.
- `api_calls.jsonl`: todas as tentativas HTTP, incluindo retries e erros.
- `dev_attempts.jsonl`: todas as tentativas por palavra, com `trace`, `control_events`, `historical_decisions` e contadores.
- `dev_responses.json`: registros selecionados para avaliacao.
- `dev_all_report.md` e `dev_all_evaluation.json`: todas as previsoes disponiveis, incluindo parciais.
- `dev_completed_report.md` e `dev_completed_evaluation.json`: somente percursos submetidos, quando houver.

`temporal_exclusions` e `origin_exclusions` contam exclusoes por estado, nao necessariamente regras distintas. `explicit_deferrals` conta decisoes alternativas. `factual_steps` conta etapas com descricao observada. `recovery_calls` e subconjunto das chamadas, portanto nao deve ser somado novamente a `latin_calls + rule_calls + completion_calls`.

O `config.json` registra hashes do motor, catalogo, controlador e politica historica. `referencia_v21.json` permite verificar que os 22 arquivos de referencia da V2.1 permaneceram intactos.

Codigo 0 significa que todos os percursos solicitados foram submetidos; nao comprova acerto fonetico ou validacao das hipoteses. Codigo 1 indica parcial/falha; 130 indica interrupcao tratada por Ctrl+C. Consulte os arquivos mesmo apos uma falha.

## Validacao realizada

```powershell
rtk python -B tests/test_V22Fireworks.py
rtk python -B V22Fireworks/auditar.py
```

Se o Python do sistema nao tiver as dependencias, use o ambiente ja existente:

```powershell
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python -B tests/test_V22Fireworks.py
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python -B V22Fireworks/auditar.py
```

Foram aprovados **40 testes**. A auditoria usa o controlador real e escolhas simuladas, primeiro escolhendo a primeira candidata liberada e depois a ultima, sem pedir adiamentos. Nas duas ordens:

- 8/8 palavras concluiram;
- 7/8 formas finais corresponderam ao avaliador;
- `bonitate` e `pugnos` acertaram, em 18 e 19 chamadas;
- `peccatos` permaneceu incorreta: `[pęšẹ́]`;
- nove outros etimos concluiram dentro de 40 turnos, em testes somente estruturais, sem certificacao fonetica.

No teste integrado dos dois etimos piloto, recall e precisao foram aproximadamente 0.79 e a pontuacao ponderada das etapas foi aproximadamente 0.89; ainda restaram diferencas intermediarias, inclusive data e notacao. Os arquivos detalhados estao em [auditorias/validacao_v22](auditorias/validacao_v22/resultado.md).

Isso nao e um resultado dos modelos Qwen. As oito palavras ja participaram da calibracao. O resultado deterministico anterior de 8/8 do motor executado diretamente nao deve ser confundido com estes 7/8 do controlador que seleciona regras por turnos.

Nenhuma chamada paga foi feita. O proximo passo e comparar pilotos reais repetidos, com os mesmos parametros e distinguindo tempo de inicializacao, retries, acertos finais, etapas e decisoes que exigem revisao. Nao ha percentual de melhoria de tempo ou acerto garantido.
