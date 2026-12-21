# Forma latina de entrada (fichas/latim.json) — revisão

Gerado por `revisao/gerar_tabela_latim.py`. Fontes e regras: DECISOES.md D-12. Posição = índice da letra na grafia (0 = 1ª letra). Quantidade sem fonte = INCERTO; o motor a trata como breve (D-13).

## 3. Vogal sem quantidade em sílaba aberta (6)

| id | grupo | grafia | forma | forma do motor (INCERTO = breve) | literal da skill | tônica (fonte) | INCERTO | divergências abertas | decisões | dicionário ignorado antes de nasal + consoante |
|---|---|---|---|---|---|---|---|---|---|---|
| BASSIARE | validacao | bassiare | `[bassĭáre]` | `[băssĭắrĕ]` | `—` | skill ch10-vraies-palatalisations.md:48: *BASSIÁRE | a1, a5, e7 | — | — | — |
| CORRUPTIATUS | validacao | corruptiatus | `[korruptĭátus]` | `[kŏrrŭptĭắtŭs]` | `—` | skill ch09-consonnes-finales.md:53: *CORRUPTIÁTUS | o1, u4, a8, u10 | — | — | — |
| GENUCULOS | validacao | genuculos | `[gĕnúkulos]` | `[gĕnŭ́kŭlŏs]` | `—` | skill ch07-vocalisation-l-anteconsonantique.md:26: *GENÚCULOS | u3, u5, o7 | — | — | — |
| JUXTARE | validacao | juxtare | `[yukstáre]` | `[yŭkstắrĕ]` | `—` | skill ch11-fausses-palatalisations.md:32: JUXTÁRE | u1, a4, e6 | — | — | — |
| PROPEANUM | validacao | propeanum | `[prŏpĕánum]` | `[prŏpĕắnŭm]` | `—` | skill ch06-nasalisation.md:31: *PROPEÁNU | a5, u7 | — | — | — |
| TALIATU | validacao | taliatu | `[tālĭátu]` | `[tālĭắtŭ]` | `—` | skill ch10-vraies-palatalisations.md:39: *TALIÁTU | a4, u6 | — | — | — |

## 4. Vogal sem quantidade só em sílaba fechada ou final (47)

