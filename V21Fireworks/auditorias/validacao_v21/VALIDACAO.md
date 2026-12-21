# Validacao da implementacao

Data: 2026-12-21. Nenhuma chamada a API externa.

- `rtk python -B tests/test_V21Fireworks.py`: **27 testes aprovados**. Verificam isolamento das previas, invalidacao do cache, atualizacoes internas, correspondencia previa/aplicacao, feedback de recuperacao, limite de turnos, retries, interrupcao, falha fatal 412, relatorios e integridade da V2.
- `rtk python -B V21Fireworks/auditar.py --saida V21Fireworks/auditorias/validacao_v21`: **8/8 formas finais** com o motor deterministico e a primeira leitura latina. Resultado preservado da V2 nas oito palavras de calibracao; nao e medicao do Qwen nem validacao independente.
- `rtk python -B executar_V21Fireworks.py --help`: interface validada sem executar corrida.
- Fontes do motor, ferramentas e catalogo da copia verificadas byte a byte contra a V2. Integridade das fontes V2 registrada em `resultado.json`.

O teste integrado com transporte simulado escolhe a primeira regra elegivel: bonitate terminou em 18 turnos e pugnos em 19, com 24 avancos automaticos de periodo no total e nenhuma acao invalida. Acertou uma das duas formas finais. Esse teste verifica o funcionamento do controle e nao estima ganho de qualidade ou tempo dos modelos.

Os avisos ResourceWarning de arquivos abertos no catalogo e no avaliador sao herdados do codigo copiado; nao causaram falhas nos testes. O motor e o avaliador foram preservados.

Nao foi executado `--preparar`, nem alterado o ambiente Pixi compartilhado. O proximo passo e um piloto real autorizado pelo usuario, com os mesmos etimos, thinking e limite de 40 turnos da V2.
