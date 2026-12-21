# Decisões do hibrido_leonard

Cada decisão traz data, motivo e fonte. Corrigir um alvo exige página, justificativa e registro aqui.

## D-21 — Fase 1 aprovada; revisão da Fase 2 interrompida (2026-12-20)

O usuário aprovou a Fase 1, autorizando iniciar a Fase 2 adaptada à pasta
existente. A auditoria identificou sete divergências sem alterar congelados:
23 finais disponíveis e teste 19/23, cinco formas excluídas por dúvida,
denominador histórico reduzido, 16 quantidades incertas em 13 palavras escritas
como breves na entrada, marcas de contaminação separadas (41/52 com overlay)
e quatro alvos modernos de palavras marcadas como refeitas por analogia.

Criado revisao/verificar_contrato_fase2.py, que não executa motores ou modelos,
nem abre datasets dev/test. Só apresenta totais da validação e grava uma
auditoria nova com os hashes dos sete congelados. A primeira execução retornou
1 pelos sete motivos registrados em medicoes/auditoria_contrato_fase2_20261220T112929394560Z.json.
Os testes de congelamento e da métrica histórica passaram (22). Isso não
aprova o denominador nem os alvos para o pedido atual.

Tabela de revisão: revisao/ALVOS_FASE2_RETORNO_20261220.md, com 24 finais
históricos (um INCERTO), 65 alvos de validação, cinco formas excluídas e
quantidades sem fonte. Nenhuma previsão ou erro individual da validação foi
aberto. Não foram repetidas avaliações de acertos.

Conferidos nesta rodada sete trechos trabalhados: SACRAMENTUM, MANDUCARE,
AMATUM, POTET, SAPIATIS, CIVITATEM e CONSILIUM. A leitura do cap. 13 parou
antes da seção 3. A reconferência das demais transcrições permanece pendente.

Aplicada a parada por dúvida que afeta várias palavras: decisões sobre
quantidade e notação, cinco transcrições suspeitas e resultados fonéticos
anteriores à analogia precisam da fonte. Nenhuma breve presumida ou correção
de alvo foi ratificada. Permanecem as metas 20/24, 80% e 60%, sem rebaixamento.
Perguntas e páginas em revisao/REVISAO_FASE2_RETORNO.md. Aguardar respostas,
continuar a Fase 2 e não iniciar a Fase 3 ou o bloco B.

## D-20 — Publicação privada confirmada (2026-12-20)

O usuário criou o repositório e ajustou o acesso. A API confirmou visibilidade
PRIVATE para Marciopachecolab/hibrido_leonard. Origin foi adicionado somente
ao Git interno; main foi enviado sem force e passou a acompanhar origin/main.
O primeiro SHA remoto foi conferido igual ao local:
230490916b9d1d7edad4e0122664ea5717625ae1.

As operações GitHub autenticadas usaram a sessão Windows do proprietário,
pois a conta isolada do sandbox não acessa a mesma credencial. O push usou
gh auth git-credential como helper por chamada; nenhuma configuração global
ou credencial foi copiada. Repositório principal permaneceu somente leitura.

README, ESTADO e registro de publicação atualizados para apontar ao destino
privado e distinguir os bloqueios históricos do envio concluído. A atualização
será commitada e enviada, seguida de nova conferência de SHA e visibilidade.
Não há autorização implícita para avançar fases ou executar modelos.

## D-19 — Publicação bloqueada por permissão do token (2026-12-20)

Após o usuário informar que concluiu o login, a sessão Windows do proprietário
confirmou autenticação válida como Marciopachecolab. A sessão isolada do sandbox
continua sem acesso válido à credencial. Nenhuma credencial foi copiada ou
gravada pelo agente.

Tentativas no destino privado já autorizado: gh repo create recusado por
GraphQL (createRepository); POST user/repos recusado com HTTP 403, Resource
not accessible by personal access token. Não foi criado repositório, configurado
remoto ou realizado push. O bloqueio atual é de permissão, não de login.

Para continuar, o usuário pode criar hibrido_leonard privado e vazio na conta
Marciopachecolab ou autorizar a criação nas permissões do token. O envio exige
permissão Contents de escrita no repositório exato. A documentação do GitHub
lista Administration de escrita ou Repository creation de escrita para criar.
Não foram ampliadas permissões, alterada visibilidade ou usado outro destino.

Proteção antes das tentativas: 755 arquivos e 0 links iguais, branch/HEAD/stash
iguais. A atualização desta parada modifica somente Markdown dentro da pasta
autorizada. Ver `revisao/PUBLICACAO_GITHUB.md` para comandos e saídas essenciais.

## D-18 — Definições dos agentes e suas responsabilidades (2026-12-20)

O usuário pediu complementar os documentos com a definição dos agentes no
estado atual, no Loop 6 local e nos modelos publicados, incluindo só código,
depois commitar e publicar no destino privado já autorizado. Criado
`DEFINICOES_DOS_AGENTES.md`, com links no README e no guia. Apenas Markdown
alterado; nenhuma nova avaliação ou chamada de modelo.

A definição distingue modelo, agente, ferramenta, motor e avaliador. O híbrido
atual não consulta modelo; o Loop 6 entrega ao modelo a escolha de ações e o
pedido de encerramento, mas usa código para escrever. As responsabilidades
futuras são apresentadas como requisitos, sem atribuí-las à interface atual.

Conferidos src/agent.py e configurações originais: Loop 4 usa escrita consultada
ao modelo; Loop 5 passa a aplicar regras por código; Loop 6 reconstrói contexto.
A configuração histórica Qwen14b Loop 3 continha search_rules/get_rule, ausentes
do catálogo atual conferido. O documento não equipara configurações de nomes
parecidos nem atribui ao Loop 6 resultados publicados de outros loops.

Correção documental do README: página da fonte é objetivo, ainda não campo
por passo. Resultados mantidos com seus conjuntos e ressalvas originais.

Proteção inicial: 755 arquivos e 0 links iguais, branch/HEAD/stash iguais.
Publicação: gh auth status retornou conta Marciopachecolab com token inválido.
Não declarar publicação concluída até autenticação e comprovação remota.

## D-17 — Documentação para uso e comparação de desempenho (2026-12-20)

Pedido adicional do usuário após a Fase 1: aplicar create-docs e a skill de
Léonard, explicar o sistema em linguagem simples e formal, comparar o estado
atual com Loop 6, modelos do GitHub, execução local e Colab, depois commitar
e publicar. Destino explicitamente autorizado: Marciopachecolab/hibrido_leonard,
privado. A implementação fonética permanece sem alteração.

Documentos: `GUIA_RESULTADOS_E_DESEMPENHO.md` e
`revisao/EVIDENCIAS_DOCUMENTACAO_20261220.md`; README atualizado como entrada.
Não usar o pedido documental para avançar fases, baixar modelos ou medir dev.

O GitHub de referência é sara-graca/agregation-agent, commit 093a6d8 completo
identificado nas evidências. A tabela publicada não contém Loop 6. Resultados
de outros loops não foram atribuídos ao Loop 6 nem usados para prever o 14b
no Colab. Os resultados históricos locais de qualidade são separados das
fichas de Léonard e do benchmark de tempo do motor atual.

Nova medição permitida pelo pedido de desempenho: dez lotes sequenciais das
24 palavras de construção, sem avaliador, modelo ou escrita de resultados
fonéticos. Mediana 0,027299 s/lote, 1,1375 ms/palavra. O comando e suas limitações
ficam nas evidências; o tempo não representa execução no Colab ou avaliação.

