# Diff summary — rules.csv -> rules_v3.csv (Fase F)

Gerado por `auditoria_rules_v3/audit_rules.py`. Apenas correcoes decididas; nenhum id removido/adicionado; cabecalhos identicos.

Regras alteradas: 111/113 (+36 novas)
## `amuis_n_s`
- `change`
  - antes: `ns > s ; nf > f`
  - depois: `ns > s`
- `conditions`
  - antes: `n devant s ou f; maintenu par analogie dans les préfixes in-, con-, com-`
  - depois: `n devant s; maintenu par analogie dans les préfixes in-, con-, com-`
- `to_check`
  - antes: `date_start approximative ('époque archaïque')`
  - depois: `nf > f supprime (sans source Léonard); date_start approximative ('époque archaïque')`

## `hiatus_accent`
- `change`
  - antes: `í/ é tonique en hiatus des proparoxytons: l'accent passe sur la voyelle suivante`
  - depois: `íV > yV́ ; éV > yV́`
- `conditions`
  - antes: `proparoxyton dont la voyelle tonique est ĭ/ĕ en hiatus (muliere > mulyére)`
  - depois: `proparoxyton dont la voyelle tonique est ĭ/ĕ en hiatus (muliere > mulyére); paroxyton: pas de déplacement (VÍA > voie)`
- `after`
  - antes: `hiatus_y_w`
  - depois: ``

## `b_w_spirant`
- `change`
  - antes: `b > β ; w > β`
  - depois: `V + b > V + β ; V + w > V + β ; V + br > V + βr ; V + wr > V + βr`
- `conditions`
  - antes: `b et w intervocaliques (aussi dans les groupes br, wr)`
  - depois: `b intervocalique (jamais initiale); w intervocalique; aussi dans les groupes br, wr`

## `w_init_beta`
- `conditions`
  - antes: `w initial`
  - depois: `w initial uniquement (b/w latin)`
- `example`
  - antes: ``
  - depois: `videre: [wídere] > [βídere]`
- `example_source`
  - antes: `none`
  - depois: `leonard`
- `to_check`
  - antes: `Straka: 'tend à passer'; pas d'exemple lu`
  - depois: `Straka: 'tend à passer'`

## `prothese`
- `change`
  - antes: `Ø > ĭ (> ẹ) devant s + consonne`
  - depois: `s + C > ĭs + C`
- `conditions`
  - antes: `mot commençant par s + consonne occlusive`
  - depois: `mot commençant par s + consonne occlusive; ĭ > ẹ ensuite par boulev_voc_i`
- `example`
  - antes: `schola: [skóla] > [iskóla] > [ẹskóla]`
  - depois: `schola: [skóla] > [ĭskóla]`

## `dy_gy`
- `conditions`
  - antes: `d ou g devant yod`
  - depois: `dy/gy intervocaliques > yy (Ier s.); dy fort: yy > d̦ž (IIIe s.); gy fort non documenté`

## `kt_ps`
- `change`
  - antes: `kt > tt ; ps > ss`
  - depois: `kty > tty`
- `conditions`
  - antes: `géminées: maintien, renouvellement, création (groupes consonantiques intérieurs)`
  - depois: `kty > tty (voie forte); ps > ss retiré: Straka seul, sans source Léonard`
- `date_start`
  - antes: `0`
  - depois: `100`
- `date_end`
  - antes: `99`
  - depois: `199`
- `date_label`
  - antes: `Ier s.`
  - depois: `IIe s.`
- `source`
  - antes: `S`
  - depois: `S; L p.148`

## `boulev_quant`
- `change`
  - antes: `V́ libre > V̄́ (allongement) ; autres voyelles brèves`
  - depois: `V́ libre > V̄́`

## `boulev_voc_e_o`
- `date_end`
  - antes: `199`
  - depois: `499`
- `date_label`
  - antes: `IIe s.`
  - depois: `IIe s. ; ā, ă > a IIe–Ve s.`

## `ae_oe`
- `change`
  - antes: `oe > ẹ (Ier s.) ; ae > ẹ ou ę (Ier-IIe s.)`
  - depois: `oe > ẹ ; ae > ẹ`
- `conditions`
  - antes: `diphtongues latines ae, oe`
  - depois: `diphtongues latines oe et ae (certains mots: praeda); les autres ae > ę au IIe s. (ae_ouv)`
- `date_end`
  - antes: `199`
  - depois: `99`
- `date_label`
  - antes: `Ier s. (oe, certains ae) ; IIe s. (ae > ę)`
  - depois: `Ier s.`
- `example`
  - antes: `caelum: [káęlŭ] > [kę́lŭ]`
  - depois: `poena: [póena] > [pẹ́na] (p.10)`
- `source`
  - antes: `L p.10, p.121`
  - depois: `L p.10`
- `to_check`
  - antes: `deux dates selon les mots: à séparer en deux règles ?`
  - depois: ``

## `au_monoph`
- `change`
  - antes: `au̯ > ǫ`
  - depois: `au̯ > aǫ > âǫ > ǫ́`
- `conditions`
  - antes: `diphtongue au̯ (latine ou romane), toutes positions`
  - depois: `diphtongue au̯ latine ou romane, toutes positions; non issue de ł (XVIe s.)`
- `date_label`
  - antes: `milieu et 2e moitié du Ve s.`
  - depois: `fin Ve s.`
- `to_check`
  - antes: `Léonard: au̯ > aǫ > ǫ (étape intermédiaire)`
  - depois: ``

## `syncope_pret`
- `change`
  - antes: `V > Ø (a > ẹ > e̥ maintenu)`
  - depois: `V > Ø ; V > ẹ`
- `conditions`
  - antes: `voyelle prétonique interne (contrefinale) autre que a, en syllabe ouverte; en syllabe fermée elle passe à ẹ; a s'affaiblit en ẹ (VIIe s.) puis e̥`
  - depois: `voyelle prétonique interne (contrefinale): syllabe libre Ø (a > ẹ > ə VIIe s.); syllabe entravée > ẹ (a maintenu); deux prétoniques: la 1ère Ø, la 2nde maintenue (sauf 1ère = a)`
- `date_label`
  - antes: `entre le IIIe et le Ve s.`
  - depois: `IIIe–Ve s. (a libre > ẹ > ə VIIe s.)`
