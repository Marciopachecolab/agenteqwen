# Estado — para retomar sem a conversa

Atualizado em 2026-12-20, na revisão da Fase 2, após aprovação da Fase 1.

## Retomada atual — prevalece sobre o registro histórico abaixo

- **Fase 1 aprovada pelo usuário; Fase 2 iniciada e interrompida para decisões
  de fonte.** Ler `revisao/REVISAO_FASE2_RETORNO.md` e a tabela
  `revisao/ALVOS_FASE2_RETORNO_20261220.md`. Não iniciar a Fase 3 nem o bloco B.
- Auditoria de contrato executada: sete bloqueios, exit 1; registro novo em
  `medicoes/auditoria_contrato_fase2_20261220T112929394560Z.json`. 24 palavras,
  347 formas, 23 finais, cinco formas excluídas por dúvida; 16 quantidades
  incertas em 13 palavras; validação 65/64, contaminação 41/52 com o registro
  posterior. As 13 sem marca ainda não são certificadas como limpas.
- Verificador novo: `python -X utf8 -B revisao/verificar_contrato_fase2.py`.
  Ele grava só auditoria nova, sem executar motor, validação ou modelo, e
  recusa alteração dos congelados. Não regenerar fichas para fazê-lo passar.
- Congelamento e métrica histórica: 22 testes passaram. Não foram alterados
  motor, alvos, metas, curadorias, avaliador ou hashes. Sem nova medição de
  acertos; não executado pytest metas, que poderia avaliar validação.
- Pendências de fonte: AMATUM final (pp. 115–116); cinco formas de MANDUCARE
  (pp. 107–108) e CIVITATEM (pp. 184–185); quantidades desconhecidas;
  alcance da escrita sem timbre (SACRAMENTUM pp. 21–22, SAPIATIS pp. 160–161);
  quatro alvos de validação marcados como refeitos por analogia. Perguntas no relatório.

- **Publicação concluída:** repositório
  https://github.com/Marciopachecolab/hibrido_leonard, visibilidade PRIVATE
  confirmada pela API. Primeiro envio de main concluído; SHA local e remoto
  conferidos iguais: 230490916b9d1d7edad4e0122664ea5717625ae1. O Git interno
  acompanha origin/main. Esta atualização documental registra o envio já
  confirmado e também será publicada. Naquela publicação, nenhuma fase nova havia sido iniciada.
  As recusas descritas abaixo são histórico anterior ao desbloqueio.

- Histórico da tentativa anterior após o usuário concluir o login: autenticação
  válida como Marciopachecolab na sessão Windows do usuário (fora do sandbox).
  A conta isolada ainda acusa token inválido; usar a sessão autorizada para
  operações GitHub. A criação privada foi recusada por falta de permissão do
  token: GraphQL createRepository recusado e REST POST user/repos HTTP 403.
  Naquela tentativa, repositório não criado e nenhum push realizado. Foi solicitado ao usuário criar
  o repositório privado vazio ou conceder ao token permissão de criação. Para
  o envio, o token também precisa de escrita de conteúdo no destino exato.
  Evidências: `revisao/PUBLICACAO_GITHUB.md`. Não há nova fase fonética autorizada.

- Complemento documental solicitado: `DEFINICOES_DOS_AGENTES.md` descreve os
  componentes atuais, o híbrido previsto, o Loop 6 e as famílias do GitHub,
  com entradas, saídas, encerramento, ferramentas e resultados. Só Markdown
  alterado. O gh foi consultado novamente: conta Marciopachecolab configurada,
  porém token inválido naquela tentativa; o desbloqueio posterior está registrado acima.

- Pedido adicional após a Fase 1: atualizar a documentação para leitor não
  linguista, comparar modelos e publicar em GitHub privado. Essa autorização
  não inicia a revisão fonética da Fase 2 nem o bloco B. Guia principal:
  `GUIA_RESULTADOS_E_DESEMPENHO.md`; fontes e comandos em
  `revisao/EVIDENCIAS_DOCUMENTACAO_20261220.md`. Consultados apenas resultados
  históricos para qualidade; nova medição executada somente de tempo do código.
- Publicação autorizada: `Marciopachecolab/hibrido_leonard`, privado. Sem remoto
  original; criação pelo gh inicialmente bloqueada por HTTP 401. Autenticação
  solicitada ao usuário; situação posterior confirmada na atualização acima.

- Fases 0 e 1 aprovadas pelo usuário nesta conversa. Fase 2 em revisão;
  aguarda esclarecimentos do relatório. Não iniciar o bloco B nem a Fase 3.
- Pasta e Git interno preexistentes foram preservados. Nenhum `git init` novo,
  alteração de motor, ficha, alvo, catálogo ou medição fonética nesta fase.
- Verificador: somente `status` e `log` no repositório principal; sem atualização
  opcional do índice. `safe.directory` passado por chamada, para o caminho exato,
  sem escrever configuração. Manifesto original preservado (755 arquivos, 0 links).
