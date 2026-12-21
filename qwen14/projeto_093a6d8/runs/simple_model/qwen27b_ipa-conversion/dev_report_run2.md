# 01_ipa-conversion — dev, run 2

Model `qwen/qwen3.8-27b`, prompt `v1`, last run 2026-12-02T13:57:32+00:00.

Change from `baselines/qwen`: same answers as the baseline (no new API call), with IPA symbols converted to Bourciez notation

## Summary

| | |
|---|---|
| words scored | 8/8 |
| Latin form correct | 1/8 |
| final form correct | 2/8 |
| jury steps found, exact (recall) | 0.02 |
| model steps that are right, exact (precision) | 0.04 |
| order (words with 2+ steps found) | – |
| dates | 0.67 |
| weighted score: etymon / steps | 0.22 / 0.06 |

Errors (number of model steps with each tag): substituted_chars 26, unrelated 24, missing_chars 15, extra_chars 12, stress 8, diacritic 8, tie_bar 1, wrong_date 1

## Per word

| word | Latin form | jury steps found | model steps right | order | final form | dates | main errors |
|---|---|---|---|---|---|---|---|
| cantare > chanter | ✓ | 0/13 | 0/7 | – | ✗ | 1.00 | substituted_chars, missing_chars, tie_bar |
| bonitate > bonté | ✗ | 1/15 | 1/8 | – | ✓ | 1.00 | stress, substituted_chars, unrelated |
| pugnos > poinz | ✗ | 0/17 | 0/7 | – | ✗ | – | substituted_chars, extra_chars, unrelated |
| regem > rei | ✗ | 1/11 | 1/5 | – | ✓ | 0.00 | diacritic, stress, unrelated |
| peccatos > pechiez | ✗ | 0/24 | 0/10 | – | ✗ | – | substituted_chars, missing_chars, unrelated |
| cinerem > cendre | ✗ | 0/10 | 0/8 | – | ✗ | – | unrelated, missing_chars |
| meliorem > meillor | ✗ | 0/12 | 0/10 | – | ✗ | – | unrelated, substituted_chars, extra_chars |
| calidum > chaut | ✗ | 0/16 | 0/7 | – | ✗ | – | missing_chars, unrelated, substituted_chars |

## cantare > chanter (2016_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kantáre] | [kantáre] ← [kanˈtare] | ✓ |
| 1 | [kantáre] | | not found |
| 2 | [k̮antáre] | | not found |
| 3 | [t̮antáre] | | not found |
| 4 | [t͜šantáre] | [tšantáre] ← [tʃanˈtare] (step 1) | ≈ tie_bar |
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
| 2 | [tšantár] ← [tʃɑnˈtar] | 8: [tšantę̄́r] | substituted_chars:1 |
| 3 | [tšanttár] ← [tʃɑnˈttar] | 8: [tšantę̄́r] | substituted_chars:1, extra_chars:1 |
| 4 | [šantár] ← [ʃɑnˈtar] | 1: [kantáre] | substituted_chars:1, missing_chars:1 |
| 5 | [šandár] ← [ʃanˈdar] | 1: [kantáre] | substituted_chars:2, missing_chars:1 |
| 6 | [šandá] ← [ʃanˈda] | 12: [šãntẹ́] | unrelated |
| 7 | [šãtár] ← [ʃɑ̃tar] | 11: [šãntẹ́r] | substituted_chars:1, missing_chars:1 |

## bonitate > bonté (2017_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [bŏnĭtā́tĕ] | [bonitę́] ← [bo.̃nɪ.tɛ] | ✗ stress, diacritic:1, missing_chars:2 |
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
| 15 | [bǫ̃tẹ́] | [bǫ̃tẹ́] ← [bɔ̃.te] (step 8) | ✓ |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [bu.lti] | 11: [bọntę̄́] | unrelated |
| 2 | [bu.nti] | 11: [bọntę̄́] | stress, substituted_chars:2, extra_chars:1 |
| 3 | [bũ.nt] | 11: [bọntę̄́] | unrelated |
| 4 | [bũt] | 15: [bǫ̃tẹ́] | stress, substituted_chars:1, missing_chars:1 |
| 5 | [bǫ̃́t] ← [bɔ̃t] | 15: [bǫ̃tẹ́] | stress, missing_chars:1 |
| 6 | [bǫ̃tẹ́] ← [bɔ̃.te] | 15: [bǫ̃tẹ́] |  |
| 7 | [bǫ̃tí] ← [bɔ̃.ti] | 15: [bǫ̃tẹ́] | substituted_chars:1 |