- `to_check`
  - antes: `datation relative: avant ou après la sonorisation (fin IVe) selon que la sourde se sonorise ou non`
  - depois: ``

## `epenthese`
- `conditions`
  - antes: `contact de deux consonnes après amuïssement d'une voyelle pénultième ou prétonique`
  - depois: `contact de deux consonnes après amuïssement d'une voyelle pénultième ou prétonique interne`

## `init_fermeture`
- `date_start`
  - antes: `300`
  - depois: `350`

## `velar_l`
- `conditions`
  - antes: `l devant consonne (antéconsonantique)`
  - depois: `l devant consonne (antéconsonantique), primaire ou secondaire après syncope/apocope`
- `date_end`
  - antes: `299`
  - depois: `899`
- `date_label`
  - antes: `IIIe s. (l antéconsonantique primaire); sinon dès que l touche une consonne`
  - depois: `IIIe s. (primaire) ; secondaire dès le contact jusqu'au IXe s.`
- `example`
  - antes: ``
  - depois: `alba: [álba] > [áłba] (IIIe s.)`
- `example_source`
  - antes: `none`
  - depois: `leonard`

## `diph_cond_e`
- `change`
  - antes: `ę́ + y, l̮, n̮ > ę́ę > íę`
  - depois: `ę́ > ę́ę > íę`
- `conditions`
  - antes: `ę ouvert tonique entravé par yod, l̮ ou n̮`
  - depois: `ę ouvert tonique entravé par yod, l̮ ou n̮: + y tritongue íę + i̯ > í (VIIe/IXe); + l̮/n̮ sans yod de transition, évolution romane régulière`
- `to_check`
  - antes: `idem pour ǫ (L p.48, non lu)`
  - depois: ``

## `palat_ky`
- `example`
  - antes: `dulcia: [dulkya] > [dult͜sa]`
  - depois: `dulcia: [dúlkya] > [dúlt͜sa]`

## `palat_ty`
- `conditions`
  - antes: `t devant yod en position forte; intervocalique: + yod de transition et sonorisation`
  - depois: `t devant yod en position forte, y compris kty > tty; intervocalique: + yod de transition et sonorisation`

## `palat_ly`
- `conditions`
  - antes: `l devant yod`
  - depois: `l devant yod; sans yod de transition (Francien); pas de dépalatalisation au VIIe s.`

## `palat_sy`
- `conditions`
  - antes: `s devant yod`
  - depois: `s simple devant yod (ss + y: pas de sonorisation, i̯s au VIIe s.)`

## `palat_ry`
- `date_start`
  - antes: `250`
  - depois: `100`
- `date_label`
  - antes: `fin IIIe-début IVe s.`
  - depois: `IIe–IVe¹ s. (ficha CORIUM: IIe; Rappel: IVe¹)`

## `palat_ngn`
- `change`
  - antes: `ṅn > n̮n̮ (+ yod de transition)`
  - depois: `ṅn > n̮n̮`
- `conditions`
  - antes: `groupe ṅn (graphie gn)`
  - depois: `groupe ṅn (graphie gn): intervocalique [ɲ]; implosif i̯n̮ au VIIe s. (voir depal)`

## `yod_transition`
- `conditions`
  - antes: `consonne palatalisée intervocalique (k̮/t̮, s̮, n̮n̮...); pas après consonne; pas devant l̮, n̮ simples selon Léonard`
  - depois: `consonne palatalisée intervocalique (k̮/t̮ de k + e,i et t + y, s̮, ss̮, r̮); jamais devant l̮, n̮ simples intervocaliques; n̮ implosif seulement au VIIe s.`

## `dental_ke`
- `conditions`
  - antes: `k̮ issu de k + e, i (ou + y)`
  - depois: `k̮ issu de k + e, i (branche + y: voir palat_ky, IIe s.)`

## `assib_ke`
- `date_label`
  - antes: `IIIe s.`
  - depois: `IIe s. (y) ; IIIe s. (e,i)`

## `palat_ke_interv`
- `change`
  - antes: `V + k + e, i > V y t͜s > (IVe²) V y d͜z`
  - depois: `V + k + e, i > V + y + t͜s`
- `conditions`
  - antes: `k intervocalique devant e ou i: yod de transition puis sonorisation`
  - depois: `k intervocalique devant e ou i: k > k̮ > t̮ > yt͜s avec yod de transition; yt͜s > yd͜z au IVe s.² par sonorisation`
- `date_end`
  - antes: `399`
  - depois: `299`
- `date_label`
  - antes: `IIIe s.; sonorisation 2e moitié IVe s.`
  - depois: `IIIe s.`

## `y_init`
- `change`
  - antes: `y(y) > ḑ > d͜ž`
  - depois: `yy > d̮ > d͜ž ; y > d̮ > d͜ž`
- `conditions`
  - antes: `yod initial (graphie i/j)`
  - depois: `yod initial (graphie i/j); aussi yy issu de dy fort (initial ou post-consonantique)`

## `beta_v`
- `conditions`
  - antes: `β entre voyelles palatales ou devant r (br, wr)`
  - depois: `β devant voyelle palatale, en initiale, ou βr; exception -ávi > Ø; branche Φ > β: IVe².`

## `beta_amuis`
- `change`
  - antes: `β > Ø`
  - depois: `β > Ø ; β + ŭ > u̯`
- `conditions`
  - antes: `β au contact d'une voyelle vélaire (o, u)`
  - depois: `β au contact d'une voyelle vélaire; ŭ final: coalescence avec la voyelle précédente (á + ŭ > áu̯); branche Φ > β: IVe².`
- `date_start`
  - antes: `250`
  - depois: `200`
- `date_end`
  - antes: `349`
  - depois: `299`
- `date_label`
  - antes: `fin IIIe-début IVe s.`
  - depois: `IIIe s.`

## `kg_preconson`
- `change`
  - antes: `k, g > y`
  - depois: `ks > ys ; kt > yt`
- `conditions`
  - antes: `k ou g devant consonne`
  - depois: `k implosif devant s ou t seulement (kr/gr: autre phénomène)`
- `date_start`
  - antes: `250`
  - depois: `200`
- `date_end`
  - antes: `349`
  - depois: `299`
- `date_label`
  - antes: `fin IIIe-début IVe s.`
  - depois: `IIIe s.`
- `to_check`
  - antes: `Léonard (ch.11) traite k+t et k+s séparément: dates à vérifier p.170`
  - depois: ``

