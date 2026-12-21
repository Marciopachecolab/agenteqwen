# Revisão da Fase 2 — alvos antes de rodar o motor

Gerado por `revisao/gerar_tabela.py`. Primeiro as 24 palavras de construção que têm dúvida; depois a validação (65), com as duvidosas no alto.

## 1. As 24 palavras de construção: pontos a decidir

| Palavra latina | Francês | Forma da skill | Alvo proposto | Motivo da dúvida |
|---|---|---|---|---|
| VIDERE | voir | `[wa]` | (fora da medida) | som citado no comentário do XIVᵉ s., não é forma da palavra |
| VIDERE | voir | `[w]` | (fora da medida) | som citado no comentário do XIVᵉ s., não é forma da palavra |
| VOLERE | vouloir | `[o]` | (fora da medida) | sons citados no comentário da reforma erasmiana, não são formas da palavra |
| VOLERE | vouloir | `[u]` | (fora da medida) | sons citados no comentário da reforma erasmiana, não são formas da palavra |
| VOLERE | vouloir | `[u]` | (fora da medida) | sons citados no comentário da reforma erasmiana, não são formas da palavra |
| LOCUM | lieu | `[lœ̣́u̯]` | (fora da medida) | ramo do AF leu (dissimilação total), não chega ao francês moderno lieu |
| LOCUM | lieu | `[lœ̣́]` | (fora da medida) | ramo do AF leu (dissimilação total), não chega ao francês moderno lieu |
| INFANTEM | enfant | `[ĭ́nfántem]` (Latin) | `[ĭnfántem]` | grafia com dois acentos; tônica em á, decisão do usuário (D-7, Fase 2) |
| INFANTEM | enfant | `[ĭ́nfánte]` (Iᵉʳ s. av. J.-C.) | `[ĭnfánte]` | mesma grafia com dois acentos da forma latina; tônica em á confirmada pelo usuário (D-7, Fase 2 revisada, item 3) |
| CASTELLOS | châteaux | `[tšatyáu̯s]` | (fora da medida) | ramo popular (castiaus); o francês moderno vem do ramo culto |
| CASTELLOS | châteaux | `[šatyáu̯(z)]` | (fora da medida) | ramo popular (castiaus); o francês moderno vem do ramo culto |
| CASTELLOS | châteaux | `[šatyọ́(z)]` | (fora da medida) | ramo popular (castiaus); o francês moderno vem do ramo culto |
| OCULOS | yeux | `[úǫl̦os]` (IVᵉ s.²) | `[úǫ̯l̮os]` | a skill escreveu o ditongo sem a marca de semivogal; a regra geral acrescentou |
| MANDUCARE | manger | `[mandži̯ę́re]` | (fora da medida) | fora da medida até o usuário conferir o livro (Fase 2 revisada, item 2); efeito de Bartsch escrito com glide antes da tônica; em VIGILARE (p. 145) o mesmo efeito é [vẹl̦íę̯re] (D-5) |
| MANDUCARE | manger | `[mandžị́ęr]` | (fora da medida) | fora da medida até o usuário conferir o livro (Fase 2 revisada, item 2); ị́ com ponto e ę sem glide; o paralelo de VIGILARE (p. 145) é [vẹl̦íẹ̯r] (D-5) |
| MANDUCARE | manger | `[mãndžị́ęr]` | (fora da medida) | fora da medida até o usuário conferir o livro (Fase 2 revisada, item 2); forma do XIᵉ s. com o mesmo ị́ e ę sem glide de [mandžị́ęr] |
| AMATUM | amé (AF; aimé é refeito por analogia) | — | — | a skill não dá a forma latina; o motor parte da forma latina do Collatinus |
| POTET | peut | `[púǫδet]` (VIᵉ s.) | `[púǫ̯δet]` | a skill escreveu o ditongo sem a marca de semivogal; a regra geral acrescentou |
| POTET | peut | `[púǫθt]` (VIIᵉ s.) | `[púǫ̯θt]` | a skill escreveu o ditongo sem a marca de semivogal; a regra geral acrescentou |
| POTET | peut | — | — | a skill não dá a forma latina; o motor parte da forma latina do Collatinus |
| AUCELLOS | oiseaux | `[wẹdzyáu̯s]` | (fora da medida) | ramo popular (oisiaus); o francês moderno vem do ramo culto |
| AUCELLOS | oiseaux | `[wazyáu̯(z)]` | (fora da medida) | ramo popular (oisiaus); o francês moderno vem do ramo culto |
| AUCELLOS | oiseaux | `[wazyọ́z]` | (fora da medida) | ramo popular (oisiaus); o francês moderno vem do ramo culto |
| AUCELLOS | oiseaux | `[wa]` | (fora da medida) | som citado no comentário, não é forma da palavra |
| CIVITATEM | cité | `[kiβẹ́táte]` (IIIᵉ s.) | `[kiβẹtáte]` | grafia com dois acentos; tônica em á, decisão do usuário (D-7, Fase 2) |
| CIVITATEM | cité | `[kivẹ́táte]` (IIIᵉ s.) | `[kivẹtáte]` | grafia com dois acentos; tônica em á, decisão do usuário (D-7, Fase 2) |
| CIVITATEM | cité | `[țsiftáęδə]` | (fora da medida) | fora da medida até o usuário conferir o livro (Fase 2 revisada, item 2); ə final no VIᵉ s.; o cap. 2 (tabela, l. 91) faz -e final cair no VIIᵉ s. sem passar por ə; NEPOTEM tem [nẹvọ́δe] no VIᵉ s. |
| CIVITATEM | cité | `[țsiftę̄́δə]` | (fora da medida) | fora da medida até o usuário conferir o livro (Fase 2 revisada, item 2); mesmo ə antes da queda de -e no VIIᵉ s.; o cap. 2 (l. 91) dá -e > Ø direto |

