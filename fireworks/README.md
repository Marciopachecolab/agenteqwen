# Loop6 com Fireworks

A [variante controlada v1](controlado_v1/GUIA.md) adiciona períodos fixos,
anticiclos, critérios de encerramento e telemetria de todas as tentativas.
Seu lançador é `executar_qwen_fireworks_controlado.py` e seus resultados ficam
em `fireworks/controlado_v1/execucoes`. O guia também explica scale-to-zero.

Consulte o [guia completo de execução no PowerShell](GUIA_EXECUCAO.md) para
preparar Pixi, definir a chave, executar os dois lotes e localizar resultados.
O guia inclui a previsão de tempo com thinking desligado e suas premissas.

O lançador exclusivo é `executar_qwen_fireworks.py`, na raiz do repositório.
Usa o projeto `qwen14/projeto_093a6d8` sem modificar seus arquivos e sem iniciar Ollama.
O adaptador `fireworks/executar_loop.py` cadastra o provedor apenas em memória.

No PowerShell, a partir da raiz, defina `FIREWORKS_API_KEY` no ambiente da sessão.
A chave é enviada ao processo filho e não é gravada nos resultados.

```powershell
$env:FIREWORKS_API_KEY = "SUA_CHAVE"
rtk python executar_qwen_fireworks.py --preparar
rtk python executar_qwen_fireworks.py
```

Sem argumentos, o menu solicita modelo e quantidade de palavras. Thinking vem
desligado por padrão e pode ser ativado com `--thinking ligado`.

```powershell
rtk python executar_qwen_fireworks.py --modelo qwen3:8b --palavras 1
rtk python executar_qwen_fireworks.py --modelo qwen3:14b --palavras 1 --thinking ligado
```

Deployments configurados:

| Modelo | Deployment |
| --- | --- |
| qwen3:8b | accounts/marciopacheco-rz5eb4/deployments/qwen3-8b-h200 |
| qwen3:14b | accounts/marciopacheco-rz5eb4/deployments/qwen3-14b |

Cada chamada ao lançador cria uma pasta em `fireworks/execucoes/`, com data,
modelo, thinking e quantidade no nome. Contém `config.json`, `execucao.json`,
o subconjunto das primeiras palavras de `dev.json` e `runs/react/loop6/` com
respostas, previsões, avaliações, tabelas e relatórios do Loop6.
O relatório de escolha de regras é exibido no terminal.

O lançador não define a janela de tokens: ela pertence ao deployment. A opção
`context: rebuilt` da configuração preserva a reconstrução de estado do Loop6.
O limite original de 40 turnos é preservado. Uma execução interrompida mantém
os arquivos já gravados; iniciar novamente o lançador cria outra execução.

`--preparar` instala o ambiente fixado pelo Pixi e não exige chave nem chama a
API. As execuções normais fazem inferências pagas. O lançador não cria, exclui
ou altera deployments e não muda suas políticas de escala.