| id | grupo | grafia | forma | forma do motor (INCERTO = breve) | literal da skill | tônica (fonte) | INCERTO | divergências abertas | decisões | dicionário ignorado antes de nasal + consoante |
|---|---|---|---|---|---|---|---|---|---|---|
| SACRAMENTUM | construcao | sacramentum | `[săkrāméntŭm]` | `[săkrāmĕ́ntŭm]` | `[sakraméntŭm]` | decisão do usuário: como está (aprovação da Fase 2, item 4) | e6 | — | como está (aprovação da Fase 2, item 4) | — |
| VIDERE | construcao | videre | `[wĭdḗre]` | `[wĭdḗrĕ]` | `[wĭdḗre]` | skill pp. 25–26: [wĭdḗre] | e5 | — | — | — |
| VOLERE | construcao | volere | `[wŏlḗre]` | `[wŏlḗrĕ]` | `[wolḗre]` | skill pp. 38–39: [wolḗre] | e5 | — | — | — |
| PLACERE | construcao | placere | `[plăkḗre]` | `[plăkḗrĕ]` | `[plakḗre]` | skill p. 54: [plakḗre] | e6 | — | — | — |
| INFANTEM | construcao | infantem | `[ĭnfántĕm]` | `[ĭnfắntĕm]` | `[ĭ́nfántem]` | decisão do usuário: tônica em á: decisão do usuário (D-7, Fase 2) | a3 | — | tônica em á: decisão do usuário (D-7, Fase 2); ĭ da skill (p. 73) (aprovação da Fase 2, item 4) | i0: longa; a3: longa |
| AMANT | construcao | amant | `[ắmant]` | `[ắmănt]` | `[ámant]` | skill pp. 80–81: [ámant] | a2 | — | — | — |
| CASTELLOS | construcao | castellos | `[kastéllos]` | `[kăstĕ́llŏs]` | `[kastéllos]` | skill pp. 94–95: [kastéllos] | a1, e4, o7 | — | — | — |
| MANDUCARE | construcao | manducare | `[mandūkā́re]` | `[măndūkā́rĕ]` | `[mandūkáre]` | skill pp. 107–108: [mandūkáre] | a1, e8 | — | — | — |
| AMATUM | construcao | amatum | `[ămā́tum]` | `[ămā́tŭm]` | `—` | skill ch09-consonnes-finales.md:21: AMÁTU | u4 | — | — | — |
| POTET | construcao | potet | `[pŏ́tet]` | `[pŏ́tĕt]` | `—` | skill ch01-notions-de-base.md:67: *PŎ́TET | e3 | — | — | — |
| AUCELLOS | construcao | aucellos | `[au̯kĕ́llos]` | `[au̯kĕ́llŏs]` | `[au̯kĕ́llos]` | skill pp. 130–131: [au̯kĕ́llos] | o6 | — | — | — |
| VIGILARE | construcao | vigilare | `[wĭgĭlā́re]` | `[wĭgĭlā́rĕ]` | `[wĭgĭláre]` | skill p. 145: [wĭgĭláre] | e7 | — | — | — |
| CONSILIUM | construcao | consilium | `[konsĭ́lĭŭm]` | `[kŏnsĭ́lĭŭm]` | `[konsĭ́lĭŭm]` | skill pp. 185–186: [konsĭ́lĭŭm] | o1 | — | — | o1: longa |
| ADJUTARE | validacao | adjutare | `[ădyūtā́re]` | `[ădyūtā́rĕ]` | `—` | skill ch02-voyelles-atones.md:19: ADJUTÁRE | e7 | — | — | — |
| BASIARE | validacao | basiare | `[bāsĭā́re]` | `[bāsĭā́rĕ]` | `—` | decisão do usuário: tônica no 2º a (aprovação da Fase 2, item 4) | e6 | — | tônica no 2º a (aprovação da Fase 2, item 4) | — |
| CABALLICANTEM | validacao | caballicantem | `[kăballĭkántem]` | `[kăbăllĭkắntĕm]` | `—` | skill ch10-vraies-palatalisations.md:23: CABALLICÁNTE | a3, a8, e11 | — | — | — |
| CABALLOS | validacao | caballos | `[kăbállōs]` | `[kăbắllōs]` | `—` | skill ch04-evolutions-conditionnees-yod-palatales.md:67: CABÁLLOS | a3 | — | — | — |
| CAPILLOS | validacao | capillos | `[kăpíllōs]` | `[kăpĭ́llōs]` | `—` | skill ch04-evolutions-conditionnees-yod-palatales.md:32: CAPÍLLOS | i3 | — | — | — |
| COMMEATUM | validacao | commeatum | `[kommĕā́tŭm]` | `[kŏmmĕā́tŭm]` | `—` | skill ch11-fausses-palatalisations.md:19: COMMEÁTU | o1 | — | — | — |
| DIURNOS | validacao | diurnos | `[dĭúrnōs]` | `[dĭŭ́rnōs]` | `—` | skill ch11-fausses-palatalisations.md:14: DIÚRNOS | u2 | — | — | — |
| DULCIAM | validacao | dulciam | `[dúlkĭam]` | `[dŭ́lkĭăm]` | `—` | skill ch10-vraies-palatalisations.md:18: DÚLCĬA | u1, a5 | — | — | — |
| FACTUS | validacao | factus | `[fáktŭs]` | `[fắktŭs]` | `—` | skill ch11-fausses-palatalisations.md:32: FÁCTUS | a1 | — | -ŭs (aprovação da Fase 2, item 4) | — |
| GAMBAM | validacao | gambam | `[gámbăm]` | `[gắmbăm]` | `—` | skill ch10-vraies-palatalisations.md:22: GÁMBA | a1 | — | — | — |
| GAUDIAM | validacao | gaudiam | `[gáu̯dĭam]` | `[gáu̯dĭăm]` | `—` | decisão do usuário: como está (aprovação da Fase 2, item 4) | a5 | — | como está (aprovação da Fase 2, item 4) | — |
| GENTEM | validacao | gentem | `[géntĕm]` | `[gĕ́ntĕm]` | `—` | skill ch10-vraies-palatalisations.md:21: GÉNTE | e1 | — | — | e1: longa |
| GENTILES | validacao | gentiles | `[gentī́lēs]` | `[gĕntī́lēs]` | `—` | skill ch07-vocalisation-l-anteconsonantique.md:27: GENTÍLES | e1 | — | — | — |
| GLACIAM | validacao | glaciam | `[glắkĭam]` | `[glắkĭăm]` | `—` | skill ch10-vraies-palatalisations.md:18: GLÁCĬA | a5 | — | — | — |
| INSIGNIAS | validacao | insignias | `[insíṅnĭas]` | `[ĭnsĭ́ṅnĭăs]` | `—` | skill ch10-vraies-palatalisations.md:34: INSÍGNĬAS | i0, i3, a7 | — | — | i0: longa |
| JOCATUM | validacao | jocatum | `[yŏkā́tum]` | `[yŏkā́tŭm]` | `—` | skill ch08-consonnes-intervocaliques.md:32: JOCÁTU | u5 | — | — | — |
| LAUDARE | validacao | laudare | `[lau̯dā́re]` | `[lau̯dā́rĕ]` | `—` | decisão do usuário: como está (aprovação da Fase 2, item 4) | e6 | — | como está (aprovação da Fase 2, item 4) | — |
| MELIUS | validacao | melius | `[mĕ́lĭus]` | `[mĕ́lĭŭs]` | `—` | skill ch04-evolutions-conditionnees-yod-palatales.md:20: MÉLĬUS | u4 | — | — | — |
| MITTERE | validacao | mittere | `[mĭ́ttĕre]` | `[mĭ́ttĕrĕ]` | `—` | skill ch01-notions-de-base.md:64: MĬ́TTĔRE | e6 | — | ĕ (ch01:64 e Gaffiot), não ē do reference-guide:135 (aprovação da Fase 2, item 4) | — |
| MONTANEAM | validacao | montaneam | `[montā́nĕam]` | `[mŏntā́nĕăm]` | `—` | skill ch10-vraies-palatalisations.md:29: MONTÁNĔA | o1, a7 | — | — | — |
| NEGARE | validacao | negare | `[nĕgā́re]` | `[nĕgā́rĕ]` | `—` | skill ch11-fausses-palatalisations.md:27: NEGÁRE | e5 | — | — | — |
| PACARE | validacao | pacare | `[pākā́re]` | `[pākā́rĕ]` | `—` | skill ch11-fausses-palatalisations.md:28: PACÁRE | e5 | — | — | — |
| PRECARE | validacao | precare | `[prĕkā́re]` | `[prĕkā́rĕ]` | `—` | skill ch05-diphtongues-triphtongues-coalescence.md:43: PRECÁRE | e6 | — | — | — |
| PRECAT | validacao | precat | `[prĕ́kat]` | `[prĕ́kăt]` | `—` | skill ch09-consonnes-finales.md:21: PRÉCAT | a4 | — | — | — |
| PREHENSIONEM | validacao | prehensionem | `[prĕhensĭṓnĕm]` | `[prĕhĕnsĭṓnĕm]` | `—` | skill ch13-exercices-de-synthese.md:7: PREHENSIÓNEM | e4 | — | — | e4: longa |
| PUNGIT | validacao | pungit | `[púṅgit]` | `[pŭ́ṅgĭt]` | `—` | skill ch10-vraies-palatalisations.md:32: PÚNGIT | u1, i4 | — | — | — |
| REFUSAT | validacao | refusat | `[rĕfū́sat]` | `[rĕfū́săt]` | `—` | skill ch08-consonnes-intervocaliques.md:33: REFÚSAT | a5 | — | — | — |
| SANCTUM | validacao | sanctum | `[sáṅktŭm]` | `[sắṅktŭm]` | `—` | skill ch10-vraies-palatalisations.md:33: SÁNCTU | a1 | — | — | a1: longa |
| SERVIENTEM | validacao | servientem | `[serwĭéntem]` | `[sĕrwĭĕ́ntĕm]` | `—` | skill ch11-fausses-palatalisations.md:18: SERVIÉNTE | e1, e5, e8 | — | — | — |
| SERVUM | validacao | servum | `[sérwŭm]` | `[sĕ́rwŭm]` | `—` | skill reference-guide.md:125: SÉRVU | e1 | — | — | — |
| SUNNIU | validacao | sunniu | `[súnnĭu]` | `[sŭ́nnĭŭ]` | `—` | skill ch06-nasalisation.md:75: *SÚNNIU | u1, u5 | — | — | — |
| UNUM | validacao | unum | `[ū́num]` | `[ū́nŭm]` | `—` | skill ch06-nasalisation.md:69: ÚNU | u2 | — | — | — |
| USTIUM | validacao | ustium | `[ústĭum]` | `[ŭ́stĭŭm]` | `—` | skill ch05-diphtongues-triphtongues-coalescence.md:52: ÚSTĬU | u0, u4 | — | — | — |
| VIRTUTEM | validacao | virtutem | `[wirtū́tĕm]` | `[wĭrtū́tĕm]` | `—` | skill ch02-voyelles-atones.md:74: VIRTÚTE | i1 | — | — | — |