## `sonorisation`
- `change`
  - antes: `p > b ; t > d ; k > g ; f > β ; s > z`
  - depois: `V + p > V + b ; V + t > V + d ; V + k > V + g ; V + f > V + β ; V + s > V + z ; V + kw > V + gw ; y + t͜s > y + d͜z ; y + t͜š > y + d͜ž`
- `conditions`
  - antes: `consonne sourde intervocalique (aussi devant r); aussi les affriquées après yod de transition (yt͜s > yd͜z)`
  - depois: `consonne sourde entre voyelles (aussi devant r); aussi les affriquées après yod de transition (yt͜s > yd͜z, yt͜š > ydž)`

## `g_ou_amuis`
- `change`
  - antes: `g (< k) > Ø`
  - depois: `g > γ > Ø`
- `conditions`
  - antes: `g issu de k intervocalique devant o, u`
  - depois: `g (< k) intervocalique devant o, u, ou après o, u devant a`
- `date_start`
  - antes: `350`
  - depois: `400`
- `date_end`
  - antes: `449`
  - depois: `499`
- `date_label`
  - antes: `fin IVe-début Ve s.`
  - depois: `Ve s.`

## `g_a_y`
- `change`
  - antes: `g (< k) > y`
  - depois: `g > γ > y > yy`
- `conditions`
  - antes: `après a, e, i et devant a (k intervocalique sonorisé)`
  - depois: `après a, e, i et devant a (k intervocalique sonorisé); jamais après o, u (blocage vélaire, voir g_ou_amuis)`

## `palat_ka`
- `conditions`
  - antes: `k devant a, en position forte (initiale ou après consonne); k implosif ne se palatalise pas`
  - depois: `k devant a, en position forte (initiale ou après consonne); k implosif ne se palatalise pas; issu de syncope < IVe² (k fort); syncope > IVe²: k > g, voir palat_ga`

## `palat_ga`
- `conditions`
  - antes: `g devant a, en position forte`
  - depois: `g devant a, en position forte; aussi k sonorisé (IVe²) suivi de syncope tardive (manger)`
- `after`
  - antes: ``
  - depois: `sonorisation`

## `spir_d`
- `to_check`
  - antes: `Léonard ch.8 §2 (p.107-111) non lu en entier`
  - depois: `δr Ve (p.111) écarté: suivre la synthèse VIe (p.108, errata Ref §7)`

## `diph_fr_a`
- `change`
  - antes: `á > áa > áę`
  - depois: `á > áę`
- `date_label`
  - antes: `VIe s.`
  - depois: `VIe s. (diphtongaison supposée)`

## `diph_fr_o`
- `change`
  - antes: `ọ́ > ọ́ọ > ọ́u̯`
  - depois: `ọ́ > ọ́u`

## `bartsch_1`
- `change`
  - antes: `á > ẹ́ > íẹ`
  - depois: `á > ẹ́ > íę`
- `conditions`
  - antes: `a tonique libre précédé d'une consonne palatale: fermeture de á en ẹ́ sous l'influence de la palatale, puis diphtongaison en íẹ (Léonard retient cette explication; autre explication: á > áę > íaę > íẹ)`
  - depois: `a tonique libre précédé d'une consonne palatale (entravé: maintenu); réduction yẹ́ > ẹ́ XIIIe s. après l̦, n̦, š, ž ou par analogie`
- `date_end`
  - antes: `599`
  - depois: `499`
- `date_label`
  - antes: `2e moitié du Ve s. (Léonard p.51-52: Ve-VIe s.)`
  - depois: `Ve s.²`
- `after`
  - antes: `palat_ka`
  - depois: ``
- `example`
  - antes: `basiare: [bayz̮áre] > [bayz̮íẹre] (p.52)`
  - depois: `basiare: [bayz̮áre] > [bayz̮íęre] (p.52)`

## `a_init_palat`
- `change`
  - antes: `a > ẹ (VIe s.) > e̥ (XIe s.)`
  - depois: `a > ẹ`
- `after`
  - antes: `palat_ka`
  - depois: ``
- `example`
  - antes: `caballos: [t͜šaβállos] > [t͜šẹβállos]`
  - depois: `caballos: [tšavállos] > [tšẹvállos] (VIe s.)`
- `to_check`
  - antes: `exemple reconstruit, vérifier la fiche`
  - depois: `XIe s. (ẹ > e̥) traité par init_centr`

## `nasal_prefermeture`
- `conditions`
  - antes: `voyelle devant m, n ou n̮`
  - depois: `ę, ǫ ouvertes, et 2e élément de áę, devant m, n ou n̮`
- `after`
  - antes: ``
  - depois: `boulev_voc_e_o`
- `example`
  - antes: `manum: [máęnu] > [mái̯n]`
  - depois: `manum: [máęnu] > [mái̯nu] (p.69)`

## `monoph_ae`
- `example`
  - antes: `laudare: [lǫδáęre] > [lǫδę́r] (p.24, avec l'amuïssement de la finale)`
  - depois: `laudare: [lǫδáęre] > [lǫδę̄́re] (p.24)`

## `diph_ie_rappr`
- `example`
  - antes: ``
  - depois: `caelum: [kíęlŭ] > [kíẹlŭ] (VIIe s.)`
- `example_source`
  - antes: `none`
  - depois: `leonard`

## `diph_uo_rappr`
- `example`
  - antes: ``
  - depois: `opera: [úǫpera] > [úọpera] (VIIe s.)`
- `example_source`
  - antes: `none`
  - depois: `leonard`

## `amuis_fin`
- `conditions`
  - antes: `voyelle finale atone autre que a. Exceptions (e̥ de soutien): après consonne + l/r, après syncope tardive de la pénultième, après les affriquées dž/tš, après ł + m/n, yy + r, mn`
  - depois: `voyelle finale atone autre que a. Exceptions (e̥ de soutien): après consonne + l/r; après syncope tardive de la pénultième; après les affriquées dž/tš; après ł + m/n, yy + r, mn; -nt 3e pers. plur.; hiatus précoce incorporé en diphtongue; emprunts germaniques et cultismes`

## `affaib_fin`
- `change`
  - antes: `a > e̥ ; (voyelle de soutien) > e̥`
  - depois: `a > e̥ ; V > e̥`

