# Guia de execução do Loop6 na Fireworks — Windows / PowerShell

## 1. Onde executar

Abra o **Windows PowerShell** pelo menu Iniciar ou abra um terminal PowerShell
no VS Code. Execute no computador que contém este repositório, dentro da pasta:

```text
C:\desenvolvimento\agenteqwen
```

Entre nela com:

```powershell
Set-Location -LiteralPath "C:\desenvolvimento\agenteqwen"
```

Todos os comandos seguintes pressupõem essa pasta. Não execute dentro de
`fireworks`, `src` ou `qwen14`: os exemplos usam caminhos relativos à raiz.
Mantenha o terminal aberto durante a análise.

O programa a iniciar é **`executar_qwen_fireworks.py`**. Ele utiliza o Loop6 em
`qwen14\projeto_093a6d8`, chama a Fireworks pela internet e executa as ferramentas
de fonética e a avaliação neste computador. Não exige GPU local, Ollama,
OpenCode aberto, SDK da Fireworks ou instalação manual de bibliotecas com pip.
O OpenCode e seu `opencode.json` não são usados pelo lançador.

## 2. Pré-requisitos e situação encontrada

Na verificação desta sessão foram encontrados:

| Item | Situação |
| --- | --- |
| Python para iniciar o lançador | Disponível; versão observada 3.13.5 |
| Pixi | `C:\Users\marci\.pixi\bin\pixi.EXE` |
| Python do ambiente do Loop6 | Existe em `qwen14\projeto_093a6d8\.pixi\envs\default\python.exe` |
| Manifesto e lockfile | `qwen14\projeto_093a6d8\pixi.toml` e `pixi.lock` |
| Credencial | Deve estar em `FIREWORKS_API_KEY` na sessão que inicia o programa |
| Deployments | Os dois abaixo precisam estar disponíveis na Fireworks |

O Python que abre o lançador pode ser diferente do Python do Loop6: o lançador
usa somente a biblioteca padrão e aciona automaticamente o Python gerenciado
pelo Pixi para executar o projeto. Não é necessário ativar virtualenv nem usar
`pixi shell`.

Confirme os executáveis disponíveis no seu terminal:

```powershell
rtk python --version
rtk pixi --version
```

Os exemplos usam o wrapper RTK já disponível neste computador. Ele não é uma
dependência do lançador: em outro computador sem RTK, omita apenas `rtk` dos
comandos externos apresentados aqui.

Se Pixi já estiver instalado, não o reinstale. Se não for encontrado, primeiro
feche e reabra o terminal; se necessário, acrescente o local conhecido ao PATH
da sessão:

```powershell
$env:PATH = "C:\Users\marci\.pixi\bin;" + $env:PATH
rtk pixi --version
```

Em outro Windows que realmente não tenha Pixi, a documentação oficial oferece:

```powershell
rtk winget install prefix-dev.pixi
```

Depois da instalação, reabra o PowerShell e entre novamente na raiz do projeto.
Se `python` não for encontrado, instale Python para Windows ou use seu caminho
absoluto; isso se refere ao Python que inicia o lançador, não à instalação das
bibliotecas do Loop6.