## 5. Tudo com fonte (36)

| id | grupo | grafia | forma | forma do motor (INCERTO = breve) | literal da skill | tônica (fonte) | INCERTO | divergências abertas | decisões | dicionário ignorado antes de nasal + consoante |
|---|---|---|---|---|---|---|---|---|---|---|
| PROBAM | construcao | probam | `[prŏ́băm]` | `[prŏ́băm]` | `[prŏ́bam]` | skill p. 35: [prŏ́bam] | — | — | — | — |
| NOCTEM | construcao | noctem | `[nŏ́ktĕm]` | `[nŏ́ktĕm]` | `[nŏ́ktem]` | skill pp. 49–50: [nŏ́ktem] | — | — | — | — |
| POSTIUS | construcao | postius | `[pŏ́stĭŭs]` | `[pŏ́stĭŭs]` | `[pŏ́stĭŭs]` | skill pp. 62–63: [pŏ́stĭŭs] | — | — | — | — |
| LOCUM | construcao | locum | `[lŏ́kŭm]` | `[lŏ́kŭm]` | `[lŏ́kŭm]` | skill pp. 66–67: [lŏ́kŭm] | — | — | — | — |
| PUNCTUM | construcao | punctum | `[pŭ́ṅktŭm]` | `[pŭ́ṅktŭm]` | `[pŭ́ṅktŭm]` | skill pp. 87–88: [pŭ́ṅktŭm] | — | — | ŭ da skill (pp. 87–88) (aprovação da Fase 2, item 4) | u1: longa |
| OCULOS | construcao | oculos | `[ŏ́kŭlōs]` | `[ŏ́kŭlōs]` | `[ŏ́kŭlos]` | skill pp. 100–101: [ŏ́kŭlos] | — | — | — | — |
| NEPOTEM | construcao | nepotem | `[nĕpṓtĕm]` | `[nĕpṓtĕm]` | `[nepótem]` | skill p. 110: [nepótem] | — | — | — | — |
| SAPIATIS | construcao | sapiatis | `[săpĭắtĭs]` | `[săpĭắtĭs]` | `[sapĭắtĭs]` | decisão do usuário: tônica no a, mantida a forma da skill [sapĭắtĭs] (aprovação da Fase 2, item 4) | — | — | tônica no a, mantida a forma da skill [sapĭắtĭs] (aprovação da Fase 2, item 4) | — |
| COXAS | construcao | coxas | `[kŏ́ksās]` | `[kŏ́ksās]` | `[kŏ́ksas]` | skill pp. 170–171: [kŏ́ksas] | — | — | — | — |
| NUMERUM | construcao | numerum | `[nŭ́mĕrŭm]` | `[nŭ́mĕrŭm]` | `[nŭ́mĕrŭm]` | skill p. 180: [nŭ́mĕrŭm] | — | — | — | — |
| CIVITATEM | construcao | civitatem | `[kīwĭtā́tĕm]` | `[kīwĭtā́tĕm]` | `[kīwĭtátem]` | skill pp. 184–185: [kīwĭtátem] | — | — | — | — |
| AMICUM | validacao | amicum | `[ămī́kŭm]` | `[ămī́kŭm]` | `—` | skill ch08-consonnes-intervocaliques.md:32: AMÍCU | — | — | — | — |
| ANIMAM | validacao | animam | `[ắnĭmăm]` | `[ắnĭmăm]` | `—` | skill ch01-notions-de-base.md:23: ÁNĬMA | — | — | — | — |
| BONUM | validacao | bonum | `[bŏ́nŭm]` | `[bŏ́nŭm]` | `—` | skill ch06-nasalisation.md:24: BÓNU | — | — | — | — |
| CAELUM | validacao | caelum | `[káe̯lŭm]` | `[káe̯lŭm]` | `—` | skill ch01-notions-de-base.md:84: CÁE̯LU | — | — | — | — |
| CLARITATEM | validacao | claritatem | `[klārĭtā́tĕm]` | `[klārĭtā́tĕm]` | `—` | decisão do usuário: como está: penúltima longa (aprovação da Fase 2, item 4) | — | — | como está: penúltima longa (aprovação da Fase 2, item 4) | — |
| CLAVUM | validacao | clavum | `[klā́wŭm]` | `[klā́wŭm]` | `—` | skill ch02-voyelles-atones.md:28: CLÁVU | — | — | — | — |
| CORIUM | validacao | corium | `[kŏ́rĭŭm]` | `[kŏ́rĭŭm]` | `—` | skill ch04-evolutions-conditionnees-yod-palatales.md:22: CÓRĬU | — | — | — | — |
| CUNEUM | validacao | cuneum | `[kŭ́nĕŭm]` | `[kŭ́nĕŭm]` | `—` | skill ch06-nasalisation.md:33: CÚNEU | — | — | — | — |
| FUSIONEM | validacao | fusionem | `[fūsĭṓnĕm]` | `[fūsĭṓnĕm]` | `—` | skill ch10-vraies-palatalisations.md:47: FŪSIÓNE | — | — | — | — |
| HONOREM | validacao | honorem | `[hŏnṓrĕm]` | `[hŏnṓrĕm]` | `—` | skill reference-guide.md:131: HONÓRE | — | — | — | — |
| ITERUM | validacao | iterum | `[ĭ́tĕrŭm]` | `[ĭ́tĕrŭm]` | `—` | skill ch12-phenomenes-consonantiques-divers.md:23: ÍTERU | — | — | — | — |
| MACULAM | validacao | maculam | `[mắkŭlăm]` | `[mắkŭlăm]` | `—` | skill ch10-vraies-palatalisations.md:40: MÁCŬLA | — | — | — | — |
| MEDIUM | validacao | medium | `[mĕ́dĭŭm]` | `[mĕ́dĭŭm]` | `—` | skill ch04-evolutions-conditionnees-yod-palatales.md:19: MÉDĬU | — | — | — | — |
| MERCATUM | validacao | mercatum | `[mĕrkā́tŭm]` | `[mĕrkā́tŭm]` | `—` | skill ch02-voyelles-atones.md:51: MERCÁTU | — | — | — | — |
| NAUSEAM | validacao | nauseam | `[náu̯sĕăm]` | `[náu̯sĕăm]` | `—` | decisão do usuário: como está (aprovação da Fase 2, item 4) | — | — | como está (aprovação da Fase 2, item 4) | — |
| NIGRUM | validacao | nigrum | `[nĭ́grŭm]` | `[nĭ́grŭm]` | `—` | skill ch11-fausses-palatalisations.md:31: NÍGRU | — | — | — | — |
| OCULUM | validacao | oculum | `[ŏ́kŭlŭm]` | `[ŏ́kŭlŭm]` | `—` | skill ch02-voyelles-atones.md:86: ÓCŬLU | — | — | — | — |
| PALOS | validacao | palos | `[pā́lōs]` | `[pā́lōs]` | `—` | skill ch07-vocalisation-l-anteconsonantique.md:22: PÁLOS | — | — | — | — |
| PAUCUM | validacao | paucum | `[páu̯kŭm]` | `[páu̯kŭm]` | `—` | skill ch02-voyelles-atones.md:28: PÁU̯CU | — | — | — | — |
| PAVOREM | validacao | pavorem | `[păwṓrĕm]` | `[păwṓrĕm]` | `—` | skill ch02-voyelles-atones.md:71: PAVÓRE | — | — | — | — |
| PETRAM | validacao | petram | `[pĕ́trăm]` | `[pĕ́trăm]` | `—` | skill ch08-consonnes-intervocaliques.md:31: PÉTRA | — | — | — | — |
| PLAGAM | validacao | plagam | `[plā́găm]` | `[plā́găm]` | `—` | skill ch11-fausses-palatalisations.md:27: PLÁGA | — | — | — | — |
| RATIONEM | validacao | rationem | `[rătĭṓnĕm]` | `[rătĭṓnĕm]` | `—` | skill ch04-evolutions-conditionnees-yod-palatales.md:13: RATĬÓNE | — | — | — | — |
| VICINUM | validacao | vicinum | `[wīkī́nŭm]` | `[wīkī́nŭm]` | `—` | skill ch06-nasalisation.md:68: VICÍNU | — | — | — | — |
| CAUSA | negativo | causa | `[káu̯să]` | `[káu̯să]` | `—` | skill ch01-notions-de-base.md:85: CÁU̯SA | — | — | -ă (aprovação da Fase 2, item 4) | — |