## `depal`
- `change`
  - antes: `t͜š > tš ; t͜s > ts ; d͜ž > dž ; s̮ > s ; n̮ implosif > i̯n`
  - depois: `t͜š > tš ; t͜s > ts ; d͜ž > dž ; d͜z > dz ; s̮ > s ; z̮ > z ; n̮ implosif > i̯n̮ ; r̮ > r`
- `conditions`
  - antes: `consonnes palatalisées (sauf l̮ et n̮ intervocalique, qui restent palatales)`
  - depois: `consonnes palatalisées (sauf l̮ et n̮ intervocalique); n̮ implosif: i̯n̮ au VIIe s., puis n̮ > n au XIIe s. (voir depal_n_impl)`

## `gemin`
- `conditions`
  - antes: `toutes les géminées; ll après voyelle longue dès la fin du IVe s.; rr maintenu jusqu'au XVIIe s.`
  - depois: `toutes les géminées sauf ll après voyelle longue (voir gemin_ll_long) et rr (voir gemin_rr)`

## `epenth_t`
- `change`
  - antes: `n̮s > n̮ts`
  - depois: `ns > nts ; n̮s > n̮ts`
- `conditions`
  - antes: `n̮ + s final`
  - depois: `n/m + s final après apocope (m > n d'abord)`

## `groupe_3c`
- `change`
  - antes: `C1 C2 C3 > C1 C3 ; ttš > tš`
  - depois: `CCC > CC ; ttš > tš`
- `conditions`
  - antes: `groupe de trois consonnes (la médiane s'efface); géminée devant affriquée`
  - depois: `groupe de trois consonnes (la médiane s'efface), sauf groupes avec s; géminée devant affriquée`

## `coalesc_y`
- `conditions`
  - antes: `yod devant consonne ou final se vocalise et forme une diphtongue avec la voyelle précédente`
  - depois: `yod vocalisé en i̯ devant consonne, en finale ou devant voyelle (tritongues íę̯ + i̯, úǫ̯ + i̯ inclus); date selon l'origine du yod`
- `date_start`
  - antes: `800`
  - depois: `600`
- `date_label`
  - antes: `IXe s. (VIIe devant n̮ implosif)`
  - depois: `VIIe s. (yod voyelle) ; IXe s. (yod consonne)`

## `labiales_impl`
- `change`
  - antes: `p, b, v + C > f > Ø ; m + C > n`
  - depois: `p, b, v + s, t > f > Ø ; m + C > n`
- `conditions`
  - antes: `labiale implosive (surtout devant s ou t)`
  - depois: `labiale implosive devant s ou t (p, b, v > f > Ø vers le IXe s.); m devant consonne se dentalise en n et reste`
- `example`
  - antes: `capus: [kápos] > [t͜šiéfs] > [t͜šiés]`
  - depois: `capus: [t͜šiéfs] > [t͜šiés] (p.179)`
- `to_check`
  - antes: `exemple simplifié`
  - depois: ``

## `nasal_diph_2`
- `change`
  - antes: `V i̯ + n > V ĩ`
  - depois: `V i̯ > V ĩ`
- `conditions`
  - antes: `second élément d'une diphtongue devant consonne nasale`
  - depois: `second élément d'une diphtongue devant m, n ou n̦ (Xe s.)`
- `after`
  - antes: ``
  - depois: `nasal_prefermeture`

## `nasal_a`
- `example`
  - antes: `animam: [ámme̥] > [ãmme̥] (p.71)`
  - depois: `animam: [ámme̥] > [ã́mme̥] (p.71)`

## `nasal_e`
- `change`
  - antes: `ẹ, ę + n/m > ẹ̃, ę̃`
  - depois: `ẹ + n/m > ẹ̃`
- `conditions`
  - antes: `e devant consonne nasale, positions initiale et tonique`
  - depois: `ẹ (< ę, VIIe s.) devant m, n ou n̮, toutes positions; ə central: jamais nasalisé`
- `after`
  - antes: ``
  - depois: `nasal_prefermeture`

## `nasal_e_ouv`
- `conditions`
  - antes: `e nasalisé`
  - depois: `e nasalisé: syllabe entravée ou initiale > ã (XIe²); syllabe ouverte > ę̃ (seigneur)`
- `source`
  - antes: `L p.141`
  - depois: `L ch.6 pp.71-73`

## `nasal_diph_1`
- `change`
  - antes: `premier élément de diphtongue + Ṽ > Ṽ`
  - depois: `áị̯ > á̃ị̯̃ ; ẹ́i̯ > ẹ̃́ĩ̯`
- `conditions`
  - antes: `premier élément d'une diphtongue dont le second est déjà nasalisé`
  - depois: `premier élément de aị̯ / ẹ́i̯ déjà nasalisé (XIe s.); íę̯ / úǫ̯ exclus (í, ú jamais nasalisés)`

## `vocal_l`
- `conditions`
  - antes: `l vélaire devant consonne`
  - depois: `l vélaire devant consonne, y compris secondaire après syncope/apocope (VIIe s.)`
- `example`
  - antes: ``
  - depois: `alba: [áłba] > [áu̯ba] (XIe s.)`
- `example_source`
  - antes: `none`
  - depois: `leonard`

## `oi_ue`
- `date_start`
  - antes: `1100`
  - depois: `1150`
- `date_label`
  - antes: `XIIe s.`
  - depois: `XIIe²`

## `bascule`
- `change`
  - antes: `V́V > VV́ (úẹ > uẹ́ ; íẹ > iẹ́ ; ṹẹ̃ > ũẹ̃́)`
  - depois: `V́V > VV́`
- `conditions`
  - antes: `diphtongue dont le second élément est plus ouvert que le premier: l'accent passe sur le second (réduction de la diphtongue)`
  - depois: `diphtongue à deux éléments dont le second est plus ouvert que le premier: l'accent passe sur le second; hors tritongues íę̯ + i̯ et úǫ̯ + i̯`

## `consonif`
- `change`
  - antes: `u > w ; i > y ; ü > ẅ`
  - depois: `u̯ > w ; i̯ > y ; ü̯ > ẅ`

## `oeu_oe`
- `date_start`
  - antes: `1175`
  - depois: `1200`
- `date_label`
  - antes: `fin XIIe-XIIIe s.¹`
  - depois: `XIIIe¹`

