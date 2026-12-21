# Loop6 controlado v1

## Pausar e chamar os modelos depois

Conclua ou interrompa (`Ctrl+C`) os programas locais que chamam os deployments.
Fechar o terminal não desliga as GPUs remotas. Use **scale-to-zero**, com mínimo
de zero réplicas e janela de inatividade de cinco minutos. No PowerShell com
`firectl` instalado e autenticado na conta correta:

```powershell
rtk firectl deployment update qwen3-8b-h200 -a marciopacheco-rz5eb4 --min-replica-count 0 --max-replica-count 1 --scale-to-zero-window 5m
rtk firectl deployment update qwen3-14b -a marciopacheco-rz5eb4 --min-replica-count 0 --max-replica-count 1 --scale-to-zero-window 5m
```

Se não usa o CLI, configure os mesmos campos no painel Fireworks, na seção de
autoscaling de cada deployment. Confira o número efetivo de réplicas: ele deve
chegar a **zero**. Não exclua os deployments para apenas pausá-los. Outras
aplicações, como OpenCode, podem continuar gerando tráfego e impedir a redução.

A próxima chamada pode acordar o deployment e receber HTTP 503 enquanto a
GPU/modelo inicializa. A variante faz retries de rede com pausas de até 30 s.
Para preparar antes de uma análise, configure mínimo de uma réplica e aguarde
ficar disponível, por exemplo:

```powershell
rtk firectl deployment update qwen3-8b-h200 -a marciopacheco-rz5eb4 --min-replica-count 1 --max-replica-count 1
```

Depois, volte ao mínimo zero. A documentação atual informa exclusão automática
após sete dias sem tráfego para deployments com mínimo zero. Isso limita o
tempo de preservação de um deployment ocioso. O programa local não controla
autoscaling nem garante disponibilidade de GPUs no próximo início.

