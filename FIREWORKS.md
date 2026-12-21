# Fireworks: variantes e avaliacao

Os lancadores e motores historicos ficam separados para permitir comparacoes.

| Variante | Lancador | Guia |
| --- | --- | --- |
| V2 | `executar_V2fireworks.py` | [V2fireworks/README.md](V2fireworks/README.md) |
| V2.1 | `executar_V21Fireworks.py` | [V21Fireworks/README.md](V21Fireworks/README.md) |
| V2.2 | `executar_V22Fireworks.py` | [V22Fireworks/README.md](V22Fireworks/README.md) |

A V2.2 adiciona controle por intervalos, verificacao de origem, adiamentos explicitos
para revisao e descricoes das mudancas observadas no motor. A compatibilidade com
as fontes anteriores e verificada por hashes; os resultados brutos de cada corrida
permanecem locais.

Preparacao, com Pixi no PATH:

```powershell
rtk python executar_V22Fireworks.py --preparar
```

Se o ambiente existente ja funciona, nao e necessario prepara-lo novamente.
Defina `FIREWORKS_API_KEY` na sessao e execute, por exemplo:

```powershell
rtk python executar_V22Fireworks.py --modelo qwen3:14b --etimos bonitate pugnos --thinking ligado --max-turnos 40
```

O manifesto compartilhado esta em `qwen14/projeto_093a6d8/pixi.toml`. A copia local
preserva a procedencia do projeto de [Sara](https://github.com/sara-graca/agregation-agent).

Testes offline da variante atual, sem chamadas a API:

```powershell
rtk python -B tests/test_V22Fireworks.py
rtk python -B V22Fireworks/auditar.py
```

Foram aprovados 40 testes. Os resultados simulados nao substituem testes dos modelos.
Os detalhes e limitacoes estao no guia de cada variante.

O [relatorio comparativo](work/analise-v22/RELATORIO.md) distingue pilotos de duas
palavras, corridas completas de oito palavras e resultados historicos do Loop5.
As fontes agregadas e os comparativos interativos estao na mesma pasta. As
referencias historicas foram lidas do GitHub; nenhuma inferencia paga foi executada
para produzir a analise.

Os manifestos de preservacao das fontes V2/V2.1 acompanham as variantes. O manifesto
antigo de corridas brutas (`fireworks/controlado_v1`) permanece local com os dados
a que se refere; nao e necessario para executar ou auditar o motor V2.2.