## `ai_e`
- `conditions`
  - antes: `diphtongue ai (toutes positions)`
  - depois: `ai̯ issu de a + y > i̯ (coalescence VIIe/IXe s.), toutes positions; monophtongaison XIIe s.`
- `after`
  - antes: ``
  - depois: `coalesc_y`

## `o_nasal`
- `conditions`
  - antes: `o devant consonne nasale`
  - depois: `ọ fermé devant m, n ou n̮ (libre et entravé)`
- `date_start`
  - antes: `1100`
  - depois: `1150`
- `date_label`
  - antes: `XIIe s.`
  - depois: `XIIe²`
- `after`
  - antes: ``
  - depois: `nasal_prefermeture`

## `we_ouv`
- `change`
  - antes: `wẹ́ > wę́ (> wá dans la langue populaire)`
  - depois: `wẹ́ > wę́`
- `conditions`
  - antes: `ẹ après w`
  - depois: `wẹ́ issu de ẹ́i̯/ọ́i̯ via úẹ (loi, foi)`
- `after`
  - antes: `bascule`
  - depois: `consonif`
- `example`
  - antes: ``
  - depois: `loi: [lwẹ́] > [lwę́] (XIIIe s.)`
- `example_source`
  - antes: `none`
  - depois: `leonard`

## `s_final`
- `example`
  - antes: `insignias: [ãnsę́n̮e̥s] > [ãnsę́n̮e̥(z)] (p.141)`
  - depois: `insignias: [ãnsę́n̮e̥s] > [ãnsę́n̮e̥] (p.141)`

## `s_preconson`
- `date_label`
  - antes: `XIe s.¹ (devant sonore)`
  - depois: `XIe¹ (devant sonore) ; XIIe² (devant sourde)`

## `hiatus_e`
- `change`
  - antes: `e̥ > Ø (en hiatus) ; ọ en hiatus > w`
  - depois: `e̥ > Ø ; ọ > w`
- `conditions`
  - antes: `voyelle en hiatus après effacement d'une consonne intervocalique`
  - depois: `e̥ secondaire ou ọ en hiatus après effacement d'une consonne intervocalique; hors a + i (traïtre)`

## `e_central_oe`
- `conditions`
  - antes: `e̥ central (final ou initial)`
  - depois: `e̥ central (final, initial ou interne)`

## `erasme`
- `change`
  - antes: `œ > ẹ (certains mots) ; u initial > ọ/ǫ (certains mots)`
  - depois: `œ > ẹ ; u initial > ọ`
- `conditions`
  - antes: `voyelles initiales, 2e moitié du XVIe s.; selon les mots`
  - depois: `voyelles initiales, 2e moitié du XVIe s., selon les mots; querelle des ouïstes jusqu'au milieu du XVIIe s.`

## `loi_position`
- `conditions`
  - antes: `voyelle tonique: fermée en syllabe ouverte (finale), ouverte devant consonne prononcée`
  - depois: `voyelle tonique moyenne (ẹ, œ̣): fermée en syllabe ouverte/finale, ouverte devant consonne articulée`
- `date_end`
  - antes: `1649`
  - depois: `1799`
- `date_label`
  - antes: `XVIe s.²-XVIIe s.¹`
  - depois: `XVIe²–XVIIe¹ (œ̣) ; XVIIIe s. (ẹ < á)`

## `denasal`
- `conditions`
  - antes: `voyelle nasale + consonne nasale`
  - depois: `voyelle nasale + consonne nasale: explosive/intervocalique = voyelle oralisée, nasale maintenue (cultes in/ün); implosive/finale = nasale amuïe, voyelle nasale maintenue avec allongement`

## `retab_fin`
- `change`
  - antes: `Ø > R (et autres consonnes finales)`
  - depois: `Ø > R ; Ø > C`
- `conditions`
  - antes: `restitution savante, sauf infinitifs en -er`
  - depois: `restitution sélective: R en -ir, -oir, -eur et monosyllabes; autres consonnes finales en monosyllabes; jamais en infinitifs -er`

## `oe_final_amuis`
- `change`
  - antes: `œ > (ə) > Ø`
  - depois: `œ > e̥ > Ø`

## `we_wa`
- `date_start`
  - antes: `1750`
  - depois: `1200`
- `date_label`
  - antes: `XVIIIe s.²`
  - depois: `XIIIe s. (populaire) – XVIIIe² (généralisé)`

## `gemin_ll_long` (nouvelle règle)
- `id`: `gemin_ll_long`
- `name`: `réduction de la géminée`
- `change`: `ll > l`
- `conditions`: `ll après voyelle longue`
- `date_start`: `350`
- `date_end`: `399`
- `date_label`: `fin IVe²`
- `example_source`: `none`
- `source`: `L p.177`

## `gemin_rr` (nouvelle règle)
- `id`: `gemin_rr`
- `name`: `réduction de la géminée`
- `change`: `rr > r`
- `conditions`: `rr (simplification tardive)`
- `date_start`: `1600`
- `date_end`: `1699`
- `date_label`: `XVIIe s.`
- `example_source`: `none`
- `source`: `L p.177`

## `diph_cond_o` (nouvelle règle)
- `id`: `diph_cond_o`
- `name`: `diphtongaison conditionnée`
- `change`: `ǫ́ > ǫ́ǫ > úǫ`
- `conditions`: `ǫ ouvert tonique entravé par yod, l̮ ou n̮`
- `date_start`: `350`
- `date_end`: `399`
- `date_label`: `seconde moitié du IVe s.`
- `after`: `boulev_voc_e_o`
- `example_source`: `none`
- `source`: `L p.47-50`

## `delta_amuis` (nouvelle règle)
- `id`: `delta_amuis`
- `name`: `amuïssement`
- `change`: `δ > Ø`
- `conditions`: `δ intervocalique (issu de d)`
- `date_start`: `1000`
- `date_end`: `1099`
- `date_label`: `XIe s.`
- `after`: `spir_d`
- `example_source`: `none`
- `source`: `L ch.8`
- `to_check`: `page exacte à préciser`

## `init_o_u` (nouvelle règle)
- `id`: `init_o_u`
- `name`: `fermeture de la voyelle initiale`
- `change`: `ọ > u`
- `conditions`: `ọ initial atone`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `init_fermeture`
- `example_source`: `none`
- `source`: `L p.17`