Não há resultado de qualidade projetável para a futura participação do modelo.
O guia explica requisitos, entradas, saídas, falhas, casos incertos e metas,
sem apresentar o motor como já terminado. Os registros de fonte com exemplos
reservados continuam excluídos da construção de regras.

## D-16 — Retomada: Fase 1 adaptada (2026-12-20)

Autorização atual: usuário aprovou a Fase 0 e a proposta de revisar a proteção
e o esqueleto existentes, preservando o trabalho histórico. A pasta já continha
um Git interno e implementação até o bloco A da Fase 4; não foi recriada.

- Mantida a D-0: este sistema é separado da V3 e da V4; o ADR 0001 não foi alterado.
- Mantido o manifesto original, sem regenerar ou aceitar uma nova linha de base.
  Conferência inicial: 755 arquivos, 0 links, 0 diferenças. O verificador completo
  passou após o ajuste: arquivos, links, branch, HEAD e stash iguais.
- `git_state` passou a usar apenas `status` e `log`: cabeçalho de branch,
  HEAD e entradas do reflog de `refs/stash`. Continua falhando se esses valores
  divergirem do manifesto. `GIT_OPTIONAL_LOCKS=0` impede atualização opcional do índice.
- A conta de sandbox difere do proprietário da pasta; Git recusou a consulta.
  Usa-se `-c safe.directory=<raiz exata>` somente no processo, sem configurar
  Windows nem gravar configuração Git local/global. Diagnósticos não UTF-8
  são exibidos com escapes; erro Git continua sendo falha, nunca aprovação.
- Testes executados em repositórios temporários dentro desta pasta. Novos testes
  exigem os comandos permitidos e falha explícita para diagnóstico não UTF-8.
  Resultado final: 16 passaram, 1 pulado (symlink sem privilégio). Inclui os dois
  testes dos sete arquivos congelados. Não foi executada a suíte fonética completa.
- README e ESTADO distinguem o histórico da retomada. Motor, alvos, curadorias,
  arquivos congelados e medições históricas não foram alterados.

**Escolhas atuais confirmadas:** Léonard prevalece sobre a banca; e/o finais
átonos sem marca de timbre. A segunda escolha diverge da D-4 histórica por
origem: não foi convertida automaticamente em alteração de regras ou alvos.
Sua abrangência será apresentada com as páginas na Fase 2.

**Metas e avaliação pendentes:** o pedido atual mantém 20/24 finais, 80%
intermediárias e 60% na validação. A D-6 histórica usa 19/23; a D-11 exclui
perdas resumidas do denominador principal. Essas decisões devem ser revistas,
sem enfraquecer os alvos. A validação já foi medida historicamente e permanece
reservada; esta fase não a mede novamente nem abre erros individuais.

**Parada:** aguardar `aprovado fase 1`. A próxima fase proposta é revisar as
fichas, metas, notação e contaminação; não retomar diretamente o bloco B.

## D-0 — Relação com o ADR 0001 (2026-12-20)

O ADR 0001 (`docs/adr/0001-v3-pipeline-fixo.md`) fixa a V3 como pipeline por século, com o modelo como classificador e WRITER, e reserva o laço autônomo para uma V4.

O `hibrido_leonard` **não é a V3 nem a V4**. É um sistema separado:
- o código percorre os séculos, decide as regras e escreve cada forma;
- o modelo não conduz nada e só poderá ser consultado na Fase 7, em casos `INCERTA`, com opções fechadas;
- não altera `src/`, `configs/`, `tests/`, `data/`, `docs/`, `auditoria_rules_v3/`, `qwen14/`, `runs/` nem `.agents/`;
- não muda nenhuma decisão da V3, e seus resultados não valem como resultado da V3.

## D-1 — Hierarquia das fontes

Em caso de conflito, vale a primeira fonte desta lista:
1. o livro de Léonard (o usuário confere a página);
2. a derivação transcrita na skill;
3. a regra resumida na skill;
4. o catálogo V3;
5. o código do Loop 6.

A skill é um resumo do livro e pode errar; suas erratas conhecidas estão em `reference-guide.md` §7.

## D-2 — Ambiente