Fonte: [instalação do Pixi](https://pixi.prefix.dev/latest/installation/).

## 3. Preparar o ambiente — antes da primeira execução

Na raiz do repositório, rode:

```powershell
rtk python executar_qwen_fireworks.py --preparar
```

Essa opção verifica os arquivos necessários e executa internamente:

```powershell
rtk pixi install --locked --manifest-path "C:\desenvolvimento\agenteqwen\qwen14\projeto_093a6d8\pixi.toml"
```

Execute uma das duas formas, não ambas. Prefira a primeira.

O preparo instala ou sincroniza as dependências fixadas pelo lockfile, sem
atualizá-lo. Pode baixar pacotes e exige acesso à internet se faltarem arquivos
no cache. Não exige chave Fireworks e não faz inferência.

A mensagem esperada é:

```text
Ambiente preparado. Nenhuma chamada a Fireworks foi realizada.
```

Embora o ambiente já exista, essa etapa confirma sua preparação. Se `--locked`
apontar divergência entre manifesto e lockfile, pare e investigue a divergência;
não troque automaticamente por um comando de atualização de dependências.

Não é necessário repetir o preparo antes de cada modelo. Faça-o uma vez e
repita se o ambiente estiver ausente ou suas dependências tiverem mudado.
O lançador normal usa `pixi run --as-is`, portanto não instala automaticamente
dependências ausentes durante a análise.

Fonte: [opções de execução do Pixi](https://pixi.prefix.dev/latest/reference/cli/pixi/run/).

## 4. Disponibilizar a chave sem exibi-la

No mesmo terminal em que você vai executar os modelos, cole:

```powershell
$credencialFireworks = Read-Host "Cole sua chave Fireworks" -AsSecureString
$env:FIREWORKS_API_KEY = [System.Net.NetworkCredential]::new("", $credencialFireworks).Password
```

Cole a chave quando solicitado e pressione Enter. A entrada fica oculta.
Verifique somente se ela foi preenchida:

```powershell
if ([string]::IsNullOrWhiteSpace($env:FIREWORKS_API_KEY)) {
    throw "A chave Fireworks nao foi preenchida."
} else {
    Write-Host "Chave Fireworks definida nesta sessao."
}
```

A variável vale para esse terminal e seus processos filhos. Se abrir outro
terminal, defina a chave novamente. O lançador não busca credenciais do OpenCode
nem carrega automaticamente uma chave Fireworks de `.env` da raiz.
Não é preciso gravar a chave em arquivos ou passá-la como argumento.

## 5. Deployments utilizados

| Modelo escolhido | Campo `model` enviado à API |
| --- | --- |
| `qwen3:8b` | `accounts/marciopacheco-rz5eb4/deployments/qwen3-8b-h200` |
| `qwen3:14b` | `accounts/marciopacheco-rz5eb4/deployments/qwen3-14b` |

Endpoint: `https://api.fireworks.ai/inference/v1/chat/completions`.

Confira no painel da Fireworks se esses deployments estão disponíveis antes
de iniciar. O lançador não cria deployments, não os exclui e não controla
réplicas ou escala. O deployment antigo do 8B em B300 não é utilizado.
IDs e endpoint já estão configurados: você não precisa editar JSONs.

## 6. Primeiro teste com thinking desligado

Depois de preparar o ambiente e definir a chave, execute uma palavra no 8B:

```powershell
rtk python executar_qwen_fireworks.py --modelo qwen3:8b --palavras 1 --thinking desligado
```

Depois execute uma palavra no 14B:

```powershell
rtk python executar_qwen_fireworks.py --modelo qwen3:14b --palavras 1 --thinking desligado
```

São inferências pagas e geram duas pastas próprias de resultados. Verifique
se aparecem chamadas como `latin_form`, `start_derivation`, `rules_in_period`,
`apply_rule` e, ao terminar a derivação, `submit`.
Após a execução, confira também a avaliação e o campo `finish` das respostas.
Uma previsão salva ao atingir o limite de turnos é parcial: não equivale a um
encerramento normal por `submit`.

Não é necessário repetir esses testes a cada uso. Se preferir iniciar direto
o lote, use os comandos da seção seguinte, sabendo que a integração real com
os deployments ainda precisa dessa primeira execução para ser medida.

## 7. Execução completa: oito palavras em cada modelo

Neste guia, **execução completa** significa as oito palavras de `dev.json`,
uma vez em cada modelo: **16 análises no total**. O lançador permite de uma a
oito palavras e seleciona as primeiras na ordem do conjunto original; não
pergunta quais palavras selecionar e não executa outros splits.

Primeiro, execute o lote do 8B e aguarde terminar:

```powershell
rtk python executar_qwen_fireworks.py --modelo qwen3:8b --palavras 8 --thinking desligado
```

Depois execute o lote do 14B:

```powershell
rtk python executar_qwen_fireworks.py --modelo qwen3:14b --palavras 8 --thinking desligado
```

Os comandos são independentes. Dentro de cada execução, o processamento é
sequencial, uma palavra por vez, com até 40 turnos por tentativa de palavra.
Thinking desligado é o padrão; a opção explícita acima documenta sua escolha.
Nenhum parâmetro local `num_ctx` é enviado: a janela de tokens é controlada pelo
deployment. A reconstrução de estado `context: rebuilt` continua ativa.

Se quiser usar o menu interativo:

```powershell
rtk python executar_qwen_fireworks.py
```

Escolha `1` para 8B ou `2` para 14B e, em seguida, a quantidade de palavras.
Uma chamada ao lançador executa somente um modelo.

## 8. Medir o tempo real

Para medir um lote, substitua o comando simples por este bloco:

```powershell
$cronometroFireworks = [System.Diagnostics.Stopwatch]::StartNew()
rtk python executar_qwen_fireworks.py --modelo qwen3:8b --palavras 8 --thinking desligado
$codigoFireworks = $LASTEXITCODE
$cronometroFireworks.Stop()
Write-Host "Duracao:" $cronometroFireworks.Elapsed
Write-Host "Codigo de saida:" $codigoFireworks
```

Para medir o 14B, troque apenas `qwen3:8b` por `qwen3:14b`. O código de saída
zero indica que o processo terminou sem erro fatal, mas é necessário ler as
respostas e a avaliação para conferir palavras com falhas ou resultados parciais.

## 9. Onde ficam os resultados

Todas as execuções Fireworks ficam em:

```text
C:\desenvolvimento\agenteqwen\fireworks\execucoes
```

O terminal imprime o caminho exato de cada execução. Exemplo ilustrativo:

```text
fireworks\execucoes\
  DATA_HORA_qwen3_8b_fireworks_thinking_desligado_8palavras\
    config.json
    execucao.json
    data\dataset\phonetics\dev.json
    runs\react\loop6\qwen3_8b_fireworks_thinking_desligado_loop6\
      config.json
      dev_responses.jsonl
      dev_predictions.json
      dev_evaluation.json
      dev_report.md
      dev_summary.md
      dev_tables\
```

Os arquivos de avaliação dependem de haver previsões para avaliar.

| Arquivo | Uso |
| --- | --- |
| `execucao.json` | Modelo lógico, deployment, thinking, IDs das palavras e referência do código |
| `config.json` | Configuração utilizada, incluindo o extra que desliga thinking |
| `dev_responses.jsonl` | Respostas por palavra, trilha de ferramentas, turnos, tokens, erros e `finish` |
| `dev_predictions.json` | Derivações convertidas para avaliação |
| `dev_evaluation.json` | Métricas detalhadas |
| `dev_report.md` | Relatório de resultados para leitura |
| `dev_summary.md` | Resumo da avaliação |
| `dev_tables` | Estado das derivações salvo pelo Loop6 |

O relatório de escolha de regras é exibido no terminal; o lançador não o salva
em arquivo separado. A chave não é gravada nos arquivos de configuração ou
metadados do lançador. Resultados locais em `qwen14\execucoes` permanecem separados.

## 10. Interrupções e problemas comuns

**Interromper:** pressione `Ctrl+C`. Os arquivos já gravados permanecem. O
lançador não implementa uma opção de retomada: executar novamente cria uma nova
pasta, inclusive se você repetir modelo e quantidade. Não espere que o teste de
uma palavra seja reaproveitado automaticamente no lote de oito.

**Pixi não encontrado:** reabra o terminal ou ajuste o PATH conforme a seção 2.

**Ambiente ausente ou biblioteca não encontrada:** execute `--preparar`. Não
instale dependências manualmente no Python global para corrigir o ambiente Pixi.

**Chave ausente:** defina `FIREWORKS_API_KEY` no mesmo PowerShell usado para rodar.

**HTTP 401/403:** confira a validade da chave e a permissão de acesso ao deployment.

**HTTP 402:** confira saldo/faturamento na Fireworks.

**HTTP 404:** confira se o deployment configurado ainda existe e pertence à conta.

**HTTP 400:** confira o corpo do erro. Uma conversa simples com HTTP 200 não
garante que a combinação de ferramentas e parâmetros do Loop6 foi aceita.

**HTTP 429/5xx ou falha de rede:** o agente já tenta novamente algumas chamadas,
com pausas progressivas. Isso pode prolongar bastante o tempo. Um deployment
reduzido a zero pode precisar acordar antes de atender.

**`max_turns_saved`:** houve salvamento parcial ao atingir o limite; confira o
conteúdo antes de tratá-lo como derivação concluída.

Ao concluir, se desejar retirar a credencial da sessão:

```powershell
$env:FIREWORKS_API_KEY = $null
$credencialFireworks = $null
```

Encerrar o programa não encerra as GPUs remotas. Confira no painel a política
de escala e o estado dos deployments para controlar o tempo provisionado.

## 11. Previsão de tempo — ambos sem thinking

Esta é uma **estimativa de planejamento, não um benchmark Fireworks do Loop6**.
Nenhuma chamada paga foi realizada para produzi-la. Considera deployments
disponíveis, ambiente pronto, execução sequencial e ausência de erros/retries.

### Evidências e premissas

1. Você informou 247 tokens/s e TTFT de aproximadamente 0,61 s para o 8B, e
   226 tokens/s e TTFT de aproximadamente 0,66 s para o 14B. São medições suas
   de outro teste; prompts e ferramentas do Loop6 podem ter latências diferentes.
2. O registro local completo do 8B com oito palavras contém **118 turnos**:
   18, 26, 12, 10, 14, 11, 16 e 11. Todos encerraram com `submitted`.
   São **14,75 chamadas por palavra**, com 365.425 tokens de entrada somados.
3. Esse registro gerou 308.973 tokens de saída com raciocínio. Não usamos esse
   volume como previsão sem thinking: o caminho escolhido pelo modelo também
   pode mudar quando o raciocínio é desligado.
4. Para planejamento, assumimos aproximadamente 15–25 chamadas por palavra,
   50–150 tokens de saída por chamada e um orçamento efetivo de cerca de 1–3 s
   por chamada, incluindo geração, entrada, transporte e processamento. São
   hipóteses, não valores medidos na integração. Variações e inicialização local
   completam a margem das faixas abaixo.
5. Não há registro completo equivalente do 14B neste projeto que permita medir
   sua quantidade de turnos. Sua faixa é uma extrapolação com margem maior;
   ele pode terminar antes do 8B se precisar de menos chamadas.

A conta conceitual é:

```text
tempo do lote = inicialização local
             + soma dos tempos das chamadas e ferramentas
             + avaliação
             + eventuais esperas e novas tentativas

tempo por chamada ≈ TTFT do prompt real + tokens de saída / velocidade
```

TTFT já inclui a espera até o primeiro token; não some novamente um tempo de
prefill separado se ele já estiver incluído na sua medição.

### Faixa prática para reservar tempo

| Execução | Previsão sem retries | Valor central de planejamento |
| --- | --- | --- |
| Qwen3 8B — 8 palavras | **3–8 minutos** | cerca de 5 minutos |
| Qwen3 14B — 8 palavras | **4–10 minutos** | cerca de 6 minutos |
| Dois modelos, um após o outro | **7–18 minutos** | cerca de 11 minutos |

Reserve **20–30 minutos** para os dois lotes se quiser margem operacional.
Isso não é um limite garantido: retries, cold start, rede, prompts mais pesados
ou tentativas adicionais por palavra podem ultrapassá-lo. O limite de 40 turnos
é por tentativa; há novas tentativas de palavras e de chamadas no código.

O preparo Pixi e os testes preliminares de uma palavra ficam fora dessas
faixas. Em ambiente já instalado, reserve segundos a poucos minutos para a
sincronização; numa instalação inicial, reserve provisoriamente 5–20 minutos,
podendo levar mais conforme downloads e disponibilidade dos pacotes. Essas
faixas de preparo também não foram medidas nesta sessão.

O melhor refinamento virá do primeiro lote Fireworks com o cronômetro da seção
8. Uma única palavra serve como diagnóstico, mas pode não representar as demais.

Registro usado como referência de turnos:
`qwen14/execucoes/20261220_093052_825116_qwen3_8b_ctx16384_8palavras/runs/react/loop6/qwen3_8b_loop6/dev_responses.jsonl`.
