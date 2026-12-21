# Validacao da V2.2

Data: 2026-12-21. API externa: zero chamadas.

- 40 testes aprovados em `tests/test_V22Fireworks.py`: elegibilidade mecanica, copias transacionais, intervalos, origem, fases de sincope, adiamento explicito, preservacao do estado, descricoes factuais, retries, interrupcao, HTTP 412, relatorios e isolamento.
- Auditoria do controlador com a primeira e a ultima candidata liberadas: 8/8 concluidas e 7/8 formas finais corretas em ambos os cenarios. Bonitate e pugnos corretas, em 18 e 19 chamadas. Peccatos permanece incorreta.
- Nove etimos externos ao conjunto dev verificaram apenas conclusao e limite de turnos. Nao foi medida sua precisao fonetica.
- Os 22 arquivos de referencia da V2.1 foram preservados. Motor, ferramentas, catalogo e avaliador da V2.2 sao identicos aos da copia V2.1.
- Amostragem, limite padrao e IDs dos modelos preservados. Ambiente Pixi nao foi instalado nem atualizado.

O teste de adiamento demonstra que uma ordem alternativa pode ser solicitada e fica marcada como hipotese para revisao. A verificacao estrutural da solicitacao nao certifica a justificativa linguistica. As oito palavras de calibracao nao constituem validacao independente.

Os ResourceWarning do catalogo e do avaliador sao herdados do codigo preservado e nao causaram falhas nos testes.