- Python: `C:\Users\marci\Desktop\venv` (3.13.5), com numpy 2.5.5, scipy 1.18.0, pycollatinus 0.1.6 e pytest 8.3.4.
- O Pixi de `qwen14\projeto_093a6d8` (Python 3.15.2) não tem pytest, por isso não foi escolhido.
- Sempre `python -X utf8 -B`; o pytest roda com `-p no:cacheprovider`, a partir de `hibrido_leonard\`.

## D-3 — Léonard × banca

Quando Léonard e a banca divergirem, segue-se **Léonard**. Exemplo: Bartsch `á > ẹ́ > íę̯`, não a cadeia de cinco etapas da banca. As diferenças no `dev` são explicadas na Fase 6, sem ajustar regras.

## D-4 — Timbre das vogais finais átonas, por origem

**Regra:** *ĕ* e *ō* finais ficam **sem marca de timbre**; *ŭ > ọ* (Vᵉ s.) e *ĭ > ẹ* (IIIᵉ s.) ficam **com marca**.

Conferido nos exemplos trabalhados dos capítulos em 2026-12-20:

| Origem | Formas da skill | Marca |
|---|---|---|
| *ŭ* final > *ọ* | SACRAMENTUM `[sayramẹ́ntọ]` (Vᵉ, p. 21); POSTIUS `[púǫ̯yșșọs]` (Vᵉ, pp. 62–63); PUNCTUM `[pọ́yn̦țọ]` (pp. 87–88); NUMERUM `[nọ́mbrọ]` (p. 180); CONSILIUM `[kọnsẹ́l̦ọ]` (pp. 185–186) | com |
| *ĭ* final > *ẹ* | SAPIATIS `[sapțšátẹs]` (IIIᵉ, pp. 160–161) | com |
| *ĕ* final | VOLERE `[vọlẹ́re]`, NOCTEM `[nǫ́kte]`, PLACERE `[plakẹ́re]`, NEPOTEM `[nẹbọ́de]`, POTET `[pǫ́det]`, CIVITATEM `[kiβẹ́táte]`, VIGILARE `[vẹgláre]`, MANDUCARE `[mandgáre]` | sem |
| *ō* final | CASTELLOS `[kastę́llos]`, AUCELLOS `[au̯kę́llos]`, OCULOS `[ǫ́klos]` | sem |

- **Exceção registrada:** AMATUM `[amę́δo]`, VIᵉ s. (cap. 9, pp. 115–116). Pela regra seria `[amę́δọ]`; o alvo fica como a skill escreve.
- **SACRAMENTUM não é normalizado.**
- **Nota:** em LOCUM, o *ŭ* final vira `u̯` de tritongo (`[lúǫ̯u̯]`, pp. 66–67), não *ọ*. Não é exceção à regra.

## D-5 — Ditongos: uma representação interna, escrita separada

- **Representação:** internamente, todo 2º elemento de ditongo ou tritongo é um glide marcado (`̯`).
- **Escrita:** o texto da forma é gerado da representação por um escritor separado.
- **Fase 6:** o `dev` será relatado em duas notações, a da skill e a do projeto. A conversão será sempre geral, nunca por palavra, e a métrica estrita não muda.

Formas da skill **sem `̯`** no 2º elemento, a registrar e não copiar como convenção:
- OCULOS `[úǫl̦os]` (IVᵉ s.², pp. 100–101), ao lado de `[úǫ̯łts]` com `̯` no VIIᵉ s.;
- POTET `[púǫδet]` (VIᵉ s.) e `[púǫθt]` (VIIᵉ s.) (cap. 9, p. 116);
- CIVITATEM `[țsiftáęδə]` (VIᵉ s., pp. 184–185).

Grafia suspeita em MANDUCARE (pp. 107–108):
- `[mandži̯ę́re]` (Vᵉ s.): o glide está no 1º elemento e o acento no 2º;
- `[mandžị́ęr]` (VIIᵉ s.): `ị` com ponto e sem `̯` no `ę`.

Variantes de notação da skill que a conversão geral deve tratar:
- `ị̯` por `i̯` (AMANT, PUNCTUM);
- `ð` por `δ` (SAPIATIS, VIᵉ s.);
- `ș z̦ k̦ g̦ d̦ ț` (capítulos) e `ḷ ṇ ṭ ḍ ṣ ẓ į ų` (`reference-guide`), além de `ʀ` e `ə`, convertidos para `s̮ z̮ k̮ g̮ d̮ t̮ l̮ n̮ i̯ u̯ R e̥`.

## D-6 — Alvos finais parciais

- **POTET** tem alvo final na skill: `[pœ̣́]`, XIIIᵉ s. (cap. 9, p. 116).
- **AMATUM** é a única derivação parcial das 24: para em `[amę́]` no IXᵉ–XIᵉ s. (p. 115). O alvo final fica `INCERTO` e será perguntado ao usuário na Fase 2.
- **Decisão do usuário (Fase 2):** de AMATUM contam só as formas intermediárias. A forma final é medida sobre **23** palavras, com meta de **19/23** (antes 20/24).

## D-7 — Grafias suspeitas com dois acentos

- INFANTEM, forma latina: `[ĭ́nfántem]` (p. 73).
- CIVITATEM, IIIᵉ s.: `[kiβẹ́táte] > [kivẹ́táte]` (p. 184).

Uma forma tem uma só vogal tônica. Essas linhas serão transcritas como estão, marcadas `grafia_suspeita`, e o usuário decide o alvo.

**Decisão do usuário (Fase 2):** a tônica é *á*. Alvos: INFANTEM `[ĭnfántem]`; CIVITATEM `[kiβẹtáte] > [kivẹtáte]`. A forma literal fica guardada, com a marca `grafia_suspeita`. A forma seguinte de INFANTEM, `[ĭ́nfánte]` (Iᵉʳ s. av. J.-C.), tem a mesma grafia; recebeu o mesmo tratamento (`[ĭnfánte]`), o que fica para o usuário confirmar.

## D-8 — Contaminação de dev e test na fonte

Encontrado na Fase 0 (busca sem diacríticos):
- **INGENIUM** (test): o cap. 13 traz a derivação completa. **Não deve ser lida**: na conferência de 2026-12-20, só as seções 1 e 2 do cap. 13 foram lidas, parando antes de "### 3.".
- **MANSIONEM** (test): caps. 1, 6 e 10 e `reference-guide`. O exemplo de `amuis_n_s` no catálogo V3 é `mansione`; será trocado na Fase 4 por um exemplo dado pela fonte (candidato: MÉ(N)SE > *mois*, cap. 3, p. 31), com registro.
- **REGEM** (dev): caps. 10, 11 e 13 e `cheatsheet`.
- Outros étimos do `dev` como exemplo: CALIDU e BONITATE (caps. 1 e 2, `SKILL.md`, `patterns.md`), PUGN- (cap. 10) e MELIOR- (cap. 12).
- **CANES** (test, incluído na Fase 2): não aparece na skill (busca sem diacríticos, cap. 13 cortado antes de "### 3.") nem nos exemplos do catálogo V3.

**Regra:** nenhum desses étimos entra como teste, exemplo de regra ou ficha de validação.

Os 8 étimos do `dev` (sem derivações) foram vistos na l. 12 de `qwen14\verificacao_motor\resultados.txt`. `dev.json` e `test.json` não foram abertos.

## D-9 — Correções a–f de verificar_motor.py

As correções a–f foram feitas olhando o `dev` e não são copiadas. Uma regra equivalente só entra com página de Léonard:
- f (`we_wa` não atua em vogal nasal): PUNCTUM termina em `[pwę̃́]` (pp. 87–88);
- c (*au* de *a + ł* > *ọ*, XVIᵉ s.): cap. 7;
- a, d, e: a conferir na Fase 4;
- b (*u* final depois de `assib_ka`): sem apoio na fonte. `boulev_voc_u_final` e `assib_ka` são ambas do Vᵉ s. e ficam como **ordem incerta**.

## D-10 — Proteção

- `protecao/manifesto.json` foi gerado em 2026-12-20 com 755 arquivos, 0 links, branch `feat/v3-consolidation`, HEAD `656060ea5c549a8da3773205f9f39dfdc6dbc505` e 0 entradas de stash.
- SHA-256 do manifesto: `1d64933c8538ef497f02fb65452707176270361e487706d132c9a62dc9e65cd6`.
- Nota (Fase 2): esse hash é o do arquivo no disco, gravado com fim de linha CRLF. O commit interno guarda a versão com LF (`7516e753…0bb9`), porque o primeiro `git add` rodou com o `core.autocrlf=true` global. `protecao/` não foi mexido. Os demais arquivos da pasta passam a ser gravados com LF.
- As duas cópias de `test.json` (`data\…` e `qwen14\projeto_093a6d8\data\…`) entram só por hash, ambas `e67c93c9…c067`; o conteúdo não foi exibido.
- Excluídos da verificação: `.git`, `.pixi`, `__pycache__`, `.ruff_cache`, `.mypy_cache`, `.pytest_cache` e `hibrido_leonard/` (só no topo).
- O teste de symlink de arquivo é pulado neste Windows (WinError 1314, falta de privilégio). O de junção de pasta roda e passa.

## D-11 — Fase 2: alvos, métrica e validação

**Formas das 24** (`fichas/construcao.json`, gerado por `fichas/gerar_construcao.py`):
- forma literal e forma convertida em campos separados; a conversão é a função geral `motor/notacao.py::skill_para_projeto`, testada;
- escolhas manuais só em `fichas/curadoria.json`, cada uma com motivo:
  - ramos que não chegam ao francês moderno: LOCUM (AF *leu*), CASTELLOS (ramo popular), AUCELLOS (ramo popular);
  - sons citados no comentário, que não são formas da palavra: VIDERE `[wa] [w]`, VOLERE `[o] [u]`, AUCELLOS `[wa]`;
- **glide por regra geral:** fora da forma latina, vogal tônica seguida de vogal plena sem acento recebe `̯` na 2ª (D-5). Atinge OCULOS, POTET, CIVITATEM e MANDUCARE (VIIᵉ e XIᵉ s.); as formas ficam marcadas `glide_acrescentado`;
- **ə final de CIVITATEM** (`[țsiftáęδə]`, VIᵉ s.; `[țsiftę̄́δə]`, VIIᵉ s.): o cap. 2 (tabela, l. 91) faz -e final cair no VIIᵉ s. sem passar por ə, e NEPOTEM tem `[nẹvọ́δe]` no VIᵉ s. Ficam `grafia_suspeita`, com alvo pendente de decisão do usuário; enquanto isso, não contam como acerto nem como erro;
- **MANDUCARE** `[mandži̯ę́re]` e `[mandžị́ęr]`: mesmo tratamento (pendentes);
- `resumo`: a forma difere da anterior em mais de um lugar (contagem de trechos alterados por código). É uma estimativa: uma regra que muda um só trecho em dois sons (ditongação) conta como um; duas mudanças no mesmo trecho também contam como um.

**Métrica** (`avaliacao.py`):
- igualdade = `step_similarity == 1.0` do avaliador do Loop 6, sem alteração, contra qualquer variante dos parênteses;
- formas repetidas seguidas da skill contam uma vez (como `merge_repeated_steps` do avaliador);
- acerto só na ordem certa (maior subsequência comum); perdidas classificadas em `resumida`, `suspeita` (pendente) e `erro`; formas do motor fora da subsequência são etapas a mais;
- `taxa = acertos / (acertos + erros)` é a usada na meta de 80%; `taxa_bruta = acertos / total` é sempre relatada junto.

**Negativos** (`fichas/negativos.json`): 13 predicados com fonte. CLARITATEM e CAUSA não estão entre as 24; CLARITATEM é a ficha 16 e por isso fica marcada como contaminada na validação.

**Validação** (`fichas/validacao.json`, gerado por `fichas/gerar_validacao.py`):
- 65 fichas: índice §5 (90) menos as 22 que estão entre as 24, menos MANSIONEM, INGENIUM e REGEM;
- palavra moderna = última forma da coluna do índice, salvo: PRECARE → *prier* (o índice diz "refeito em prier"); MEDIUM → *mi-* (a página *mi* é a nota musical, de outra origem); CALUMNIAM consulta *challenge* e *chalonge*;
- pronúncia: Wiktionnaire (`action=raw`), primeira linha de verbete da seção francesa com o título exato, todas as pronúncias dessa linha (variantes aceitas). As outras pronúncias da página ficam guardadas à parte. Páginas salvas em `fichas/fontes_wiktionnaire/`. Conversão pela função geral `api_para_projeto`;
- INCERTO quando não há pronúncia ou a palavra moderna é empréstimo do inglês (CALUMNIAM: *challenge*);
- marcas: `asterisco` (étimo com *), `refeita_por_analogia` (só onde o índice diz: *CORRUPTIATUS, NEGARE, PRECARE, PREHENSIONEM), `forma_antiga_ou_marcada` (registro na 1ª acepção do Wiktionnaire: vieilli, littéraire…), `contaminada` (étimo nos exemplos do catálogo V3, em `verificar_motor.py` ou nos negativos, mais PAVOREM e PRECARE, cujas derivações foram lidas nos exemplos trabalhados);
- "citada nos capítulos" é só informativa: 62 de 65 aparecem em algum capítulo;
- quantidades latinas: ~~o motor usará Collatinus~~ — substituído pela D-12: o motor e as medições usam `fichas/latim.json`.

**Números do prompt × medido:** com o motor do Loop 6 nas 24, a forma final deu 1/23, e não 3/24; as intermediárias deram 32/325 (9,8%), e não 26% (`medicoes/linha_de_base_20261220T080232Z.json`).

**Correção (Fase 2 revisada, item 8, pedida pelo usuário):** a diferença entre os números do prompt (3/24 e 26%) e os medidos (1/23 e 9,8%) **não vem principalmente do Collatinus**: com o latim da ficha no lugar do Collatinus, o motor deu 24/316 (7,6%), ainda menos. As causas são de método:
- os 26% usavam 105 marcos escolhidos e não exigiam ordem; aqui contam todas as formas da skill, e só na ordem certa;
- nas finais, AMATUM saiu da conta (D-6: sem forma final);
- NEPOTEM para na penúltima etapa: o motor termina em `[nœvœ̣́]`, que é a penúltima forma da skill; a última é `[n(e̥)vœ̣́]` (medido na mesma corrida).

## D-12 — Fase 2 revisada: forma latina de entrada e ajustes da medida

Pedido do usuário (mensagem "Fase 2 revisada", itens 1–9). Nada foi congelado nem medido na validação.

**Forma latina de entrada** (`fichas/latim.json`, gerado por `fichas/gerar_latim.py`; lemas escolhidos pelo sentido em `fichas/curadoria_latim.json`):
- 89 entradas: as 24 de construção, as 64 medidas da validação e CAUSA (negativos). O motor e as medições usam este arquivo, não o Collatinus.
- Fontes salvas em `fichas/fontes_latim/`: `gaffiot.json` (cabeçalho, `\des` e começo do verbete de cada lema, com o SHA-256 do texto do Gaffiot 2016 embutido em gaffiot.fr: `d2384ca1…0ba`) e `wikt_*.json` (Wiktionnaire, `action=parse`: cabeçalho, definição, pronúncia e células do quadro da seção latina). Web usada só para isso e para o TLFi (abaixo).
- Quantidade de cada vogal, nesta ordem (a primeira fonte vale; as outras ficam registradas):
  1. skill: forma latina do exemplo trabalhado (as 24) e grafias do étimo com marca de quantidade nos arquivos da skill (alinhadas vogal a vogal; cap. 13 cortado antes de "### 3.");
  2. regra da skill: vogal em hiato é breve (`chapters/ch01-notions-de-base.md:51`);
  3. Gaffiot: cabeçalho e formas do `\des` (genitivo de substantivo; desinências postas no radical do presente). Formas inteiras de verbo (perfeito, supino) **não** contam: têm outro radical (*vīdī*, *pūnctum*);
  4. Wiktionnaire: cabeçalho da página da forma, célula do quadro do lema, pronúncia do lema (só se ela marca alguma longa com ː);
  5. quadro do Wiktionnaire, última vogal sem macron = breve, só se o quadro marca as longas ("convenção", sempre rotulado);
  6. senão, INCERTO.
- Uma marca de outra forma só vale dentro do radical comum (a vogal e a letra seguinte iguais) e nunca para a vogal da última sílaba de uma das duas formas: a sílaba final encurta sozinha (*hŏnŏr* / *honōrem*, *-at*).
- Tônica: skill (grafia com acento) > pronúncia do Wiktionnaire > regra do cap. 1 (pp. 11–13: dissílabo na 1ª; penúltima longa, ditongo ou fechada; breve aberta ou em hiato → antepenúltima) > INCERTO. A skill não trata muda + líquida: fica INCERTO. **Token da skill com dois acentos não dá tônica** (INFANTEM `[ĭ́nfántem]`: vale a D-7, tônica em á; CLARITATEM e SACRAMENTUM no reference-guide).
- Não se deduz quantidade pelo francês (o "método retrógrado" do cap. 1 não é usado).
- Números (medido): 89 entradas; 36 sem INCERTO nem divergência; 53 a revisar. Tabela em `revisao/tabela_latim.md`.
- Divergências mostradas ao usuário, sem decisão minha: INFANTEM ĭ (skill) × ī (Gaffiot); PUNCTUM ŭ (skill) × ū (Gaffiot); MITTERE ĕ (ch01:64 e Gaffiot) × ē (reference-guide:135); FACTUS e CAUSA (mesma grafia em casos diferentes do quadro); SAPIATIS (a skill marca ắ breve e tônica; a regra poria a tônica antes); BASIARE (reference-guide:117 `BÁSIARE` × os demais); CLARITATEM, GAUDIAM, LAUDARE e NAUSEAM com tônica só pela regra.
- Casos que o usuário citou: POTET ŏ (skill ch01:67 `*PŎ́TET`; Gaffiot *possum*); NOCTEM ŏ (skill); PALOS ā (*pālus*, poteau); INSIGNIAS ī inicial (Gaffiot *īnsignĕ*), i tônico INCERTO (sílaba fechada); AMATUM ă inicial (Gaffiot *ămō* → *ămātum*; o Wiktionnaire escreve *amātum*, sem marcar a inicial: não diverge).

**Fora da medida até o usuário conferir o livro:** CIVITATEM `[țsiftáęδə]`, `[țsiftę̄́δə]`; MANDUCARE `[mandži̯ę́re]`, `[mandžị́ęr]`, `[mãndžị́ęr]` (chave `fora_da_medida` da curadoria; ficam em `excluidas`). Construção: 347 formas (eram 352).

**INFANTEM `[ĭ́nfánte]`:** confirmado pelo usuário, tônica em á (D-7).

**CALUMNIAM:** fora da medida (`medida: false`); validação medida = 64.

**TLFi:** *maille* "Prononciation et orthographe [mɑ:j] et [-a-]" e *taillé* "[tɑje], [ta-]" (páginas em `fichas/fontes_tlfi/`). Aceitos `[máy]` e `[tayẹ́]` ao lado das formas do Wiktionnaire.

**Contaminação por família** (decisão do usuário): OCULUM, BONUM, MELIUS, CABALLICANTEM, PRECAT. Também marcadas porque a coluna de fenômenos do índice foi lida nesta sessão: BONUM (ficha 8), NEGARE (52), *CORRUPTIATUS (21), PREHENSIONEM (69). Na Fase 4, toda palavra da validação cuja derivação for lida será marcada. TALIATU (e MACULAM, que já estava marcada) também: a saída da extração do TLFi mostrou exemplos históricos (*taillié, talié, tailliez*; *maclie*). A busca dos tokens latinos na skill mostrou só o token e a linha, não as derivações. Resultado nas 64 medidas: 22 limpas, 40 contaminadas, 4 refeitas por analogia, 7 com asterisco (as marcas se sobrepõem).

**Consoante de ligação** (`motor/notacao.py::sem_ligacao`, `ligacao_opcional`): na forma moderna isolada, um *z* final depois de vogal é opcional, nos dois lados da comparação (`avaliacao.py::igual_final`). Apoio: a skill escreve `(z)` em POSTIUS, CASTELLOS, OCULOS e SAPIATIS e chama esse *z* de *liaison* (reference-guide:361, :386). AUCELLOS passa a aceitar `[wazọ́]`. O *t* de ligação fica de fora: a skill não traz apoio claro (pergunta ao usuário).

**Nova linha de base** (`medicoes/linha_de_base_latim.py` → `medicoes/linha_de_base_latim_20261220T085902Z.json`; a anterior não foi tocada): forma final 1/23; acertos 35/320 (taxa_bruta 0,109; taxa 0,119); erros 259; resumidas 26; etapas a mais 265; negativos 6/13. Não é comparável número a número com a anterior: a lista de alvos perdeu 5 formas.

## D-13 — Aprovação da Fase 2: ajustes finais e congelamento

Pedido do usuário ("aprovado fase 2, com estes ajustes antes de congelar", itens 1–9).

- **ṅ por regra geral na forma de entrada:** `n` antes de `k, g` > `ṅ` (skill, ch01:14: "transcrever `n` antes de `k, g` como nasal velar `[ṅ]`") e `gn` > `ṅn` (reference-guide:96: "assim como `g` antes de `n`"). Atinge PUNCTUM, PUNGIT, SANCTUM e INSIGNIAS. Teste: `tests/test_latim.py::test_n_velar_por_regra_geral`.
- **Vogal antes de nasal + consoante** (nf, ns, nct, mb, nn…): só a skill vale; sem marca na skill, INCERTO. A longa do Gaffiot ou do Wiktionnaire fica guardada como informação (`dicionario_ignorado`). Motivo: em INFANTEM e PUNCTUM a skill usa breve onde o Gaffiot marca longa. Mudaram para INCERTO: INFANTEM a, INSIGNIAS i inicial, GENTEM e, SANCTUM a, PREHENSIONEM e (2ª), CONSILIUM o.
- **Convenção: INCERTO = breve no motor**, em todas as palavras. `fichas/latim.json` guarda as duas formas: `forma` (sem marca onde não há fonte) e `forma_motor` (INCERTO escrito como breve), que é a usada pelo motor e pelas medições. Com INCERTO: 53 de 89 entradas. INCERTO em sílaba aberta (fora a última vogal): BASSIARE a5, *CORRUPTIATUS a8, *GENUCULOS u3 e u5, JUXTARE a4, *PROPEANUM a5, *TALIATU a4. Todas são tônicas, menos GENUCULOS u5. Em GENUCULOS u3 a convenção decide o timbre (ŭ > ọ, ū > u).
- **Decisões do usuário** (gravadas em `fichas/curadoria_latim.json`, chave `decisao`, e citadas como fonte "decisão do usuário"): INFANTEM ĭ e tônica em á (D-7); PUNCTUM ŭ; MITTERE ĕ; SAPIATIS com tônica no a, mantida a forma da skill; BASIARE com tônica no 2º a; CLARITATEM, SACRAMENTUM, GAUDIAM, LAUDARE e NAUSEAM como estavam; FACTUS -ŭs; CAUSA -ă. Nenhuma divergência ficou aberta.
- **O t final não é consoante de ligação opcional.** Só o z (D-12).
- **Nova linha de base** (`medicoes/linha_de_base_latim_20261220T091300Z.json`, com `forma_motor`): forma final 1/23; acertos 35/320 (taxa_bruta 0,109; taxa 0,119); erros 259; resumidas 26; etapas a mais 266; negativos 6/13.
- **Congelamento** (`fichas/validacao.sha256`, formato do `sha256sum`): `fichas/validacao.json`, `fichas/latim.json`, `avaliacao.py`, `motor/notacao.py`, `fichas/curadoria.json`, `fichas/curadoria_validacao.json` e `fichas/curadoria_latim.json`. Guardião: `tests/test_congelamento.py`. Qualquer mudança posterior num desses arquivos exige motivo, registro aqui e as duas medições (antes e depois).
- **Medição única da validação** com o motor original do Loop 6: só totais (geral, limpas, contaminadas, refeitas, com asterisco, com INCERTO), em `medicoes/validacao_unica_*.json`. Nenhum resultado por palavra é gravado nem exibido.

## D-14 — Fase 3: base do motor

Plano aprovado pelo usuário, com ajustes (itens 1–8 da mensagem "aprovado o plano da fase 3").

**Cópia fiel.** `motor/regras.py` é o `rule_engine.py` do Loop 6 com duas trocas: o catálogo é a cópia `motor/rules.csv` (as mesmas 114 linhas, lidas pelo `csv`; gravada sem BOM e com LF), e o import do Collatinus virou um erro explícito (a forma latina vem de `fichas/latim.json`, `forma_motor`). `motor/derivacao.py::derivar(id)` dá as formas com rastro (regra, período, "decidido por: código"). As correções a–f de `verificar_motor.py` não foram copiadas.

**Equivalência.** `medicoes/referencia_copia_fiel.json` guarda a saída da cópia antes de qualquer correção, conferida igual à do Loop 6 nas 26 palavras (24 + CLARITATEM e CAUSA). `tests/test_equivalencia.py` exige que toda palavra que mude esteja declarada em `motor/mudancas.json`, sob a correção que a explica, e que a primeira etapa diferente seja numa regra dessa correção. Medição da cópia: `medicoes/construcao_copia_fiel_20261220T092025Z.json`, igual à linha de base (1/23; 35/320; negativos 6/13).

**C1 — `r_boulev_quant`** (ch01, pp. 9–11: o *changement vocalique* fixa o timbre pela duração clássica; o *bouleversement* dá a duração nova). A função gravava a duração nova em `q`, que `boulev_voc_i`, `boulev_voc_u`, `boulev_voc_u_final` e `u_long_palat` leem como quantidade clássica. Assim, o ī átono virava ẹ, e o ĭ tônico livre não virava. Agora a duração nova vai para um campo próprio (`dur`), que nenhuma regra lê ainda. Hipótese do usuário confirmada: CIVITATEM `[kiβitátę] > [kẹβẹtátę]` na cópia. Testes: ĭ tônico livre > ẹ; ī átono fica; ū átono não vira ọ. Mudaram CIVITATEM e CONSILIUM (ambos agora como a skill no IIIᵉ s.). Medição: negativo CIVITATEM_i_inicial ganho; nenhum acerto perdido; acertos 35/320; etapas a mais 266 > 273 (`medicoes/construcao_c1_boulev_quant_20261220T092223Z.json`).

**C2 — `r_amuis_n_s`** (ch01 l. 41 e l. 59; reference-guide l. 114: `n` cai diante de `s` antes do Iᵉʳ s. ap. J.-C., menos nos prefixos *in-, con-, com-*, por analogia). A função apagava `n` antes de `s` e também antes de `f`. Agora ela só age antes de `s` e nunca apaga `n` antes de `f`. O prefixo vem de uma marca na entrada do motor, nunca das letras (contraexemplo INSULA > *île*). A marca fica em `fichas/prefixos.json`, arquivo novo fora dos congelados e com a fonte de cada entrada. Por ora há uma só: CONSILIUM `con-` (ch01 l. 59, CONSÍLĬU > *conseil*). INSIGNIAS (validação) fica sem marca: o Gaffiot dá só "(insignis)", e a validação não é material de construção. Sem marca, uma palavra iniciada por ins-, cons- ou coms- recebe a regra geral, e o rastro (`notas` em `derivar`) registra "INCERTO amuis_n_s". **Escolha minha, a confirmar:** na falta de marca, aplicar a regra geral (o `n` cai), e não conservar o `n`. A palavra de teste da queda é MÉ(N)SE (ch03 l. 13, p. 31), no lugar de MANSIONEM, que está reservada. Mudaram INFANTEM e CONSILIUM, as duas declaradas. Medição: forma final 1 > 2/23 (INFANTEM `[ãfã́]`); acertos 35 > 45/320; negativos 7 > 9/13 (INFANTEM_nf e CONSILIUM_ns); etapas a mais 273 > 262; nenhum acerto perdido (`medicoes/construcao_c2_amuis_n_s_20261220T092807Z.json`).

**C3 — `r_kg_preconson`** (ch11 l. 32 e l. 74: `k + s, t` implosivo, `ks, kt > χs, χt > yș, yț`, IIIᵉ s.). A função mudava `k/g` para `y` diante de qualquer consoante, inclusive em grupo inicial (CLARITATEM `[kl] > [yl]`). Antes de mudar, levantei onde ela age nas 26 palavras de referência, com a fonte de cada caso:
- kt e ks implosivos (NOCTEM, COXAS): ch11 l. 32, l. 74;
- kt depois de ṅ (PUNCTUM `[pŭ́ṅχtŭ] > [pŭ́ṅyțŭ]`): ch06 l. 96;
- kr intervocálico (SACRAMENTUM): ch11 l. 31, l. 73 (`kr > gr > γr > yr`, IVᵉ²–Vᵉ s.; a função encurta a cadeia e a data);
- kl e gl intervocálicos (OCULOS, VIGILARE): ch10 l. 40 (`kl > χl > yl > l̦`, IIIᵉ s.);
- kl inicial (CLARITATEM): sem fonte; a skill restringe os grupos com l/r ao caso intervocálico.

`gn` não chega à função, porque o `g` antes de `n` já entra como ṅ (D-13). Foi proibido só o grupo inicial de palavra (kl, kr, gl, gr: nada além de consoantes antes do `k/g`). Os grupos que a skill sustenta ficaram, cada um com teste (FÁCTUS, CÓXAS, NÍGRU, VIGILARE). Mudou só CLARITATEM, que foi declarada. Medição: negativos 9 > 10/13 (CLARITATEM_kl); acertos 45/320 sem mudança; nenhum acerto perdido (`medicoes/construcao_c3_kg_preconson_20261220T092950Z.json`).

**C4 — `r_velar_l`** (ch07 l. 74, CASTELLOS: `[tšastę́llos] > [tšastę́los] > [tšastę́ls] > [tšastę́łs]`; a geminada se simplifica antes, e o ł aparece quando o l simples fica diante de -s). A função velarizava todo `l` antes de consoante. Isso pegava o 1º l de `ll` e também o l de `l + y` (`[fílyu] > [fíłyu]`), contra ch10 l. 39 (`l + y > l̮`, IIᵉ s.). Agora ela não age antes de `l` nem antes de `y`. Confirmado: `l̮` não é afetado, porque tem marca. Testes: ll, l + y e l̮ ficam; `[tšastę́ls] > [tšastę́łs]`. Mudaram CASTELLOS e AUCELLOS, as duas declaradas. **Ainda não verificado:** nas duas palavras o ł diante de -s não aparece mais. No catálogo, `velar_l` é do IIIᵉ s. e corre antes da simplificação de ll e da queda de -o (VIIᵉ s.). É questão de data e ordem, para a Fase 4. Medição: negativos 10 > 11/13 (CASTELLOS_sem_l_velar_em_ll); acertos 45/320 sem mudança; etapas a mais 262 > 256; nenhum acerto perdido (`medicoes/construcao_c4_velar_l_20261220T093119Z.json`).

**Escritor (D-5).** `motor/escritor.py::escrever` escreve cada forma do motor com a mesma regra geral dos alvos: vogal tônica seguida de vogal plena sem acento faz a 2ª virar glide (`̯`); e̥ nunca vira glide. Nenhuma regra mudou. `derivar` devolve `forma` (escrita) e `forma_bruta` (a escrita das próprias regras). A comparação com a cópia fiel usa a forma bruta, porque ela mede as regras, e o escritor não é correção de regra. **Diferença do plano:** a D-5 fala em glide marcado *por dentro*, nos segmentos. Isso não foi feito: marcar o segmento como glide muda o que as regras leem (`vowel`, `glide`), e portanto o comportamento delas. Fica para quando uma regra do lote exigir. Medição: acertos 45 > 51/320 (LOCUM `[lúǫ̯kŭ]`, `[lúǫ̯gŭ]`; AMANT, 4 formas); forma final 2/23; nenhum acerto perdido (`medicoes/construcao_escritor_d5_20261220T093244Z.json`).

**Fim da Fase 3.** Medido nas 24 palavras, cópia fiel > depois: forma final 1 > 2/23; acertos 35 > 51/320; taxa 0,119 > 0,172; etapas a mais 266 > 250; negativos 6 > 11/13. Ainda falham AUCELLOS_au_de_l_tardio e PUNCTUM_we_nasal. Nenhuma etapa perdeu acerto. **Incidente:** o verificador acusou um `.env` novo na raiz do repositório principal (57 bytes, 06:28, ignorado pelo `.gitignore`), que não foi criado por comando meu. Ele não foi aberto. Por ordem do usuário ("foi criado errado"), só esse arquivo foi apagado, e o verificador voltou a OK. **Plano da Fase 4:** `revisao/plano_fase4.md` (gerado por `revisao/gerar_plano_fase4.py`), com as 145 regras ativas da V3 (igual 43, mudou 65, sem código 37, como na Fase 0) em 18 lotes de até 10, por século, com a fonte V3 e o capítulo da skill de cada regra.

**Metas.** Até a Fase 5, `pytest metas` roda só com `-k "not validacao"`: a meta da validação, com o motor existindo, mediria a validação.

## D-15 — Fase 4, bloco A (lotes 1–4)

Pedido do usuário ("Fase 3 aceita. Aprovada a Fase 4, em cinco blocos"; decisões 1–3 e regras de trabalho 4–10). Só o bloco A.

**Decisões do usuário registradas:**
- **PROBAM:** vale a derivação (β > v, cap. 3, p. 35) até o usuário conferir o livro. `beta_amuis` fica **INCERTA** nesse contexto (β junto a vogal velar, cap. 8). A regra é do lote 6 (bloco B).
- **C2 confirmada:** sem marca, regra geral (o `n` cai).
- **Glide por dentro dos segmentos:** bloco B, antes do lote 7, em commit separado; as formas escritas não podem mudar.

**Método de cada regra:** capítulo conferido; teste escrito antes (`tests/test_fase4_loteN.py`), com um exemplo positivo e um negativo tirados da skill, nunca do dev, do test ou da validação; sem apoio na fonte, INCERTA e sem código. Medição de cada lote com `medicoes/medir_construcao.py`; comparação com a cópia fiel por `motor/comparacao.py` (`motor/mudancas.json`).

**Primeira divergência** (`revisao/primeira_divergencia.py`, regra 8): para cada uma das 24, o último alvo acertado em ordem e o passo do motor logo depois, com as regras até o próximo acordo. Antes do bloco: `revisao/primeira_divergencia_antes_bloco_A.md` (`boulev_voc_e_o` em 14 das 24).

**Contaminação (regra 9):** `fichas/contaminadas_fase4.json`, porque `fichas/validacao.json` está congelado. Lidas no bloco A: VIRTUTEM, MONTANEAM, RATIONEM, FUSIONEM, CORIUM, REFUSAT, GAUDIAM, COMMEATUM, PLAGAM. Encontradas da Fase 3: FACTUS e NIGRUM (exemplos do teste da C3, ch11 l. 31–32, que são palavras da validação). Passar as marcas para a ficha exige o procedimento dos congelados (decisão do usuário).

**Regras aposentadas na V3** (`lw_rw`, `gm`, `g_velaire_amuis`, `finale_proparox`): ficam fora dos lotes e continuam no motor. Nenhuma age nas 24 nem em CLARITATEM e CAUSA (conferido). Decisão do usuário.

### Lote 1 (époque archaïque – fin du Ier s. av. J.-C.)

| regra | fonte | situação | teste (+ / −) |
|---|---|---|---|
| `amuis_n_s` | ch01 l. 41, l. 59; ch03 l. 13 | igual à C2; texto do catálogo alinhado ao código (`ns > s`); exemplo `mansione` trocado por MÉ(N)SE (D-8) | MÉNSE (já havia) / INFANTEM nf, CONSILIUM (já havia) |
| `amuis_m_final` | ch01 l. 41, l. 115 | igual; sem mudança | FĔ́RUM / RĔM |
| `syncope_pen` | ch02 l. 18–20, l. 85–87 | igual; sem mudança | DÓMĬNU, GÉNĬTU / TÉPĬDU (só na tardia) |
| `hiatus_y_w` | ch01 l. 40, l. 51 | igual; sem mudança | ÁQŬA, ÁRĔA / VĬ́A |
| `hiatus_accent` | ch01 l. 40, l. 51 | **corrigida**: `nuclei()` junta as duas vogais do hiato num núcleo só, e a palavra nunca parecia proparoxítona; agora a regra conta as sílabas vogal por vogal (o hiato tem duas sílabas). Texto da V3 (com VÍA) | MULĬ́ĔRE / VĬ́A |

- **Prefixos (decisão 2):** `fichas/prefixos.json` ganhou INSIGNIAS `in-` (Gaffiot: *īnsignĕ* "(insignis)"; *īnsignis* "(in et signum)"; texto de gaffiot.fr baixado de novo, mesmo SHA-256 da D-12). **A marca veio depois da medição única da validação**, que foi feita sem ela. CONSILIUM: o Gaffiot dá só "(consulo)", e *cōnsŭlō* não tem etimologia; a marca `con-` continua pela skill (ch01 l. 59, ch13 l. 75). Nas 24 e na validação, só essas duas começam por ins-, cons- ou coms-.
- Nenhuma palavra das 26 de referência mudou. Medição: igual (forma final 2/23; acertos 51/320; negativos 11/13; nada ganho, nada perdido; `medicoes/construcao_fase4_lote1_20261220T095344Z.json`).

### Lote 2 (Iᵉʳ s.; com `ae_ouv`, do lote 4)

`ae_oe` e `ae_ouv` dividiam a função `r_ae_oe` (regra 4): foram tratadas juntas aqui. O lote 4 fica só com `palat_ssy`.

| regra | fonte | situação | teste (+ / −) |
|---|---|---|---|
| `amuis_h` | ch01 l. 41 | igual; sem mudança | HÓRA / forma sem h |
| `b_w_spirant` | ch08 l. 14–18 | igual; texto e exemplo do catálogo (LÁBRA) | HABÉRE, LÁBRA / b inicial de BÍBAT |
| `w_init_beta` | ch12 l. 16 | igual; exemplo VALÓRE | VALÓRE / LAVÁRE (w intervocálico) |
| `dy_gy` | ch11 l. 14–15, l. 64–65 | **corrigida**: `g + y` só intervocálico; `g + y` forte não tem regra na fonte: fica como está, **INCERTA** no rastro (`notas`). `d + y` continua em toda posição | EXÁGĬU, HÓRDEU / *árgyu* (forte), VIDERE (d + vogal) |
| `ae_oe` | ch01 l. 82–84 | **corrigida**: só `oe > ẹ` (Iᵉʳ s.). O `ae > ẹ` de algumas palavras (PRÁE̯DA) é lexical: **INCERTA**, sem código. A função antiga fazia `ae > ę` no Iᵉʳ s. e não reconhecia o ditongo escrito com glide (`ae̯`, como em `fichas/latim.json` e na skill), por isso nunca agia | PÓE̯NA / ae fica no Iᵉʳ s. |
| `ae_ouv` | ch01 l. 84; ch05 l. 25 | **nova** (sem código antes): `ae̯ > ę`, IIᵉ s. | GRÁE̯COS / oe não é desta regra |
| `mny_mmy` | ch11 l. 20, l. 53, l. 68 | **nova**: `mny > mmy`, antes do IIᵉ s. Exemplo da V3 (*calumniam*) é da validação: trocado por SÓMNĬU | SÓMNĬU / SÓMNU |

- Exemplo negativo de `dy_gy` (*árgyu*) é forma construída: a fonte não traz `g + y` forte. Os demais são da skill.
- Nenhuma palavra das 26 de referência mudou (nenhuma tem oe/ae, mny nem g + y). Medição: igual (2/23; 51/320; negativos 11/13; `medicoes/construcao_fase4_lote2_20261220T095708Z.json`).

### Lote 3 (IIᵉ s.)

| regra | fonte | situação | teste (+ / −) |
|---|---|---|---|
| `prothese` | ch01 l. 42, l. 120–121 | igual; texto da V3 | SCHÓLA, SPÁTHA / *salūte* |
| `kt_ps` | ch10 l. 45, l. 72, l. 89 | **corrigida**: `kty > tty` (IIᵉ s., antes de `palat_ty`: entra na via forte, LECTIÓNE > leçon). `ps > ss` saiu: sem fonte em Léonard (a V3 diz "Straka seul"), **INCERTA**, sem código | LECTIÓNE / NOCTEM (kt sem y), *ipse* |
| `boulev_voc_e_o` | ch01 l. 31, l. 76–80; D-4 | **corrigida pela D-4**: e, o finais átonos ficam sem marca de timbre (VOLERE, CASTELLOS, OCULOS na D-4). Antes viravam ę, ǫ. Era a primeira divergência de 14 das 24 | FĔ́RU, FLṒRE / ĭ de FĬ́DE (é do IIIᵉ s.) |
| `palat_ky` | ch10 l. 18, l. 69, l. 79 | **corrigida**: a cadeia em três etapas `k̮ > t̮ > t͜s`; entre vogais o k gemina, `kk̮ > tt̮ > tt͜s`, sem yod de transição. Antes era uma etapa só, e entre vogais o `yod_transition` punha um yod que a fonte proíbe | forma construída *láṅkya*, *fákya* / PLACERE (k + e) |
| `palat_ty` | ch10 l. 45–46, l. 89–90 | **corrigida**: `t̮ > t͜s` na posição forte (também o tt de kty), sem yod; entre vogais `t̮ > yt̮ > yt͜s`, o yod na etapa de t̮ | FÓRTĬA, ALTIÁRE, POTIÓNE, LECTIÓNE / POTET (t + vogal) |
| `palat_ly` | ch10 l. 39, l. 69 | igual | FÍLĬA / *filu* |
| `palat_ny` | ch10 l. 29–30 | **corrigida**: `nn + y > n̮n̮` (antes só o 2º n) | VÍNEA, SENIÓRE, forma construída *kánnya* / *luna* |
| `palat_sy` | ch10 l. 47–48 | igual. Em ss + y dá `ss̮`, que é a 1ª etapa da cadeia de ss + y (`ss > sș`); o resto é `palat_ssy` (lote 4) | forma construída *kamísya*, MESSIÓNE / *kasu* |
| `palat_ry` | ch10 l. 49, l. 93 | **data mudou**: IIᵉ s. (ficha CORIUM, uma derivação) no lugar do IIIᵉ s.² do catálogo; o Rappel diz IVᵉ s.¹. Pela D-1, a derivação vale; a data fica **INCERTA** até o usuário conferir p. 153 | ÁRĔA / *ara* |
| `yod_transition` | ch10 l. 7, l. 56, l. 118 | **corrigida**: nunca diante de l̮ ou n̮, simples ou dobrados (antes punha yod diante de n̮n̮) | ÁRĔA (r̮) / FÍLĬA, VÍNEA, *kán̮n̮a* |

- **Exemplos construídos** (a skill só tem palavras da validação ou do test): k + y (DULCIAM, GLACIAM), s + y simples (BASIARE, FUSIONEM, NAUSEAM, MANSIONEM, PREHENSIONEM) e nny (SUNNIU). Estão marcados no teste.
- **POSTIUS** tem uma cadeia própria para sty no IIᵉ s. (`[pǫ́sțșŭs] > [pǫ́șțșŭs] > [pǫ́șșŭs]`), que nenhuma regra do catálogo cobre. Não foi feita regra para ela (regra 6). Fica registrada como regra que falta.
- **Vogais átonas não finais** (NEPOTEM `[nepọ́te]` no IIᵉ–IIIᵉ s.; CONSILIUM `[kon-]`): a skill também as escreve sem marca, mas a D-4 trata só das finais. Não mudou: pergunta ao usuário.
- `ndy > n̮n̮` (ch10 l. 31) não está no catálogo nem no plano: registrado, sem código.
- Mudaram 14 palavras de referência, declaradas em `motor/mudancas.json` (`F4L3_boulev_voc_e_o_D4`, `F4L3_palat_ty`). Medição: acertos 51 > **67**/320 (taxa 0,172 > 0,224); etapas a mais 250 > 231; forma final 2/23; negativos 11/13; **nenhum acerto perdido** (`medicoes/construcao_fase4_lote3_20261220T100030Z.json`). Ganhos: NOCTEM, PLACERE, INFANTEM, CASTELLOS (4), OCULOS (2), NEPOTEM (4), POTET, AUCELLOS, CIVITATEM.
- Os finais de CASTELLOS e AUCELLOS (`[šatę́l]`, `[ǫi̯zę́l]`) e de CIVITATEM já eram esses desde a C4 e a C1; o lote 3 não os mudou.

### Lote 4 (IIᵉ s.)

| regra | fonte | situação | teste (+ / −) |
|---|---|---|---|
| `palat_ssy` | ch10 l. 48, l. 92 | **nova**: `s s̮ > s̮s̮` depois de `palat_sy` (que dá `ss̮`); o yod vem de `yod_transition`; `s̮s̮` não sonoriza (`r_sonorisation` não toca consoante com marca). Linha posta logo depois de `palat_sy`, antes de `yod_transition`. Exemplo da V3 (*bassiare*) é da validação: trocado por MESSIÓNE | MESSIÓNE / s̮ simples |
| `ae_ouv` | — | feita no lote 2, com `ae_oe` (regra 4) | — |

- Nenhuma palavra de referência mudou (nenhuma tem ss + y). Medição: igual (2/23; 67/320; negativos 11/13; `medicoes/construcao_fase4_lote4_20261220T100302Z.json`).

## Pendências registradas

- **Fase 3 — PROBAM:** o cap. 8 (tabela, linha `b, w` junto a vogal velar) põe PRÓBA em β > Ø, mas a derivação do cap. 3 (p. 35) mostra β > v (`[prǫ́va]`, IIIᵉ s.). Pela D-1, vale a derivação até o usuário conferir o livro.
- **Fase 2 — AMATUM:** resolvida (D-6).
- **Fase 2 — INFANTEM e CIVITATEM:** resolvida (D-7); `[ĭ́nfánte]` confirmado (D-12).
- **Fase 2:** concluída (D-13): latim revisado, validação congelada e medida uma vez.
- **Fase 2 — CIVITATEM (ə) e MANDUCARE (3 formas):** continuam fora da medida até o usuário conferir o livro. Voltar com elas exige o procedimento de mudança dos arquivos congelados.