## `ue_oe` (nouvelle règle)
- `id`: `ue_oe`
- `name`: `assimilation réciproque`
- `change`: `úę > ǘœ̣ > œ̣́`
- `conditions`: `diphtongue issue de ǫ ouvert`
- `date_start`: `1150`
- `date_end`: `1299`
- `date_label`: `XIIe–XIIIe s.`
- `after`: `uo_ue`
- `example_source`: `none`
- `source`: `L p.34-35`
- `to_check`: `étapes ü̯œ̣́ / ẅœ̣́ non détaillées`

## `e_ton_entr_ouv` (nouvelle règle)
- `id`: `e_ton_entr_ouv`
- `name`: `ouverture`
- `change`: `ẹ́ > ę́`
- `conditions`: `ẹ fermé tonique en syllabe entravée`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `diph_fr_e`
- `example_source`: `none`
- `source`: `L p.28-32`

## `o_ton_entr_u` (nouvelle règle)
- `id`: `o_ton_entr_u`
- `name`: `fermeture`
- `change`: `ọ́ > ú`
- `conditions`: `ọ fermé tonique en syllabe entravée`
- `date_start`: `1150`
- `date_end`: `1199`
- `date_label`: `XIIe²`
- `after`: `diph_fr_o`
- `example_source`: `none`
- `source`: `L p.28-32`

## `kr_gr_yr` (nouvelle règle)
- `id`: `kr_gr_yr`
- `name`: `fausse palatalisation`
- `change`: `kr > γr > yr ; gr > γr > yr`
- `conditions`: `kr/gr intervocaliques (gr: IVe s. ; kr: IVe²–Ve s.)`
- `date_start`: `300`
- `date_end`: `499`
- `date_label`: `IVe s. (gr) ; IVe²–Ve s. (kr)`
- `example_source`: `none`
- `source`: `L ch.11`
- `to_check`: `page exacte à préciser`

## `depal_n_impl` (nouvelle règle)
- `id`: `depal_n_impl`
- `name`: `dépalatalisation`
- `change`: `n̮ > n`
- `conditions`: `n̮ implosif après émission du yod (voir depal)`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `depal`
- `example_source`: `none`
- `source`: `L p.132`

## `palat_ge_forte` (nouvelle règle)
- `id`: `palat_ge_forte`
- `name`: `palatalisation`
- `change`: `g > g̮ > d̮ > d͜ž`
- `conditions`: `g en position forte (initiale ou après consonne) devant e, i; intervocalique: spir_g_ei (fausse palatalisation)`
- `date_start`: `200`
- `date_end`: `299`
- `date_label`: `IIIe s.`
- `example`: `gentem: [gę́nte] > [d͜žę́nte] (p.123)`
- `example_source`: `leonard`
- `source`: `L p.123, p.125`

## `kl_gl_interv` (nouvelle règle)
- `id`: `kl_gl_interv`
- `name`: `palatalisation`
- `change`: `kl > χl > yl > l̮ ; gl > γl > yl > l̮`
- `conditions`: `kl, gl intervocaliques (souvent secondaires après syncope); en position forte maintenus (oncle); skl > sl`
- `date_start`: `200`
- `date_end`: `299`
- `date_label`: `IIIe s.`
- `after`: `syncope_pen`
- `example`: `maculam: [mákla] > [mál̮a] (p.144)`
- `example_source`: `leonard`
- `source`: `L p.144-146`

## `au_l_o` (nouvelle règle)
- `id`: `au_l_o`
- `name`: `monophtongaison`
- `change`: `au̯ > ọ`
- `conditions`: `au̯ issu de a + ł vocalisé (XIe s.); le au̯ latin est traité par au_monoph (Ve s.)`
- `date_start`: `1500`
- `date_end`: `1599`
- `date_label`: `XVIe s.`
- `after`: `vocal_l`
- `example`: `caballos: [še̥váu̯s] > [še̥vọ́s] (p.90-91)`
- `example_source`: `leonard`
- `source`: `L p.90-91`

## `eau_transition` (nouvelle règle)
- `id`: `eau_transition`
- `name`: `voyelle de transition`
- `change`: `ę́u̯ > ę́a̯u̯`
- `conditions`: `ę́ suivi de u̯ issu de ł (XIe s.): voyelle de transition a`
- `date_start`: `1000`
- `date_end`: `1099`
- `date_label`: `XIe s.`
- `after`: `vocal_l`
- `example`: `castellos: [tšastę́u̯s] > [tšastę́a̯u̯s] (p.94)`
- `example_source`: `leonard`
- `source`: `L p.94-95`

## `eau_bascule` (nouvelle règle)
- `id`: `eau_bascule`
- `name`: `déplacement d'accent`
- `change`: `ę́a̯u̯ > ẹ̯áu̯ > e̥̯áu̯`
- `conditions`: `triphtongue ę́a̯u̯: l'accent passe sur a, ę se ferme; forme savante ẹ̯ > e̥̯ (XIIe s.²); forme populaire yáu̯ > yọ́ (castiaus)`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `eau_transition`
- `example`: `castellos: [tšatę́a̯u̯s] > [tšatẹ̯áu̯s] (p.94)`
- `example_source`: `leonard`
- `source`: `L p.94-95`

## `eau_monoph` (nouvelle règle)
- `id`: `eau_monoph`
- `name`: `monophtongaison`
- `change`: `e̥̯áu̯ > œ̯áu̯ > œ̯ọ́ > ọ́`
- `conditions`: `forme savante (-eau): e̥̯ > œ̯ (XVe s.), áu̯ > ọ́ (XVe-XVIe s.), puis œ̯ s'amuït (XVIe-XVIIe s.)`
- `date_start`: `1400`
- `date_end`: `1699`
- `date_label`: `XVe-XVIIe s.`
- `after`: `eau_bascule`
- `example`: `castellos: [šatœ̯áu̯z] > [šatœ̯ọ́z] (p.95)`
- `example_source`: `leonard`
- `source`: `L p.94-95`

## `o_l_u` (nouvelle règle)
- `id`: `o_l_u`
- `name`: `monophtongaison`
- `change`: `ǫ́u̯ > ọ́u̯ > úu̯ > ú ; ọ́u̯ > úu̯ > ú`
- `conditions`: `ǫ́ ou ọ́ suivi de u̯ issu de ł (XIe s.); ǫ́u̯ de au̯ + u̯ (peu): au_u_coalesc`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `vocal_l`
- `example`: `folles: [fǫ́u̯s] > [fús] (p.96)`
- `example_source`: `leonard`
- `source`: `L p.96`