## pugnos > poinz (2018_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pŭ́ṅnōs] | [púgnus] ← [ˈpuɡnus] | ✗ substituted_chars:2 |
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
| 1 | [púgnęnus] ← [ˈpuɡnɛnus] | 1: [pŭ́ṅnọs] | substituted_chars:2, extra_chars:2 |
| 2 | [púdnęnus] ← [ˈpudnɛnus] | 1: [pŭ́ṅnọs] | substituted_chars:2, extra_chars:2 |
| 3 | [pọ́ydenus] ← [ˈpojdenus] | 3: [pọ́yn̮n̮ọs] | diacritic:1, substituted_chars:2, extra_chars:1 |
| 4 | [pọ́wdenus] ← [ˈpowdenus] | 7: [pọ́i̯nts] | substituted_chars:2, extra_chars:2 |
| 5 | [pǫ́ydęnus] ← [ˈpɔjdɛnus] | 1: [pŭ́ṅnọs] | unrelated |
| 6 | [pǫ́ynęs] ← [ˈpɔjnɛs] | 1: [pŭ́ṅnọs] | substituted_chars:3 |
| 7 | [pǫ́y] ← [ˈpɔj] | 17: [pwę̃́] | unrelated |

## regem > rei (2019_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [rḗgem] | [regẹ́m] ← [ɾe.ɡem] | ✗ stress, diacritic:1 |
| 1 | [rḗge] | | not found |
| 2 | [rẹ́ge] | | not found |
| 3 | [rẹ́yye] | | not found |
| 4 | [rẹ́y] | | not found |
| 5 | [rẹ́i̯] | | not found |
| 6 | [rǫ́i̯] | | not found |
| 7 | [rúẹ̯] | | not found |
| 8 | [rwẹ́] | | not found |
| 9 | [rwę́] | | not found |
| 10 | [Rwę́] | | not found |
| 11 | [Rwá] | [Rwá] ← [ʁwa] (step 5) | ✓ wrong_date |

Model steps that match no jury step:

| model step | form | closest jury step | errors |
|---|---|---|---|
| 1 | [ręgẹ́m] ← [rɛ.ɡem] | 1: [rḗge] | unrelated |
| 2 | [ręgẹ́] ← [rɛ.ɡe] | 1: [rḗge] | stress, diacritic:2 |
| 3 | [ręn̮ẹ́] ← [rɛ.ɲe] | 8: [rwẹ́] | substituted_chars:1, extra_chars:1 |
| 4 | [rwe] | 8: [rwẹ́] | stress, diacritic:1 |

## peccatos > pechiez (2020_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [pekkā́tos] | [pęckátos] ← [pɛcˈkatos] | ✗ diacritic:1, substituted_chars:1 |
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
| 1 | [pęckátos] ← [pɛcˈkatos] | 1: [pẹkkā́tos] | diacritic:1, substituted_chars:1 |
| 2 | [pitšítos] ← [pɪtʃˈɪtos] | 16: [pẹtšíẹts] | substituted_chars:3 |
| 3 | [pitšẹ́tos] ← [pitʃˈetos] | 16: [pẹtšíẹts] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 4 | [pitšíts] ← [pitʃˈits] | 16: [pẹtšíẹts] | substituted_chars:1, missing_chars:1 |
| 5 | [itšíts] ← [itʃˈits] | 16: [pẹtšíẹts] | substituted_chars:1, missing_chars:2 |
| 6 | [išíts] ← [iʃˈits] | 16: [pẹtšíẹts] | substituted_chars:1, missing_chars:3 |
| 7 | [išíz] ← [iʃˈiz] | 23: [pœšẹ́(z)] | unrelated |
| 8 | [išẹ́] ← [iʃe] | 23: [pœšẹ́(z)] | unrelated |
| 9 | [íš] ← [iʃ] | 23: [pœšẹ́(z)] | unrelated |
| 10 | [pęšyẹ́] ← [pɛʃje] | 20: [pe̥šyẹ́s] | diacritic:1, missing_chars:1 |