- Proteção e congelamento: 16 testes passaram, 1 pulado por falta de privilégio
  de symlink. Os sete arquivos congelados permanecem iguais aos hashes registrados.
  Temporários dos testes ficam em `protecao/temporarios/`, ignorados pelo Git interno.
- Ambiente confirmado: venv Python 3.13.5; numpy 2.5.5, scipy 1.18.0,
  pycollatinus 0.1.6, pytest 8.3.4. Pixi `run --as-is` falhou; não reparar nem instalar.
- Escolhas atuais: seguir Léonard em divergências com a banca; e/o finais átonos
  sem marca de timbre. Esta última diverge da D-4 histórica: implementação e alvos
  não foram alterados. Resolver a abrangência na revisão da Fase 2, com fonte.
- Metas do pedido atual: 20/24 finais, 80% intermediárias e 60% validação.
  A meta histórica 19/23 não foi adotada nesta retomada. AMATUM e exclusões de
  intermediárias exigem revisão; relatar também taxa bruta e etapas a mais.
- Medição em memória na Fase 0: original 1/23, 35/320 (10,9% bruto), 266 etapas
  a mais; existente 2/23, 67/320 (20,9% bruto), 231 a mais. São resultados sob os
  alvos históricos, não confirmação de que esses alvos estão corretos.
- Validação já medida historicamente: não repetir nem abrir erros individuais.
  Dev e test continuam reservados conforme o pedido. Leituras incidentais de
  exemplos na skill/índice não autorizam usá-los na construção.
- Próximo passo proposto: Fase 2 de revisão das fichas, metas, notação e
  contaminação; nenhuma nova medição da validação sem decisão explícita.
- Evidências desta fase: `medicoes/fase1_retomada_protecao_*.json`; D-16.

Para conferir a proteção, use o venv e rode `python -X utf8 -B protecao/integridade.py verificar`.
Para repetir testes, use o comando do README com um nome novo de diretório temporário.

## Registro histórico anterior à retomada

O restante preserva as decisões e instruções anteriores para auditoria. Não
representa autorização atual de execução, mudança de alvo ou redução de meta.
Último bloco histórico: **A**, lotes 1–4, commit `524482a`.

## Onde estamos

| Fase | Situação |
|---|---|
| 0 Reconhecimento | aprovada |
| 1 Proteção e esqueleto | aprovada |
| 2 Testes antes do motor | concluída (D-13): arquivos congelados em `fichas/validacao.sha256`; validação medida uma vez (só totais) |
| 3 Base do motor | aceita pelo usuário (D-14) |
| 4 Catálogo em lotes | em curso (D-15): blocos A = lotes 1–4, B = 5–7, C = 8–11, D = 12–15, E = 16–18; parada e relatório no fim de cada bloco. Bloco A (lotes 1–4) feito; espera aprovação para o bloco B |
| 5–8 | não iniciadas |

## Regras que não podem ser esquecidas

