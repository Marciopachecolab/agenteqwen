# V2.2Fireworks: recall, repeticoes e historico

Analise somente leitura das fontes. Dados coletados em 21/12/2026. Foram consideradas 12 corridas do arquivo fornecido: seis pilotos de duas palavras e seis corridas de oito palavras. Relatorios all/completed da mesma corrida nao sao repeticoes.

Recall exato = proporcao das etapas da referencia reconhecidas apos a normalizacao do avaliador. O agregado e a media por palavra; as medias abaixo sao entre corridas do mesmo conjunto. Faixas sao observadas, nao intervalos de confianca.

## Oito palavras

| Configuracao | Repeticoes | Menor | Media | Maior | Formas finais |
|---|---:|---:|---:|---:|---:|
| 14B · desligado | 2 | 57.6% | 57.6% | 57.6% | 14/16 |
| 8B · ligado | 1 | 55.4% | 55.4% | 55.4% | 7/8 |
| 14B · ligado | 1 | 51.4% | 51.4% | 51.4% | 6/8 |
| 8B · desligado | 2 | 43.0% | 43.0% | 43.0% | 10/16 |

## Pilotos: bonitate e pugnos

| Configuracao | Repeticoes | Menor | Media | Maior | Formas finais |
|---|---:|---:|---:|---:|---:|
| 14B · ligado | 3 | 72.7% | 77.2% | 79.4% | 6/6 |
| 8B · ligado | 3 | 36.1% | 46.1% | 66.1% | 4/6 |

## Loop5 e historico: oito palavras

| Configuracao | Repeticoes | Menor | Media | Maior |
|---|---:|---:|---:|---:|
| Loop5 · 8B | 3 | 1.3% | 1.8% | 2.6% |
| Loop5 · GPT-5 | 1 | 44.4% | 44.4% | 44.4% |
| Loop6 · 8B | 3 | 2.1% | 4.3% | 6.9% |
| Loop6 · GPT-5 | 1 | 38.6% | 38.6% | 38.6% |
| FW Loop6 · 14B · ligado | 1 | 1.1% | 1.1% | 1.1% |
| FW Loop6 · 8B · ligado | 1 | 4.5% | 4.5% | 4.5% |
| V2 · 14B · desligado | 1 | 33.6% | 33.6% | 33.6% |
| V2 · 14B · ligado | 1 | 27.9% | 27.9% | 27.9% |
| V2 · 8B · desligado | 1 | 10.9% | 10.9% | 10.9% |
| V2 · 8B · ligado | 1 | 40.3% | 40.3% | 40.3% |
| V2.1 · 14B · desligado | 1 | 51.6% | 51.6% | 51.6% |
| V2.1 · 14B · ligado | 1 | 58.4% | 58.4% | 58.4% |
| V2.1 · 8B · desligado | 3 | 40.0% | 43.5% | 49.1% |
| V2.1 · 8B · ligado | 1 | 56.5% | 56.5% | 56.5% |
| V2.2 · 14B · desligado | 2 | 57.6% | 57.6% | 57.6% |
| V2.2 · 14B · ligado | 1 | 51.4% | 51.4% | 51.4% |
| V2.2 · 8B · desligado | 2 | 43.0% | 43.0% | 43.0% |
| V2.2 · 8B · ligado | 1 | 55.4% | 55.4% | 55.4% |

## Interpretacao

- Nas oito palavras, o melhor recall atual foi 14B sem thinking: 57,6%, com 7/8 finais nas duas repeticoes. Nao e uma conclusao geral de superioridade.
- No piloto, 14B com thinking foi mais estavel: 72,7 a 79,4%, contra 36,1 a 66,1% no 8B. Tres repeticoes com duas palavras nao substituem repeticoes do conjunto completo.
- Ha somente uma corrida de oito palavras com thinking para cada tamanho. Minimo=media=maximo nesses casos nao demonstra repetibilidade.
- V2.2 nao melhorou todos os resultados V2.1: 14B ligado caiu de 58,4 para 51,4%; 8B ligado de 56,5 para 55,4%. Essas comparacoes tem n=1.
- Oito palavras sem thinking repetiram o mesmo recall em cada modelo. Estabilidade nao equivale a correcao: 8B manteve erros em bonitate e na leitura de calidum.
- No 8B sem thinking, calidum foi lido como [kalidum] com quantidade/acento inadequados, terminou incorretamente e teve recall zero.
- Em bonitate, adiamento explicito de syncope_pret apos sonorisation produziu finais incorretas em algumas corridas. A validacao do adiamento e estrutural, nao certifica sua justificativa linguistica.
- Em pugnos, a exclusao temporal de nasal_e_ouv e a abertura por we_ouv corrigiram a forma final, mas o recall ficou em 58,8% nas quatro configuracoes completas.
- Peccatos e meliorem continuam com baixo recall; acerto da forma final nao implica etapas corretas.
- O mesmo modelo pode variar porque temperature/top_p permitem amostragem, nao ha seed fixada, a leitura latina e a ordem das regras podem mudar e um desvio inicial se propaga.
- Thinking ligado e desligado tambem alteram temperature (0,6/0,7), top_p (0,95/0,8) e max_tokens (8192/2048). Nao se trata de um experimento que isola apenas thinking.
- Ha sobreposicao temporal comprovada de corridas no mesmo deployment, alem de retries 503 em algumas execucoes. Tempos nao formam um benchmark isolado; concorrencia afeta latencia e nao prova a causa das diferencas foneticas.
- Gabarito e avaliador locais e historicos tem hashes identicos. Motor, prompts, provedor e controle mudam: ganhos nao podem ser atribuidos apenas ao tamanho do modelo.
- Nao foi localizado resultado de Loop5 para 14B. Os registros encontrados sao Qwen3 8B (tres repeticoes) e GPT-5 (uma).
- As oito palavras participaram dos ajustes; os resultados nao constituem validacao independente.

## Fontes e visuais

- [Historico de Sara](https://github.com/sara-graca/agregation-agent/blob/main/runs/comparison_dev.md)
- [Loop5 Qwen3 8B](https://github.com/sara-graca/agregation-agent/tree/main/runs/react/loop5/qwen8b_agent-period-apply)
- [Loop5 GPT-5](https://github.com/sara-graca/agregation-agent/tree/main/runs/react/loop5/gpt5_agent-period-apply)
- Dados agregados e rastreabilidade: [analise.json](analise.json) e [remote-summaries.json](remote-summaries.json).
- Comparativo interativo: [recall-comparativo.html](recall-comparativo.html).
- Recall e acerto por palavra: [recall-por-palavra.html](recall-por-palavra.html).

Nenhuma chamada de inferencia foi realizada. Nenhum codigo ou resultado original foi alterado por esta analise.