Fonte: [autoscaling Fireworks](https://docs.fireworks.ai/deployments/autoscaling).
Nenhuma configuração remota foi alterada durante a implementação.

## O que foi implantado

Esta é uma **variante experimental**, identificada como `loop6_controlado_v1`.
O lançador original `executar_qwen_fireworks.py`, o projeto fixado em
`qwen14/projeto_093a6d8` e as quatro execuções de referência foram preservados.
`referencias.json` registra a integridade de 76 arquivos de referência e fontes.

O novo programa:

- Oferece ao modelo as leituras de `latin_form`, com lema e morfologia. Aceita
  somente um índice de leitura existente; isso não garante escolha linguística correta.
- Define 12 períodos em anos, de -1000 a 2099, sem sobreposição. O modelo não
  fornece números de séculos ou datas à ferramenta.
- Oferece regras do período atual e bloqueia repetição no mesmo estado interno,
  incluindo quantidades e origem dos sons.
- Antes de avançar, testa regras restantes numa cópia do estado. Se o motor
  ainda encontra mudança aplicável ou atualização interna necessária, pede sua
  resolução. Essa verificação herda as condições e limitações do motor.
- Disponibiliza `submit` apenas após o percurso temporal completo, com validação
  também no executor. Não consulta o gabarito para aceitar encerramento.
- Rejeita múltiplas ferramentas numa resposta, argumentos inválidos e saída
  truncada. Três ações inválidas consecutivas encerram com diagnóstico.
- Mantém 40 turnos por tentativa por padrão. Um bloqueio do motor/modelo fica
  explícito como parcial ou falha, sem repetição ilimitada.
- Registra cada chamada e retry imediatamente, e guarda todas as tentativas de
  palavra. Há uma tentativa por palavra por padrão; ampliar é opção explícita.
- Separa concluídas, parciais, falhas, pendentes e ausentes. A avaliação das
  concluídas fica separada daquela que inclui previsões parciais.

"Concluída" significa **percurso concluído**, não derivação fonética correta.
O controle novo não resolve automaticamente lacunas do motor. A auditoria
offline encontrou 4/8 formas finais correspondentes à referência quando o motor
usa o início do gabarito. Isso é um resultado diagnóstico, não um limite máximo
teórico para o agente, que pode escolher outra sequência de regras.

## Onde executar e preparar

Abra Windows PowerShell e entre na raiz:

```powershell
Set-Location -LiteralPath "C:\desenvolvimento\agenteqwen"
rtk python executar_qwen_fireworks_controlado.py --preparar
```

O preparo usa o mesmo manifesto Pixi e lockfile do Loop6 original, sem chamar a
API. Não é necessário repetir se você já preparou esse ambiente. A execução
normal usa Pixi automaticamente e exige `FIREWORKS_API_KEY` no mesmo terminal.
Não exige Ollama ou GPU local.

```powershell
$credencialFireworks = Read-Host "Cole sua chave Fireworks" -AsSecureString
$env:FIREWORKS_API_KEY = ([System.Net.NetworkCredential]::new("", $credencialFireworks).Password).Trim()
```

Se `pixi run` falhar na inicialização do armazenamento de autenticação do próprio
Pixi, esse erro é anterior à API Fireworks. Nesta implementação os testes foram
executados diretamente pelo Python do ambiente existente como alternativa; isso
não foi usado para fazer inferência. No seu terminal, diagnostique o ambiente
Pixi antes de iniciar uma análise paga.

## Piloto recomendado

Comece por `cantare` e `calidum`, que exercitam seleção de regras e ambiguidade
de leituras latinas:

```powershell
rtk python executar_qwen_fireworks_controlado.py --modelo qwen3:8b --etimos cantare calidum --thinking ligado
```

O comando faz chamadas pagas; não foi executado durante a implementação.
Confira `status.json`, `RESUMO.md`, as formas finais e as recusas antes de
executar as oito palavras. O gabarito só é usado na avaliação posterior.

```powershell
rtk python executar_qwen_fireworks_controlado.py --modelo qwen3:8b --palavras 8 --thinking ligado
rtk python executar_qwen_fireworks_controlado.py --modelo qwen3:14b --palavras 8 --thinking ligado
```

Uma chamada executa um modelo. Para comparação de latência, execute os lotes
separadamente e evite outros clientes no mesmo deployment. Para comparar sem
thinking, troque por `--thinking desligado`. O padrão desta variante é ligado.
As amostragens também variam segundo o preset; isso compara presets completos,
não isola exclusivamente o efeito de thinking.

Opções adicionais:

```powershell
rtk python executar_qwen_fireworks_controlado.py --modelo qwen3:8b --etimos cantare --thinking ligado --max-turnos 60 --tentativas-palavra 2
```

`--max-turnos` aceita 20–120 e `--tentativas-palavra`, 1–3. Aumente somente após
examinar o diagnóstico. Nova tentativa não reaproveita o estado da anterior,
mas preserva seu registro e soma os tokens reportados.
Uma nova chamada ao lançador cria outra pasta; não há retomada automática.

## Parâmetros fixados

| Parâmetro | Thinking ligado | Thinking desligado |
| --- | ---: | ---: |
| temperature | 0,6 | 0,7 |
| top_p | 0,95 | 0,8 |
| top_k | 20 | 20 |
| min_p | 0 | 0 |
| max_tokens por chamada | 8192 | 2048 |
| parallel_tool_calls | false | false |
| context_length_exceeded_behavior | error | error |

Os limites de saída são escolhas iniciais desta variante. Não são garantia de
orçamento suficiente nem valores ótimos. Uma saída com `finish_reason=length`
é registrada e sua ação não é executada.
O pedido `enable_thinking=true` usa o padrão do deployment na tradução Fireworks;
`responses_with_reasoning` no relatório ajuda a confirmar a presença de raciocínio.
Zero respostas nesse campo não é prova universal de ausência de raciocínio, pois
a representação pode variar pelo servidor.

Fontes: [Qwen3](https://huggingface.co/Qwen/Qwen3-8B),
[compatibilidade Fireworks](https://docs.fireworks.ai/tools-sdks/nim-compatibility).

## Resultados e códigos de saída

Pasta exclusiva:

```text
fireworks/controlado_v1/execucoes/<data_modelo_modo_palavras>/
  config.json
  execucao.json
  data/dataset/phonetics/dev.json
  runs/<nome_da_variante>/
    api_calls.jsonl
    dev_attempts.jsonl
    dev_responses.json
    dev_predictions.json
    dev_all_predictions.json
    dev_all_evaluation.json
    dev_all_report.md
    dev_completed_predictions.json
    dev_completed_evaluation.json
    dev_completed_report.md
    status.json
    RESUMO.md
```

Arquivos de avaliação são gerados somente quando há previsões correspondentes.
`dev_predictions.json` é um checkpoint bruto; os conjuntos `dev_all` e
`dev_completed` passam pela conversão usada pelo avaliador original.
`api_calls.jsonl` contém eventos de início, resposta, erro e interrupção, com
respostas, tempos e tokens reportados, sem cabeçalhos de autenticação.
Chamadas sem contagem de tokens são explicitadas; não se inventa uma contagem
nem se garante que uma falha de rede não tenha consumido processamento remoto.

`status.json` mantém o denominador solicitado e registra IDs em `completed`,
`partial`, `failed`, `pending` e `missing_predictions`. O resumo do avaliador
original ainda pode mostrar apenas previsões avaliáveis: leia-o junto com esse
status. Não interprete o denominador condicionado como cobertura completa.

Códigos de saída: **0** para todas as palavras com percurso concluído; **1**
para parciais/falhas/pendentes ou erro fatal; **130** para interrupção. Zero não
significa acerto fonético. Erros 400/401/402/403/404 interrompem o lote, mantendo
as demais palavras como pendentes. Ctrl+C preserva registros já gravados.

## Auditoria offline e referências

Execute sem chave e sem inferências:

```powershell
rtk pixi run --as-is --manifest-path qwen14/projeto_093a6d8/pixi.toml python C:/desenvolvimento/agenteqwen/fireworks/auditar_controlado.py
```

O programa confere o manifesto de integridade e cria uma pasta de auditoria
com leituras latinas, comparação exata com o início da referência e resultados
do motor a partir de cada leitura e do início do gabarito. O gabarito é usado
somente pelo diagnóstico offline, não pela variante de inferência.
Para conferir apenas integridade, use `--verificar-referencias` no fim do comando.

Auditoria produzida nesta implementação:
[latin_motor.md](auditorias/20261220_233746_372559/latin_motor.md).
A correspondência exata do início foi 1/8; inclui quantidades e diacríticos e não
é a mesma métrica tolerante de forma latina do avaliador. O motor com início do
gabarito correspondeu ao final em 4/8 palavras.

O próximo trabalho linguístico é examinar `pugnos`, `peccatos`, `meliorem` e
`calidum`, separando diferenças de representação, regras e condições. Não foram
alteradas regras linguísticas nesta implantação.