- Escrever só dentro de `C:\desenvolvimento\agenteqwen\hibrido_leonard\`.
- No repositório principal, só `git status`, `log`, `diff` e `show`.
- `dev` serve só para medir, na Fase 6. `test.json` nunca é aberto.
- Não ler a derivação de INGENIUM (cap. 13, seção 3). Lista completa de contaminações em `DECISOES.md` D-8.
- Python: `python -X utf8 -B` (venv `C:\Users\marci\Desktop\venv`).
- Antes de cada commit interno, `git -C hibrido_leonard rev-parse --show-toplevel` deve devolver esta pasta.

## Como retomar

1. `python -X utf8 -B protecao/integridade.py verificar`: precisa responder `OK`. Se acusar mudança, pare e mostre ao usuário; não conserte.
2. `python -X utf8 -B -m pytest tests -q -p no:cacheprovider`: esperado 238 passam e 1 pulado (`test_congelamento.py` falha se um arquivo congelado mudar) (symlink sem privilégio no Windows).
   `python -X utf8 -B -m pytest metas -q -p no:cacheprovider -k "not validacao"`: até a Fase 5, só assim (a meta da validação mediria a validação). As 2 metas falham (2/23; 0,172).
3. Leia `DECISOES.md` e o prompt da tarefa (fases 2–8).

## Fase 4 — como continuar

- Plano: `revisao/plano_fase4.md`. Registro por lote: `DECISOES.md` D-15. Um commit por lote; verificador no fim de cada lote.
- Por regra: conferir o capítulo; teste antes, em `tests/test_fase4_loteN.py`, com exemplo positivo e negativo da skill (nunca dev, test ou validação); sem apoio na fonte, INCERTA e sem código; nunca ajustar para uma palavra.
- Medir o lote: `python -X utf8 -B medicoes/medir_construcao.py fase4_loteN`. Se perder acerto: parar e mostrar palavra, etapa, regra e fonte.
- Toda palavra que mudar em relação à cópia fiel vai em `motor/mudancas.json` (`python -X utf8 -B -m motor.comparacao`).
- Antes de cada bloco: procurar regras que dividem uma função e tratá-las juntas (regra 4).
- No fim de cada bloco: `python -X utf8 -B revisao/primeira_divergencia.py fim_bloco_X`.
- Validação lida = marcar em `fichas/contaminadas_fase4.json` (não mexer em `fichas/validacao.json`, congelado).
- Bloco B: trocar `kg_preconson`, `kl_gl_interv` e `kr_gr_yr` no mesmo commit; glide por dentro dos segmentos antes do lote 7, em commit separado (as formas escritas não podem mudar).

## Congelamento (D-13)

`fichas/validacao.sha256` guarda o hash de `fichas/validacao.json`, `fichas/latim.json`, `avaliacao.py`, `motor/notacao.py` e das três curadorias. Mudar qualquer um deles exige motivo, registro em `DECISOES.md` e as duas medições (antes e depois). A validação **já foi medida** (`medicoes/validacao_unica_20261220T091435Z.json`); `medicoes/medir_validacao.py` recusa medir de novo.

## Arquivos da Fase 2

- `motor/notacao.py`: conversões gerais skill → projeto e API → projeto; variantes de parênteses.
- `fichas/curadoria.json` + `fichas/gerar_construcao.py` → `fichas/construcao.json` (24 palavras, 347 formas; 5 fora da medida, D-12).
- `fichas/negativos.json` (13 casos com fonte).
- `fichas/curadoria_validacao.json` + `fichas/gerar_validacao.py` → `fichas/validacao.json` (65 fichas, 64 medidas, CALUMNIAM fora; páginas em `fichas/fontes_wiktionnaire/` e `fichas/fontes_tlfi/`). **Não congelada.**
- `fichas/curadoria_latim.json` + `fichas/gerar_latim.py` → `fichas/latim.json` (89 formas latinas de entrada; fontes em `fichas/fontes_latim/`; D-12). Para baixar de novo: `python -X utf8 -B -I fichas/gerar_latim.py --baixar <app.js do gaffiot.fr>`; sem `--baixar`, usa só as fontes salvas.
- `avaliacao.py`: métrica (D-11). `metas/test_metas.py`: metas.
- `medicoes/linha_de_base.py` → `medicoes/linha_de_base_20261220T080232Z.json` (motor do Loop 6, só 24 + negativos).
- `medicoes/linha_de_base_latim.py` → `medicoes/linha_de_base_latim_20261220T085902Z.json` e `..._20261220T091300Z.json` (esta com `forma_motor`, INCERTO = breve).
- `medicoes/medir_validacao.py` → `medicoes/validacao_unica_20261220T091435Z.json` (só totais).
- `revisao/gerar_tabela.py` → `revisao/tabela_fase2.md`; `revisao/gerar_tabela_latim.py` → `revisao/tabela_latim.md` (duvidosos primeiro).

## Arquivos da Fase 3

- `motor/rules.csv` (cópia do catálogo do Loop 6), `motor/regras.py` (cópia do motor com C1–C4), `motor/derivacao.py::derivar(id)` (forma, forma_bruta, rastro, prefixo, notas), `motor/escritor.py` (D-5).
- `fichas/prefixos.json`: marca de prefixo com fonte (C2).
- `medicoes/referencia_copia_fiel.json` + `motor/comparacao.py` + `motor/mudancas.json` + `tests/test_equivalencia.py`: toda mudança em relação à cópia fiel precisa estar declarada. `python -X utf8 -B -m motor.comparacao`.
- `medicoes/medir_construcao.py <rótulo> [anterior]`: 24 palavras e negativos, ganhos e perdas. Última: `medicoes/construcao_escritor_d5_20261220T093244Z.json`.
- `revisao/gerar_plano_fase4.py` → `revisao/plano_fase4.md`.

## Pendências

- **Fase 2:** concluída. CIVITATEM (ə) e MANDUCARE (3 formas) seguem fora da medida até o usuário conferir o livro.
- **Fase 3:** concluída (D-14). Pendentes para o usuário: PROBAM, β > Ø (cap. 8) × β > v (cap. 3, p. 35); confirmar a escolha da C2 (sem marca, regra geral); glide marcado dentro dos segmentos ficou adiado (D-14, Escritor).
- **Fase 4:**
  - marcar como contaminada toda palavra da validação cuja derivação for lida (D-12);
  - trocar o exemplo `mansione` de `amuis_n_s` (D-8);
  - justificar pela fonte cada regra equivalente às correções a–f (D-9);
  - ordem incerta entre `boulev_voc_u_final` e `assib_ka`;
  - data e ordem de `velar_l` (IIIᵉ s.) diante da simplificação de ll e da queda de -o (VIIᵉ s.): CASTELLOS e AUCELLOS sem ł diante de -s (C4);
  - não copiar a retirada do `̯` da V3 em `bartsch_1`, `diph_cond_e`, `diph_cond_o`, `diph_fr_o` (feita olhando o dev).
- **Fase 6:** relatar o `dev` nas notações da skill e do projeto, com conversão geral.