## `iu_l_i` (nouvelle règle)
- `id`: `iu_l_i`
- `name`: `assimilation`
- `change`: `iu̯ > i ; üu̯ > ü`
- `conditions`: `i ou ü suivi de u̯ issu de ł (XIe s.); le picard conserve iu̯`
- `date_start`: `1000`
- `date_end`: `1099`
- `date_label`: `XIe s.`
- `after`: `vocal_l`
- `example`: `gentiles: [džẹntíu̯s] > [džẹntís] (p.97)`
- `example_source`: `leonard`
- `source`: `L p.97`

## `nasal_i_u` (nouvelle règle)
- `id`: `nasal_i_u`
- `name`: `nasalisation`
- `change`: `i + n/m > ĩ ; ü + n/m > ü̃`
- `conditions`: `i, ü devant consonne nasale: XIIIe s.² en syllabe entravée et en syllabe libre populaire; XVe s. en syllabe libre savante`
- `date_start`: `1250`
- `date_end`: `1299`
- `date_label`: `XIIIe s.²`
- `example`: `vinum: [vín] > [vĩ́n] (p.76)`
- `example_source`: `leonard`
- `source`: `L p.76-78`

## `nasal_i_u_ouv` (nouvelle règle)
- `id`: `nasal_i_u_ouv`
- `name`: `ouverture des nasales`
- `change`: `ĩ > ẹ̃ > ę̃ ; ü̃ > œ̣̃ > œ̨̃`
- `conditions`: `ouverture de deux degrés des nasales populaires ou entravées; la forme savante (syllabe libre) garde ĩ, ü̃`
- `date_start`: `1300`
- `date_end`: `1399`
- `date_label`: `XIVe s.`
- `after`: `nasal_i_u`
- `example`: `vinum: [vĩ́n] > [vę̃́n] (p.76)`
- `example_source`: `leonard`
- `source`: `L p.76-78`

## `trit_ie_i` (nouvelle règle)
- `id`: `trit_ie_i`
- `name`: `coalescence`
- `change`: `íę̯i̯ > íi̯i̯ > í ; íẹ̯i̯ > íi̯i̯ > í`
- `conditions`: `triphtongue íę̯ + i̯: assimilation immédiate de l'élément médian (VIIe s. yod voyelle, IXe s. yod consonne)`
- `date_start`: `600`
- `date_end`: `899`
- `date_label`: `VIIe-IXe s.`
- `after`: `coalesc_y`
- `example`: `medium: [míę̯i̯] > [mí] (p.47-48)`
- `example_source`: `leonard`
- `source`: `L p.47-48, p.55-63`

## `trit_uo_i` (nouvelle règle)
- `id`: `trit_uo_i`
- `name`: `coalescence`
- `change`: `úọ̯i̯ > úę̯i̯ > úi̯ > ǘi̯ ; úǫ̯i̯ > úę̯i̯ > úi̯ > ǘi̯`
- `conditions`: `triphtongue úǫ̯ + i̯ (~Xe s.): i̯ antériorise ǫ > ę, assimile le médian, ú > ǘ; ensuite bascule et consonif (XIIe s.²: ẅí)`
- `date_start`: `900`
- `date_end`: `999`
- `date_label`: `Xe s.`
- `after`: `coalesc_y`
- `example`: `postius: [púǫ̯i̯s] > [púę̯i̯s] (p.62-63)`
- `example_source`: `leonard`
- `source`: `L p.62-63`

## `au_u_coalesc` (nouvelle règle)
- `id`: `au_u_coalesc`
- `name`: `coalescence`
- `change`: `ǫ́u̯ > ọ́u̯ > ẹ́u̯`
- `conditions`: `ǫ (< au̯) + u̯ final en hiatus (dès le Ve s.): francien ǫ́u̯ > ọ́u̯ > ẹ́u̯, puis eu_oeu et oeu_oe (peu); Ouest ọ́u̯ > u (pou)`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `au_monoph`
- `example`: `paucum: [pǫ́u̯] > [pọ́u̯] (p.64)`
- `example_source`: `leonard`
- `source`: `L p.64`

## `trit_uo_u` (nouvelle règle)
- `id`: `trit_uo_u`
- `name`: `coalescence`
- `change`: `úọ̯u̯ > úę̯u̯ > ǘę̯u̯ > ǘœ̣̯u̯`
- `conditions`: `triphtongue úǫ̯ + u̯ (XIe s.): seconde différenciation ọ > ę, ú > ǘ, labialisation ę > œ̣`
- `date_start`: `1000`
- `date_end`: `1099`
- `date_label`: `XIe s.`
- `example`: `locum: [lúọ̯u̯] > [lúę̯u̯] (p.66-67)`
- `example_source`: `leonard`
- `source`: `L p.66-67`

## `trit_uo_u_reduc` (nouvelle règle)
- `id`: `trit_uo_u_reduc`
- `name`: `dissimilation`
- `change`: `ü̯œ̣́u̯ > i̯œ̣́u̯ > yœ̣́ ; ü̯œ̣́u̯ > œ̣́u̯ > œ̣́`
- `conditions`: `après la bascule (ü̯œ̣́u̯, XIIe s.): dissimilation partielle ü̯ > i̯ (lieu, yeux); totale après f, v, k, g (feu, jeu)`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.²`
- `after`: `trit_uo_u`
- `example`: `locum: [lü̯œ̣́u̯] > [li̯œ̣́u̯] (p.66-67)`
- `example_source`: `leonard`
- `source`: `L p.66-67, p.100-101`

## `trit_ie_u` (nouvelle règle)
- `id`: `trit_ie_u`
- `name`: `labialisation`
- `change`: `íę̯u̯ > íœ̣̯u̯ ; íẹ̯u̯ > íœ̣̯u̯`
- `conditions`: `íę̯ + u̯ (coalescence ou ł vocalisé): labialisation du médian; puis bascule (i̯œ̣́u̯), consonif (yœ̣́u̯) et oeu_oe (yœ̣́)`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `example`: `deum: [díę̯u̯] > [díœ̣̯u̯] (p.65)`
- `example_source`: `leonard`
- `source`: `L p.63-66, p.98`

## `labial_y` (nouvelle règle)
- `id`: `labial_y`
- `name`: `fausse palatalisation`
- `change`: `p + y > p + t͜š ; b + y > b + d͜ž ; v + y > v + d͜ž ; m + y > n + d͜ž`
- `conditions`: `labiale + y: les labiales ne se palatalisent pas; y se renforce en chuintante (yod sourd après p); m se dentalise en n; la labiale implosive tombe vers le IXe s. (labiales_impl)`
- `date_start`: `200`
- `date_end`: `399`
- `date_label`: `IIIe-IVe s.`
- `after`: `hiatus_y_w`
- `example`: `sapiatis: [sapyátẹs] > [sapt͜šátẹs] (p.160)`
- `example_source`: `leonard`
- `source`: `L p.160-163`

## `mny_mmy` (nouvelle règle)
- `id`: `mny_mmy`
- `name`: `assimilation`
- `change`: `mny > mmy`
- `conditions`: `mny s'assimile en mmy avant la palatalisation de ny (IIe s.); suit ensuite m + y > nd͜ž (labial_y)`
- `date_start`: `0`
- `date_end`: `99`
- `date_label`: `avant le IIe s.`
- `after`: `hiatus_y_w`
- `example`: `calumniam: [kalŭ́mnya] > [kalŭ́mmya] (p.163)`
- `example_source`: `leonard`
- `source`: `L p.163-164`