## cinerem > cendre (2021_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kĭ́nĕre(m)] | [kí̄nęRęm] ← [ˈkiː.nɛ.ʁɛm] | ✗ quantity, diacritic:2, substituted_chars:1 |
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
| 1 | [íęndęn] ← [ˈi.ɛn.dɛn] | 7: [sã́ndre̥] | unrelated |
| 2 | [íɣndęn] ← [ˈi.ɣn.dɛn] | 7: [sã́ndre̥] | unrelated |
| 3 | [ígndęn] ← [ˈɪg.n.dɛn] | 7: [sã́ndre̥] | unrelated |
| 4 | [ɣndę́n] ← [ˈɣn.dɛn] | 7: [sã́ndre̥] | unrelated |
| 5 | [ándęn] ← [ˈan.dɛn] | 7: [sã́ndre̥] | unrelated |
| 6 | [ánd] ← [ˈa.nd] | 10: [sã́dR] | unrelated |
| 7 | [ã́d] ← [ˈɑ̃d] | 10: [sã́dR] | missing_chars:2 |
| 8 | [ã́dR] ← [ˈɑ̃.dʁ] | 10: [sã́dR] | missing_chars:1 |

## meliorem > meillor (2022_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [melĭṓre(m)] | [me̥'li:ǫrẹ́m] ← [mə'li:ɔrem] | ✗ stress, diacritic:2, substituted_chars:1, extra_chars:2 |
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
| 1 | [me̥'lǫrẹ́m] ← [mə'lɔrem] | 1: [melyṓre] | unrelated |
| 2 | [me̥'llǫrẹ́m] ← [mə'llɔrem] | 1: [melyṓre] | unrelated |
| 3 | [me̥'lwę́m] ← [mə'lwɛm] | 1: [melyṓre] | unrelated |
| 4 | [me̥'lyím] ← [mə'ljim] | 1: [melyṓre] | unrelated |
| 5 | [me̥lyím] ← [məljim] | 1: [melyṓre] | unrelated |
| 6 | [ę'lyúR] ← [ɛ'ljuʁ] | 12: [męyœ̨́R] | unrelated |
| 7 | [mę'zœ́R] ← [mɛ'zœʁ] | 11: [męl̮œ̨́R] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 8 | [mę'žœ́R] ← [mɛ'ʒœʁ] | 11: [męl̮œ̨́R] | diacritic:1, substituted_chars:1, extra_chars:1 |
| 9 | [mę'žúR] ← [mɛ'ʒuʁ] | 7: [męl̮œ̣́ur] | stress, substituted_chars:3 |
| 10 | [mę'yúR] ← [mɛ'juʁ] | 12: [męyœ̨́R] | substituted_chars:1, extra_chars:1 |

## calidum > chaut (2023_externe_phon_a)

| # | jury | model | result |
|---|---|---|---|
| 0 (Latin) | [kálĭdŭm] | ['kǫlidúm] ← ['kɔlɪdum] | ✗ stress, substituted_chars:1, extra_chars:1 |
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
| 1 | ['kǫldúm] ← ['kɔldum] | 1: [kálĭdŭ(m)] | stress, substituted_chars:1, extra_chars:1, missing_chars:1 |
| 2 | [kǫ́ld] ← [ˈkɔld] | 2: [kál(ĭ)dŭ] | substituted_chars:1, missing_chars:2 |
| 3 | [kǫ́l] ← [ˈkɔl] | 14: [šáọ] | unrelated |
| 4 | [tšǫ́l] ← [ˈtʃɔl] | 9: [tšáłd] | unrelated |
| 5 | [tšǫ́] ← [ˈtʃɔ] | 16: [šọ́] | unrelated |
| 6 | [šǫ́] ← [ˈʃɔ] | 16: [šọ́] | diacritic:1 |
| 7 | [šá] ← [ˈʃɑ] | 14: [šáọ] | missing_chars:1 |
