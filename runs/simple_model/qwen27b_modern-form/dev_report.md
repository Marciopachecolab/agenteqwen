# 03_modern-form — dev

Model `qwen/qwen3.8-27b`, prompt `v2`, last run 2026-12-02T16:09:24+00:00.

Change from `01_ipa-conversion`: the modern French word is added to the prompt (prompt v2), e.g. regem > rei (français moderne : roi)

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 1/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.03 |
| model steps that are right, exact (precision) | 0.04 |
| order (words with 2+ steps found) | 1.00 |
| dates | 0.75 |
| weighted score: etymon / steps | 0.16 / 0.09 |

Errors (number of model steps with each tag): unrelated 44, stress 17, missing_chars 17, substituted_chars 13, diacritic 9, extra_chars 4, missing_brackets 3, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✗ | 0/13 | 0/6 | – | ✗ | – | stress, substituted_chars, diacritic |
| bonitate > bonté | ✗ | 1/15 | 1/10 | – | ✓ | 1.00 | missing_chars, stress, diacritic |
| pugnos > poinz | ✗ | 0/17 | 0/9 | – | ✗ | – | unrelated, diacritic, stress |
| regem > rei | ✗ | 2/11 | 2/9 | 1.00 | ✓ | 0.50 | missing_chars, unrelated, wrong_date |
| peccatos > pechiez | ✗ | 0/24 | 0/12 | – | ✗ | – | unrelated, missing_chars, substituted_chars |
| cinerem > cendre | ✗ | 0/10 | 0/13 | – | ✗ | – | unrelated, missing_brackets, extra_chars |
| meliorem > meillor | ✗ | 0/12 | 0/10 | – | ✗ | – | unrelated |
| calidum > chaut | ✓ | 0/16 | 0/7 | – | ✗ | – | unrelated |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kã́tare] ← [ˈkɑ̃tare] | ✗ stress, substituted_chars:1, missing_chars:1 |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | | not found |
| 3 | [t̮antáre] | | not found |
| 4 | [t͜šantáre] | | not found |
| 5 | [t͜šantáęre] | | not found |
| 6 | [t͜šantę̄́re] | | not found |
| 7 | [tšantę̄́re] | | not found |
| 8 | [tšantę̄́r] | | not found |
| 9 | [tšãntę̄́r] | | not found |
| 10 | [tšãntẹ̄́r] | | not found |
| 11 | [šãntẹ́r] | | not found |
| 12 | [šãntẹ́] | | not found |
| 13 | [šãtẹ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [tšã́tare] ← [ˈtʃɑ̃tare] | 1: [kantáre] | stress, substituted_chars:3 |
| 2 | [šã́tare] ← [ˈʃɑ̃tare] | 1: [kantáre] | stress, substituted_chars:2, missing_chars:1 |
| 3 | [šã́te̥re̥] ← [ˈʃɑ̃tərə] | 11: [šãntẹ́r] | stress, diacritic:1, extra_chars:1, missing_chars:1 |
| 4 | [šã́de̥r] ← [ˈʃɑ̃dər] | 11: [šãntẹ́r] | stress, diacritic:1, substituted_chars:1, missing_chars:1 |
| 5 | [šã́de̥] ← [ʃɑ̃də] | 13: [šãtẹ́] | stress, diacritic:1, substituted_chars:1 |
| 6 | [šã́te̥] ← [ʃɑ̃tə] | 13: [šãtẹ́] | stress, diacritic:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonıdádē] ← [bonıˈdadeː] | ✗ quantity, substituted_chars:3 |
| 1 | [bǫnĭtátę] | | not found |
| 2 | [bǫnẹtā́tę] | | not found |
| 3 | [bǫntā́tę] | | not found |
| 4 | [bọntā́tę] | | not found |
| 5 | [bọntā́dę] | | not found |
| 6 | [bọntā́δę] | | not found |
| 7 | [bọntáęδę] | | not found |
| 8 | [bọntę̄́δę] | | not found |
| 9 | [bọntę̄́δ] | | not found |
| 10 | [bọntę̄́θ] | | not found |
| 11 | [bọntę̄́] | | not found |
| 12 | [bọntẹ̄́] | | not found |
| 13 | [bọ̃ntẹ̄́] | | not found |
| 14 | [bǫ̃ntẹ̄́] | | not found |
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃te] (step 10) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bonǫdẹ̄́] ← [bonɔdeː] | 12: [bọntẹ̄́] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 2 | [bonde] | 11: [bọntę̄́] | unrelated |
| 3 | [bond] | 11: [bọntę̄́] | unrelated |
| 4 | [bǫ̃́n] ← [bɔ̃n] | 14: [bǫ̃ntẹ̄́] | stress, missing_chars:2 |
| 5 | [bǫ̃nẹ́] ← [bɔ̃ne] | 14: [bǫ̃ntẹ̄́] | missing_chars:1 |
| 6 | [bǫ̃́n] ← [bɔ̃n] | 14: [bǫ̃ntẹ̄́] | stress, missing_chars:2 |
| 7 | [bǫ̃́] ← [bɔ̃] | 15: [bǫ̃tẹ́] | stress, missing_chars:2 |
| 8 | [bǫ̃́te̥] ← [bɔ̃tə] | 15: [bǫ̃tẹ́] | stress, diacritic:1 |
| 9 | [bǫ̃́] ← [bɔ̃] | 15: [bǫ̃tẹ́] | stress, missing_chars:2 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [pùgn̩os]>[punn̩õs]>[púnõs]>[pun]>[pũ̃s]>[põis]>[põinz]>[pę̃s] ← [pùgn̩os] > [punn̩õs] > [púnõs] > [pun] > [pũ̃s] > [põis] > [põinz] > [pɛ̃s] | ✗ stress, substituted_chars:2, extra_chars:50 |
| 1 | [pŭ́ṅnọs] | | not found |
| 2 | [pŭ́yn̮n̮ọs] | | not found |
| 3 | [pọ́yn̮n̮ọs] | | not found |
| 4 | [pọ́yn̮ọs] | | not found |
| 5 | [pọ́yn̮s] | | not found |
| 6 | [pọ́yn̮ts] | | not found |
| 7 | [pọ́i̯nts] | | not found |
| 8 | [pọ́ĩnts] | | not found |
| 9 | [pọ̃́ĩnts] | | not found |
| 10 | [pọ̃́ẹ̃nts] | | not found |
| 11 | [pṹẹ̃nts] | | not found |
| 12 | [pũẹ̃́nts] | | not found |
| 13 | [pwẹ̃́nts] | | not found |
| 14 | [pwẹ̃́ns] | | not found |
| 15 | [pwę̃́ns] | | not found |
| 16 | [pwę̃́n(s)] | | not found |
| 17 | [pwę̃́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pún̩nos] | 1: [pŭ́ṅnọs] | diacritic:2 |
| 2 | [punnõs] | 1: [pŭ́ṅnọs] | stress, diacritic:2 |
| 3 | [punnõ] | 1: [pŭ́ṅnọs] | stress, substituted_chars:2, missing_chars:1 |
| 4 | [pũõ] | 17: [pwę̃́] | unrelated |
| 5 | [põ] | 17: [pwę̃́] | unrelated |
| 6 | [põ̃s] | 17: [pwę̃́] | unrelated |
| 7 | [põinz] | 14: [pwẹ̃́ns] | unrelated |
| 8 | [põis] | 5: [pọ́yn̮s] | unrelated |
| 9 | [pę̃́z] ← [pɛ̃z] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [rẹ́̄gęm] ← [ˈreːɡɛm] | ✗ diacritic:2 |
| 1 | [rḗge] | | not found |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | [rẹ́y] ← [ˈrej] (step 3) | ✓ wrong_date |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | [Rwá] ← [ʁwa] (step 9) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [rẹ́̄ɣim] ← [ˈreːɣim] | 2: [rẹ́ge] | unrelated |
| 2 | [rẹ́̄y] ← [ˈreːj] | 4: [rẹ́y] |  |
| 4 | [rẹ́̄y] ← [ˈreːj] | 4: [rẹ́y] |  |
| 5 | [ẹ́y] ← [ˈej] | 4: [rẹ́y] | missing_chars:1 |
| 6 | [wẹ́̄] ← [ˈweː] | 8: [rwẹ́] | missing_chars:1 |
| 7 | [wẹ́] ← [ˈwe] | 8: [rwẹ́] | missing_chars:1 |
| 8 | [vę́] ← [ˈvɛ] | 9: [rwę́] | unrelated |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pekátos](accentsurlapénultième/a/brève;süllabation/pekatos/) ← [peˈkatos] (accent sur la pénultième /a/ brève ; syllabation /pe.kat.os/) | ✗ missing_brackets, stress, extra_chars:51 |
| 1 | [pẹkkā́tos] | | not found |
| 2 | [pẹkkā́dos] | | not found |
| 3 | [pẹkk̮ā́dos] | | not found |
| 4 | [pẹtt̮ā́dos] | | not found |
| 5 | [pẹtt͜šā́dos] | | not found |
| 6 | [pẹtt͜šáędos] | | not found |
| 7 | [pẹtt͜šíaędos] | | not found |
| 8 | [pẹtt͜šíęędos] | | not found |
| 9 | [pẹtt͜šíędos] | | not found |
| 10 | [pẹtt͜šíẹdos] | | not found |
| 11 | [pẹtt͜šiẹ́δos] | | not found |
| 12 | [pẹtt͜šíẹδs] | | not found |
| 13 | [pẹtt͜šíẹθs] | | not found |
| 14 | [pẹtt͜šíẹts] | | not found |
| 15 | [pẹttšíẹts] | | not found |
| 16 | [pẹtšíẹts] | | not found |
| 17 | [pe̥tšíẹts] / [pẹtšíẹts] | | not found |
| 18 | [pe̥tšiẹ́ts] / [pẹtšiẹ́ts] | | not found |
| 19 | [pe̥tšyẹ́ts] / [pẹtšyẹ́ts] | | not found |
| 20 | [pe̥šyẹ́s] / [pẹšyẹ́s] | | not found |
| 21 | [pe̥šyẹ́(z)] / [pẹšyẹ́(z)] | | not found |
| 22 | [pe̥š(y)ẹ́(z)] / [pẹš(y)ẹ́(z)] | | not found |
| 23 | [pœšẹ́(z)] / [pẹšẹ́(z)] | | not found |
| 24 | [pẹšẹ́(z)] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [pekáto] ← [peˈkato] | 1: [pẹkkā́tos] | substituted_chars:1, missing_chars:2 |
| 2 | [pekitọ́] ← [pekɪto] | 1: [pẹkkā́tos] | unrelated |
| 3 | [pekẹ́ito] ← [peˈkeito] | 1: [pẹkkā́tos] | stress, diacritic:1, substituted_chars:2, missing_chars:1 |
| 4 | [pekẹ́to] ← [peˈketo] | 1: [pẹkkā́tos] | substituted_chars:2, missing_chars:2 |
| 5 | [pesẹ́to] ← [peˈseto] | 23: [pœšẹ́(z)] | unrelated |
| 6 | [pesę́t] ← [peˈsɛt] | 23: [pœšẹ́(z)] | unrelated |
| 7 | [pesẹ́t] ← [peˈset] | 23: [pœšẹ́(z)] | unrelated |
| 8 | [pezé̥] ← [peˈzə] | 23: [pœšẹ́(z)] | unrelated |
| 9 | [pešẹ́] ← [peˈʃe] | 23: [pœšẹ́(z)] | substituted_chars:1, missing_chars:1 |
| 10 | [pẹ́š] ← [peʃ] | 23: [pẹšẹ́(z)] | stress, missing_chars:2 |
| 11 | [pešẹ́z] ← [peʃez] | 23: [pœšẹ́(z)] | substituted_chars:1 |
| 12 | [pe̥še]/[pe̥šẹ́z] ← [pəʃe] / [pəʃez] | 21: [pe̥šyẹ́(z)] | unrelated |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kinsęRęm]→[kinęRę́m] ← [kinsɛʁɛm] → [kinɛʁɛm] | ✗ stress, diacritic:2, substituted_chars:1, extra_chars:11 |
| 1 | [kẹ́nęrę] | | not found |
| 2 | [t͜sẹ́ndrę] | | not found |
| 3 | [tsẹ́ndrę] | | not found |
| 4 | [tsẹ́ndre̥] | | not found |
| 5 | [tsẹ̃́ndre̥] | | not found |
| 6 | [tsã́ndre̥] | | not found |
| 7 | [sã́ndre̥] | | not found |
| 8 | [sã́ndrœ] | | not found |
| 9 | [sã́drœ] | | not found |
| 10 | [sã́dR] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [kinsęrę́m] ← [kinsɛrɛm] | 1: [kẹ́nęrę] | stress, substituted_chars:1, extra_chars:2 |
| 2 | [tšinęrę́m] ← [tʃinɛrɛm] | 1: [kẹ́nęrę] | stress, substituted_chars:2, extra_chars:2 |
| 3 | [tšinaRa]→[tšina](m纳斯alperdú) ← [tʃinaʁa] → [tʃina] (m纳斯al perdu) | 3: [tsẹ́ndrę] | missing_brackets, unrelated |
| 4 | [tšinẹ́ɤ] ← [tʃineɤ] | 3: [tsẹ́ndrę] | unrelated |
| 5 | [šineɤ]→[šin](chutedu[e]post-tonetdú[ɤ]) ← [ʃineɤ] → [ʃin] (chute du [e] post-ton. et du [ɤ]) | 3: [tsẹ́ndrę] | missing_brackets, unrelated |
| 6 | [tšęn̮]→[tšęnn̮]→[tšę́n̮] ← [tʃɛɲ] → [tʃɛnɲ] → [tʃɛɲ] | 3: [tsẹ́ndrę] | unrelated |
| 7 | [tšę́nn̮] ← [tʃɛnɲ] | 1: [kẹ́nęrę] | unrelated |
| 8 | [tšendz]→[tšend](chutedú[z]) ← [tʃendz] → [tʃend] (chute du [z]) | 3: [tsẹ́ndrę] | missing_brackets, unrelated |
| 9 | [tšẹ́n] ← [tʃen] | 3: [tsẹ́ndrę] | unrelated |
| 10 | [tšen]→[tšen]→[tšẹ́n] ← [tʃen] → [tʃen] → [tʃen] | 3: [tsẹ́ndrę] | unrelated |
| 11 | [sen] | 10: [sã́dR] | unrelated |
| 12 | [sœn] | 10: [sã́dR] | unrelated |
| 13 | [sœ̣́n] ← [søn] | 10: [sã́dR] | unrelated |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [me.li.o.rem] | ✗ stress, extra_chars:8 |
| 1 | [melyṓre] | | not found |
| 2 | [meyl̮yọ́re] / [mel̮ọ́re] | | not found |
| 3 | [mẹyl̮yọ́re] / [mẹl̮ọ́re] | | not found |
| 4 | [mẹyl̮yọ́ure] / [mẹl̮ọ́ure] | | not found |
| 5 | [mẹl̮ọ́ur] | | not found |
| 6 | [mẹl̮ẹ́ur] | | not found |
| 7 | [męl̮œ̣́ur] | | not found |
| 8 | [męl̮œ̣́r] | | not found |
| 9 | [męl̮œ̣́r] / [męyœ̣́r] | | not found |
| 10 | [męl̮œ̣́] | | not found |
| 11 | [męl̮œ̨́R] | | not found |
| 12 | [męyœ̨́R] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [miǫ́rm] ← [miɔrm] | 1: [melyṓre] | unrelated |
| 2 | [miǫ́r] ← [miɔr] | 5: [mẹl̮ọ́ur] | unrelated |
| 3 | [mišǫ́r] ← [miʃɔr] | 5: [mẹl̮ọ́ur] | unrelated |
| 4 | [mešǫ́r] ← [meʃɔr] | 1: [melyṓre] | unrelated |
| 5 | [metšǫ́r] ← [metʃɔr] | 1: [melyṓre] | unrelated |
| 6 | [mešǫ́r] ← [meʃɔr] | 1: [melyṓre] | unrelated |
| 7 | [męšǫ́r] ← [mɛʃɔr] | 7: [męl̮œ̣́ur] | unrelated |
| 8 | [męšọ́] ← [mɛʃo] | 8: [męl̮œ̣́r] | unrelated |
| 9 | [męyọ́] ← [mɛjo] | 8: [męl̮œ̣́r] | unrelated |
| 10 | [męyǫ́] ← [mɛjɔ] | 8: [męl̮œ̣́r] | unrelated |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | [ká̄lidum] ← [ˈkaːlidum] | ✓ |
| 1 | [kálĭdŭ(m)] | | not found |
| 2 | [kál(ĭ)dŭ] | | not found |
| 3 | [káłdŭ] | | not found |
| 4 | [k̮áłdŭ] | | not found |
| 5 | [t̮áłdŭ] | | not found |
| 6 | [t͜šáłdŭ] | | not found |
| 7 | [t͜šáłdọ] | | not found |
| 8 | [tšáłdọ] | | not found |
| 9 | [tšáłd] | | not found |
| 10 | [tšáłt] | | not found |
| 11 | [tšáu̯t] | | not found |
| 12 | [šáu̯t] | | not found |
| 13 | [šáu̯(t)] | | not found |
| 14 | [šáọ] | | not found |
| 15 | [šấọ] | | not found |
| 16 | [šọ́] | | not found |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | ["start": 400, "end": 499] | 1: [kálĭdŭ(m)] | unrelated |
| 2 | ["start": 600, "end": 699] | 1: [kálĭdŭ(m)] | unrelated |
| 3 | ["start": 700, "end": 799] | 1: [kálĭdŭ(m)] | unrelated |
| 4 | ["start": 900, "end": 999] | 1: [kálĭdŭ(m)] | unrelated |
| 5 | ["start": 1000, "end": 1099] | 1: [kálĭdŭ(m)] | unrelated |
| 6 | ["start": 1100, "end": 1199] | 1: [kálĭdŭ(m)] | unrelated |
| 7 | ["start": 1200, "end": 1299] | 1: [kálĭdŭ(m)] | unrelated |
