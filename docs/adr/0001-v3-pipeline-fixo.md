# ADR 0001: a V3 mantém o pipeline fixo por século

- Data: 2026-12-19
- Estado: aceito (decisões D-6 e D-7 da rodada de 19/12)

## Contexto

O objetivo original do projeto é um agente autônomo: pensar, agir, observar, com estado e vários turnos até concluir ou atingir `max_steps`. A V3 não é esse agente. Para cada século, o classificador escolhe as regras, o WRITER aplica uma regra de cada vez e `check_v3.check_step` aceita ou recusa a forma.

A execução dev `runs/agent/qwen8b_boost_v3_writer/20261219T033304791877Z_cc75a685` (8 palavras × 3 repetições, 1.143 chamadas) mostrou que o gargalo é o WRITER: 444 de 812 chamadas (55%) devolveram a forma sem mudança, e nenhuma forma final saiu certa. O pipeline em si não perdeu nenhum século, e só 3 chamadas foram truncadas.

## Decisão

1. **D-7: a V3 fica com o pipeline fixo.** O laço autônomo (o modelo escolhe a próxima ação e decide quando parar) será uma V4 separada. A V4 só começa depois de a V3 ser congelada e comparada com a V2 no mesmo split.
2. **D-6: as regras com contexto continuam com verificação por regra.** `check._rule_stages` junta contexto e alvo. Não foi criada uma verificação genérica. Medição em cc75a685: 26 regras com contexto, 11 etapas aceitas por elas, 0 erradas.

## Motivos

- Mudar a arquitetura e o WRITER ao mesmo tempo impede saber qual das duas mudanças explica o resultado.
- Um laço autônomo exige que o modelo de 8B escolha ações e decida quando parar. Em cc75a685, ele ainda não escreve com segurança uma única mudança pedida.
- As verificações por regra não aceitaram nenhuma etapa errada nas regras com contexto. Uma verificação genérica só seria útil se aparecessem erros.

## Consequências

- O WRITER continua a ser o alvo das correções da V3 (D-8: edições por posição, commit 11244f0).
- A V3 não pode ser apresentada como agente autônomo.
- O split test fica reservado até a V3 ser congelada. A comparação V3 × V2 vem antes de qualquer trabalho na V4.
- Se uma execução futura mostrar uma etapa errada aceita numa regra com contexto, reabrir D-6.