## 2. Validação (65 fichas): pronúncia de hoje, do Wiktionnaire

Notação: \…\ é a pronúncia do dicionário (API); depois da seta, a mesma na notação do projeto. "Contaminada" = a palavra já apareceu como exemplo nas regras ou no código de verificação; os totais dela saem separados.

| # | Palavra latina | Francês | Pronúncia | Fonte | Contaminada | Motivo da dúvida |
|---|---|---|---|---|---|---|
| 12 | CALUMNIAM | challenge | \tʃa.lɛndʒ\ ou \ʃa.lɑ̃ʒ\ → [tšalę́ndž] ou [šalã́ž] | [link](https://fr.wiktionary.org/wiki/challenge) | sim | FORA DA MEDIDA: decisão do usuário (Fase 2 revisada, item 4): challenge é empréstimo do inglês e chalonge não tem página; SEM ALVO: a palavra moderna é empréstimo do inglês, não descende do étimo; palavra escolhida à mão: o índice dá CHALONGE, CHALLENGE; as duas são consultadas; a palavra de hoje veio do inglês, não do latim por via oral; o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 1 | ADJUTARE | aider | \e.de\ ou \ɛ.de\ → [ẹdẹ́] ou [ędẹ́] | [link](https://fr.wiktionary.org/wiki/aider) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 4 | ANIMAM | âme | \ɑm\ ou \am\ → [ấm] ou [ám] | [link](https://fr.wiktionary.org/wiki/%C3%A2me) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 6 | BASIARE | baiser | \bɛ.ze\ → [bęzẹ́] | [link](https://fr.wiktionary.org/wiki/baiser) | sim | a página tem outra(s) pronúncia(s) de outro verbete, não usadas: \be.ze\ |
| 7 | *BASSIARE | baisser | \be.se\ ou \bɛ.se\ → [bẹsẹ́] ou [bęsẹ́] | [link](https://fr.wiktionary.org/wiki/baisser) | sim | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *); o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 8 | BÓNUM | bon | \bɔ̃\ → [bǫ̃́] | [link](https://fr.wiktionary.org/wiki/bon) | sim | a página tem outra(s) pronúncia(s) de outro verbete, não usadas: \ba.ta.jɔ̃\ |
| 9 | CABALLICANTEM | chevauchant | \ʃə.vɔ.ʃɑ̃\ ou \ʃvɔ.ʃɑ̃\ → [še̥vǫšã́] ou [švǫšã́] | [link](https://fr.wiktionary.org/wiki/chevauchant) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto; a página tem outra(s) pronúncia(s) de outro verbete, não usadas: \ʃə.vo.ʃɑ̃\ |
| 10 | CABALLOS | chevaux | \ʃə.vo\ ou \ʃfo\ → [še̥vọ́] ou [šfọ́] | [link](https://fr.wiktionary.org/wiki/chevaux) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 13 | CAPILLOS | cheveux | \ʃə.vø\ ou \ʃfø\ → [še̥vœ̣́] ou [šfœ̣́] | [link](https://fr.wiktionary.org/wiki/cheveux) | não | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 21 | *CORRUPTIATUS | courroucé | \ku.ʁu.se\ → [kuRusẹ́] | [link](https://fr.wiktionary.org/wiki/courrouc%C3%A9) | sim | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *); o francês de hoje não é a forma que o som daria: a palavra foi refeita imitando outra (índice, ficha 21: analogia *corruptiat > corroce) |
| 27 | FUSIÓNEM | foison | \fwa.zɔ̃\ → [fwazǫ̃́] | [link](https://fr.wiktionary.org/wiki/foison) | não | o dicionário marca a palavra como antiga ou literária |
| 30 | GENTEM | gent | \ʒɑ̃\ ou \ʒɑ̃t\ → [žã́] ou [žã́t] | [link](https://fr.wiktionary.org/wiki/gent) | sim | o dicionário marca a palavra como antiga ou literária; o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 32 | *GENUCULOS | genoux | \ʒə.nu\ → [že̥nú] | [link](https://fr.wiktionary.org/wiki/genoux) | não | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *) |
| 39 | JOCATUM | joué | \ʒwe\ ou \ʒu.e\ → [žwẹ́] ou [žuẹ́] | [link](https://fr.wiktionary.org/wiki/jou%C3%A9) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 41 | LAUDARE | louer | \lwe\ ou \lu.e\ → [lwẹ́] ou [luẹ́] | [link](https://fr.wiktionary.org/wiki/louer) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 43 | MACULAM | maille | \mɑj\ → [mấy] ou [máy] | [link](https://fr.wiktionary.org/wiki/maille) | sim | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 46 | MEDIUM | mi- | \mi\ → [mí] | [link](https://fr.wiktionary.org/wiki/mi-) | sim | palavra escolhida à mão: a página mi do Wiktionnaire é a nota musical (etimologia: Hino de São João Batista), não descende de MEDIUM; consulto o prefixo mi- |
| 51 | NAUSEAM | noise | \nwaz\ → [nwáz] | [link](https://fr.wiktionary.org/wiki/noise) | não | o dicionário marca a palavra como antiga ou literária; a página tem outra(s) pronúncia(s) de outro verbete, não usadas: \nɔjz\ |
| 52 | NEGARE | nier | \nje\ → [nyẹ́] | [link](https://fr.wiktionary.org/wiki/nier) | sim | o francês de hoje não é a forma que o som daria: a palavra foi refeita imitando outra (índice, ficha 52: refeito em nier) |
| 54 | NIGRUM | noir | \nwaʁ\ ou \nwɑʁ\ → [nwáR] ou [nwấR] | [link](https://fr.wiktionary.org/wiki/noir) | não | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 59 | PACARE | payer | \pe.je\ ou \pɛ.je\ → [pẹyẹ́] ou [pęyẹ́] | [link](https://fr.wiktionary.org/wiki/payer) | não | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 67 | PRECARE | prier | \pʁi.je\ → [pRiyẹ́] | [link](https://fr.wiktionary.org/wiki/prier) | sim | palavra escolhida à mão: o índice (ficha 67) diz: refeito em prier (XIVᵉ s.); o francês de hoje não é a forma que o som daria: a palavra foi refeita imitando outra (índice, ficha 67: refeito em prier (XIVᵉ s.)) |
| 69 | PREHENSIÓNEM | prison | \pʁi.zɔ̃\ → [pRizǫ̃́] | [link](https://fr.wiktionary.org/wiki/prison) | sim | o francês de hoje não é a forma que o som daria: a palavra foi refeita imitando outra (índice, ficha 69: e inicial > i por analogia com pris/prīsī) |
| 71 | *PROPEANUM | prochain | \pʁɔ.ʃɛ̃\ → [pRǫšę̃́] | [link](https://fr.wiktionary.org/wiki/prochain) | não | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *) |
| 80 | SERVIENTEM | sergent | \sɛʁ.ʒɑ̃\ → [sęRžã́] | [link](https://fr.wiktionary.org/wiki/sergent) | não | a página tem outra(s) pronúncia(s) de outro verbete, não usadas: \sɛʁʒ\ |
| 81 | SÉRVUM | serf | \sɛʁf\ ou \sɛʁ\ → [sę́Rf] ou [sę́R] | [link](https://fr.wiktionary.org/wiki/serf) | não | o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 82 | *SUNNIU | soin | \swɛ̃\ → [swę̃́] | [link](https://fr.wiktionary.org/wiki/soin) | sim | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *) |
| 83 | *TALIATU | taillé | \tɑ.je\ → [tâyẹ́] ou [tayẹ́] | [link](https://fr.wiktionary.org/wiki/taill%C3%A9) | sim | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *); o dicionário dá mais de uma pronúncia; todas valem como acerto |
| 85 | *USTIUM | huis | \ɥi\ → [ẅí] | [link](https://fr.wiktionary.org/wiki/huis) | sim | a palavra latina não está escrita em nenhum texto (é reconstruída, por isso tem *); o dicionário marca a palavra como antiga ou literária |
| 3 | AMICUM | ami | \a.mi\ → [amí] | [link](https://fr.wiktionary.org/wiki/ami) | sim | — |
| 11 | CAELUM | ciel | \sjɛl\ → [syę́l] | [link](https://fr.wiktionary.org/wiki/ciel) | sim | — |
| 16 | CLARITATEM | clarté | \klaʁ.te\ → [klaRtẹ́] | [link](https://fr.wiktionary.org/wiki/clart%C3%A9) | sim | — |
| 17 | CLAVUM | clou | \klu\ → [klú] | [link](https://fr.wiktionary.org/wiki/clou) | sim | — |
| 18 | COMMEATUM | congé | \kɔ̃.ʒe\ → [kǫ̃žẹ́] | [link](https://fr.wiktionary.org/wiki/cong%C3%A9) | não | — |
| 20 | CORIUM | cuir | \kɥiʁ\ → [kẅíR] | [link](https://fr.wiktionary.org/wiki/cuir) | não | — |
| 23 | CUNEUM | coin | \kwɛ̃\ → [kwę̃́] | [link](https://fr.wiktionary.org/wiki/coin) | sim | — |
| 24 | DIURNOS | jours | \ʒuʁ\ → [žúR] | [link](https://fr.wiktionary.org/wiki/jours) | sim | — |
| 25 | DULCIAM | douce | \dus\ → [dús] | [link](https://fr.wiktionary.org/wiki/douce) | sim | — |
| 26 | FACTUS | faits | \fɛ\ → [fę́] | [link](https://fr.wiktionary.org/wiki/faits) | não | — |
| 28 | GAMBAM | jambe | \ʒɑ̃b\ → [žã́b] | [link](https://fr.wiktionary.org/wiki/jambe) | sim | — |
| 29 | GAUDIAM | joie | \ʒwa\ → [žwá] | [link](https://fr.wiktionary.org/wiki/joie) | não | — |
| 31 | GENTILES | gentils | \ʒɑ̃.ti\ → [žãtí] | [link](https://fr.wiktionary.org/wiki/gentils) | sim | — |
| 33 | GLACIAM | glace | \ɡlas\ → [glás] | [link](https://fr.wiktionary.org/wiki/glace) | sim | — |
| 34 | HONÓREM | honneur | \ɔ.nœʁ\ → [ǫnœ̨́R] | [link](https://fr.wiktionary.org/wiki/honneur) | sim | — |
| 37 | INSIGNIAS | enseignes | \ɑ̃.sɛɲ\ → [ãsę́n̮] | [link](https://fr.wiktionary.org/wiki/enseignes) | sim | — |
| 38 | ITERUM | erre | \ɛʁ\ → [ę́R] | [link](https://fr.wiktionary.org/wiki/erre) | não | — |
| 40 | JUXTARE | jouter | \ʒu.te\ → [žutẹ́] | [link](https://fr.wiktionary.org/wiki/jouter) | não | — |
| 47 | MELIUS | mieux | \mjø\ → [myœ̣́] | [link](https://fr.wiktionary.org/wiki/mieux) | sim | — |
| 48 | MERCATUM | marché | \maʁ.ʃe\ → [maRšẹ́] | [link](https://fr.wiktionary.org/wiki/march%C3%A9) | sim | — |
| 49 | MÍTTERE | mettre | \mɛtʁ\ → [mę́tR] | [link](https://fr.wiktionary.org/wiki/mettre) | não | — |
| 50 | MONTANEAM | montagne | \mɔ̃.taɲ\ → [mǫ̃tán̮] | [link](https://fr.wiktionary.org/wiki/montagne) | não | — |
| 58 | OCULUM | œil | \œj\ → [œ̨́y] | [link](https://fr.wiktionary.org/wiki/%C5%93il) | sim | — |
| 60 | PALOS | pieux | \pjø\ → [pyœ̣́] | [link](https://fr.wiktionary.org/wiki/pieux) | não | — |
| 61 | PAUCUM | peu | \pø\ → [pœ̣́] | [link](https://fr.wiktionary.org/wiki/peu) | sim | — |
| 62 | PAVÓREM | peur | \pœʁ\ → [pœ̨́R] | [link](https://fr.wiktionary.org/wiki/peur) | sim | — |
| 63 | PETRAM | pierre | \pjɛʁ\ → [pyę́R] | [link](https://fr.wiktionary.org/wiki/pierre) | sim | — |
| 65 | PLAGAM | plaie | \plɛ\ → [plę́] | [link](https://fr.wiktionary.org/wiki/plaie) | não | — |
| 68 | PRECAT | prie | \pʁi\ → [pRí] | [link](https://fr.wiktionary.org/wiki/prie) | sim | — |
| 73 | PUNGIT | point | \pwɛ̃\ → [pwę̃́] | [link](https://fr.wiktionary.org/wiki/point) | sim | — |
| 74 | RATIONEM | raison | \ʁɛ.zɔ̃\ → [Ręzǫ̃́] | [link](https://fr.wiktionary.org/wiki/raison) | não | — |
| 75 | REFUSAT | ruse | \ʁyz\ → [Rǘz] | [link](https://fr.wiktionary.org/wiki/ruse) | não | — |
| 78 | SANCTUM | saint | \sɛ̃\ → [sę̃́] | [link](https://fr.wiktionary.org/wiki/saint) | sim | — |
| 84 | ÚNUM | un | \œ̃\ → [œ̨̃́] | [link](https://fr.wiktionary.org/wiki/un) | não | — |
| 86 | VICINUM | voisin | \vwa.zɛ̃\ → [vwazę̃́] | [link](https://fr.wiktionary.org/wiki/voisin) | não | — |
| 89 | VIRTÚTEM | vertu | \vɛʁ.ty\ → [vęRtǘ] | [link](https://fr.wiktionary.org/wiki/vertu) | não | — |

Total: 65 fichas; 64 com alvo; 1 sem alvo; 29 com alguma dúvida; 41 contaminadas; 1 fora da medida.