## `palat_ng_ei` (nouvelle règle)
- `id`: `palat_ng_ei`
- `name`: `palatalisation`
- `change`: `ṅg > n̮d̮ > n̮n̮ ; ṅk > n̮t̮ > n̮n̮ ; ng > n̮d̮ > n̮n̮ ; nk > n̮t̮ > n̮n̮`
- `conditions`: `ṅ + k, g devant e, i (n écrit pour ṅ admis); n̮n̮ entrave la tonique; implosif: i̯n̮ (VIIe s.) par depal`
- `date_start`: `200`
- `date_end`: `299`
- `date_label`: `IIIe s.`
- `example`: `pungit: [pŭ́ṅgẹt] > [pŭ́n̮n̮ẹt] (p.139)`
- `example_source`: `leonard`
- `source`: `L p.139`

## `palat_ng_y` (nouvelle règle)
- `id`: `palat_ng_y`
- `name`: `palatalisation`
- `change`: `ṅy > n̮ ; ny > n̮`
- `conditions`: `ṅ devant le y issu de k implosif (ṅ + k + t, s; kg_preconson): ṅ > n̮; le yod de transition suit par yod_transition; y > i̯ au VIIe s.`
- `date_start`: `300`
- `date_end`: `349`
- `date_label`: `IVe s.¹`
- `after`: `kg_preconson`
- `example`: `punctum: [pŭ́ṅyt̮ŭ] > [pŭ́n̮t̮ŭ] (p.87-88)`
- `example_source`: `leonard`
- `source`: `L p.87-88, p.137-138`

## `kw_forte` (nouvelle règle)
- `id`: `kw_forte`
- `name`: `réduction`
- `change`: `kw > k ; gw > g ; ku̯ > k ; gu̯ > g`
- `conditions`: `labiovélaire en position forte (initiale ou après consonne); intervocalique: gw > γw > w (non traité)`
- `date_start`: `1000`
- `date_end`: `1099`
- `date_label`: `XIe s.`
- `example`: `linguam: [lẹ̃́ngwe̥] > [lẹ̃́nge̥] (p.176)`
- `example_source`: `leonard`
- `source`: `L p.176-177`

## `w_germ` (nouvelle règle)
- `id`: `w_germ`
- `name`: `renforcement`
- `change`: `w > gw`
- `conditions`: `w initial germanique (le w latin est déjà v au IIIe s.: w_init_beta, beta_v)`
- `date_start`: `400`
- `date_end`: `499`
- `date_label`: `Ve s.`
- `example`: `werra: [wę́rra] > [gwę́rra] (p.176)`
- `example_source`: `leonard`
- `source`: `L p.176`

## `gw_germ_g` (nouvelle règle)
- `id`: `gw_germ_g`
- `name`: `réduction`
- `change`: `gw > g`
- `conditions`: `gw issu du w germanique perd son appendice labial`
- `date_start`: `1100`
- `date_end`: `1199`
- `date_label`: `XIIe s.`
- `after`: `w_germ`
- `example`: `werra: [gwę́rre̥] > [gę́rre̥] (p.176)`
- `example_source`: `leonard`
- `source`: `L p.176`

## `palat_ssy` (nouvelle règle)
- `id`: `palat_ssy`
- `name`: `palatalisation`
- `change`: `ssy > ss̮ > s̮s̮`
- `conditions`: `ss + y (IIe s.): palatalisation de la géminée, puis yod de transition (yod_transition); pas de sonorisation; ss > s au VIIe s.`
- `date_start`: `100`
- `date_end`: `199`
- `date_label`: `IIe s.`
- `after`: `hiatus_y_w`
- `example`: `*bassiare: [bassyáre] > [bas̮s̮áre] (p.152)`
- `example_source`: `leonard`
- `source`: `L p.152-153`

## `yod_bry` (nouvelle règle)
- `id`: `yod_bry`
- `name`: `yod de transition`
- `change`: `βry > yβr ; bry > ybr ; pry > ypr ; try > ytr`
- `conditions`: `b, p, t + r + y intervocaliques: le yod de transition se place devant l'occlusive (IVe s.¹); i̯ au VIIe s.`
- `date_start`: `300`
- `date_end`: `349`
- `date_label`: `IVe s.¹`
- `after`: `hiatus_y_w`
- `example`: `ebrium: [ẹ́βryu] > [ẹ́yβru] (p.154)`
- `example_source`: `leonard`
- `source`: `L p.154-155`

## `ae_ouv` (nouvelle règle)
- `id`: `ae_ouv`
- `name`: `monophtongaison`
- `change`: `ae > ę`
- `conditions`: `diphtongue latine ae (cas général: caelum); les ae fermés en ẹ dès le Ier s. relèvent de ae_oe`
- `date_start`: `100`
- `date_end`: `199`
- `date_label`: `IIe s.`
- `example`: `caelum: [káelŭ] > [kę́lŭ] (p.10)`
- `example_source`: `leonard`
- `source`: `L p.10`
