# Plano da Fase 4: catálogo em lotes

Gerado por `revisao/gerar_plano_fase4.py` a partir de `src/tools/rules_v3.csv` (somente leitura), comparado com `motor/rules.csv` e o código de `motor/regras.py`. 145 regras ativas: igual 43; mudou 65; sem código 37. 18 lotes de até 10, por século.

Fonte: a coluna `source` da V3 (L = Léonard, S = skill) e o capítulo da skill que cobre essas páginas. A página vale só depois da sua conferência no livro (D-1). Regra sem apoio na fonte fica INCERTA.

## Lote 1 (époque archaïque, achevé avant le Ier s. ap. J.-C. … fin du Ier s. av. J.-C.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `amuis_n_s` | ns > s | -300–-1 | mudou: change, conditions | S; L p.15 | ch01 | corrigida na Fase 3 (C2); exemplo contaminado (D-8): trocar; V3 pede conferência |
| `amuis_m_final` | m > Ø | -100–-1 | igual | S; L p.15 | ch01 | — |
| `syncope_pen` | V > Ø | -100–499 | igual | S (archaïque: débuts de la syncope); L p.19 | ch02 | V3 pede conferência |
| `hiatus_y_w` | ĭ, ĕ > y ; ŭ > w | -50–-1 | igual | S (époque classique); L p.14-15 | ch01 | V3 pede conferência |
| `hiatus_accent` | íV > yV́ ; éV > yV́ | -50–-1 | mudou: change, conditions, after | L p.15 | ch01 | — |

## Lote 2 (Ier s. … avant le IIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `amuis_h` | h > Ø | 0–99 | igual | L p.16, p.40 | ch01, ch03 | V3 pede conferência |
| `b_w_spirant` | V + b > V + β ; V + w > V + β ; V + br > V + βr ; V + wr > V + βr | 0–99 | mudou: change, conditions | S (b: fin de la République); L p.102, p.43 | ch08, ch03 | — |
| `w_init_beta` | w > β | 0–99 | mudou: conditions | S; L p.176 | ch12 | V3 pede conferência |
| `dy_gy` | dy, gy > yy | 0–99 | mudou: conditions | S; L p.55, p.47 | ch05, ch04 | — |
| `ae_oe` | oe > ẹ ; ae > ẹ | 0–99 | mudou: change, conditions, date_end | L p.10 | ch01 | mudança da V3 D-3: conferir na fonte |
| `mny_mmy` | mny > mmy | 0–99 | sem código | L p.163-164 | ch11 | — |

## Lote 3 (IIe s. … au moment de la palatalisation)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `prothese` | s + C > ĭs + C | 100–199 | mudou: change, conditions | S (Ier s.); L p.15 | ch01 | V3 pede conferência |
| `kt_ps` | kty > tty | 100–199 | mudou: change, conditions, date_start, date_end | S; L p.148 | ch10 | — |
| `boulev_voc_e_o` | ĕ > ę ; ŏ > ǫ ; ē > ẹ ; ō > ọ ; ā, ă > a | 100–499 | mudou: date_end | L p.10 | ch01 | — |
| `palat_ky` | k + y > k̮ > t̮ > t͜s | 100–199 | igual | S (fin Ier-IIe); L p.119 | ch10 | V3 pede conferência |
| `palat_ty` | t + y > t̮ > t͜s | 100–199 | mudou: conditions | S; L p.146 | ch10 | — |
| `palat_ly` | l + y > l̮ | 100–199 | mudou: conditions | S; L p.141 | ch10 | V3 pede conferência |
| `palat_ny` | n + y > n̮ | 100–199 | igual | S; L p.132 | ch10 | — |
| `palat_sy` | s + y > s̮ | 100–199 | mudou: conditions | S; L p.150, p.52 | ch10, ch04 | — |
| `palat_ry` | r + y > r̮ | 100–349 | mudou: date_start | S; L p.153 (non lu) | ch10 | V3 pede conferência |
| `yod_transition` | V + C̮ > V y C̮ | 100–399 | mudou: conditions | L p.52, p.129, p.150 | ch04, ch10 | V3 pede conferência |

## Lote 4 (IIe s. … IIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `palat_ssy` | ssy > ss̮ > s̮s̮ | 100–199 | sem código | L p.152-153 | ch10 | — |
| `ae_ouv` | ae > ę | 100–199 | sem código | L p.10 | ch01 | mudança da V3 D-3: conferir na fonte |

## Lote 5 (IIIe s. … IIe s. (y) ; IIIe s. (e,i))

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `boulev_quant` | V́ libre > V̄́ | 200–299 | mudou: change | S (Ier s.); L p.11 | ch01 | corrigida na Fase 3 (C1) |
| `boulev_voc_i` | ĭ > ẹ | 200–299 | igual | S (début IIIe); L p.10 | ch01 | — |
| `syncope_pret` | V > Ø ; V > ẹ | 200–499 | mudou: change, conditions | L p.20 | ch02 | — |
| `epenthese` | n+r > ndr ; m+r > mbr ; m+l > mbl ; l+r > ldr ; s+r > str ; z+r > zdr | 200–399 | mudou: conditions | S (fin IIIe-début IVe); L p.179 | ch12 | V3 pede conferência |
| `velar_l` | l > ł | 200–899 | mudou: conditions, date_end | L p.89 | ch07 | corrigida na Fase 3 (C4) |
| `diph_romane_e` | ę́ > ę́ę > íę | 200–299 | igual | S (début IIIe); L p.32 | ch03 | — |
| `palat_ngn` | ṅn > n̮n̮ | 200–299 | mudou: change, conditions | L p.137 | ch10 | — |
| `palat_ke` | k + e, i > k̮ | 200–299 | igual | S (début IIIe); L p.121 | ch10 | — |
| `dental_ke` | k̮ > t̮ | 200–299 | mudou: conditions | L p.121 | ch10 | — |
| `assib_ke` | t̮ > t͜s | 200–299 | igual | L p.121 | ch10 | — |

## Lote 6 (IIIe s. … IIIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `palat_ke_interv` | V + k + e, i > V + y + t͜s | 200–299 | mudou: change, conditions, date_end | L p.129 | ch10 | — |
| `spir_g_ei` | V + g + e, i > γ > y > yy | 200–299 | igual | S (début IIIe); L p.165 | ch11 | V3 pede conferência |
| `y_init` | yy > d̮ > d͜ž ; y > d̮ > d͜ž | 200–299 | mudou: change, conditions | S (début IIIe: [j] initial > [ɟ]); L p.156 | ch11 | — |
| `beta_v` | β > v | 200–299 | mudou: conditions | S (début IIIe); L p.102, p.105 | ch08 | — |
| `beta_amuis` | β > Ø ; β + ŭ > u̯ | 200–299 | mudou: change, conditions, date_start, date_end | S; L p.43, p.102 | ch03, ch08 | — |
| `kg_preconson` | ks > ys ; kt > yt | 200–299 | mudou: change, conditions, date_start, date_end | S; L p.48, p.170 | ch04, ch11 | corrigida na Fase 3 (C3) |
| `palat_ge_forte` | g > g̮ > d̮ > d͜ž | 200–299 | sem código | L p.123, p.125 | ch10 | — |
| `kl_gl_interv` | kl > χl > yl > l̮ ; gl > γl > yl > l̮ | 200–299 | sem código | L p.144-146 | ch10 | — |
| `labial_y` | p + y > p + t͜š ; b + y > b + d͜ž ; v + y > v + d͜ž ; m + y > n + d͜ž | 200–399 | sem código | L p.160-163 | ch11 | — |
| `palat_ng_ei` | ṅg > n̮d̮ > n̮n̮ ; ṅk > n̮t̮ > n̮n̮ ; ng > n̮d̮ > n̮n̮ ; nk > n̮t̮ > n̮n̮ | 200–299 | sem código | L p.139 | ch10 | — |

## Lote 7 (IVe s. … seconde moitié du IVe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `boulev_voc_u` | ŭ > ọ | 300–399 | igual | S (fin IIIe-début IVe); L p.10 | ch01 | — |
| `diph_romane_o` | ǫ́ > ǫ́ǫ > úǫ | 300–399 | igual | S (fin IIIe-début IVe); L p.34 | ch03 | — |
| `kr_gr_yr` | kr > γr > yr ; gr > γr > yr | 300–499 | sem código | L ch.11 | — | V3 pede conferência |
| `palat_ng_y` | ṅy > n̮ ; ny > n̮ | 300–349 | sem código | L p.87-88, p.137-138 | ch06, ch10 | — |
| `yod_bry` | βry > yβr ; bry > ybr ; pry > ypr ; try > ytr | 300–349 | sem código | L p.154-155 | ch10 | — |
| `init_fermeture` | ę > ẹ ; ǫ > ọ | 350–399 | mudou: date_start | L p.17 | ch02 | — |
| `diph_cond_e` | ę́ > ę́ę > íę | 350–399 | mudou: change, conditions | L p.47 | ch04 | V3 tirou o ̯ olhando o dev: não copiar (D-5) |
| `sonorisation` | V + p > V + b ; V + t > V + d ; V + k > V + g ; V + f > V + β ; V + s > V + z ; V + kw > V + gw ; y + t͜s > y + d͜z ; y + t͜š > y + d͜ž | 350–399 | mudou: change, conditions | S; L p.106 | ch08 | — |
| `gemin_ll_long` | ll > l | 350–399 | sem código | L p.177 | ch12 | — |
| `diph_cond_o` | ǫ́ > ǫ́ǫ > úǫ | 350–399 | sem código | L p.47-50 | ch04 | V3 tirou o ̯ olhando o dev: não copiar (D-5) |

## Lote 8 (Ve s. … fin Ve s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `boulev_voc_u_final` | ŭ > ọ | 400–499 | igual | L p.10 | ch01 | — |
| `g_ou_amuis` | g > γ > Ø | 400–499 | mudou: change, conditions, date_start, date_end | S; L p.111 | ch08 | V3 pede conferência |
| `b_v` | b (< p) > β > v | 400–449 | igual | S; L p.106 | ch08 | — |
| `g_a_y` | g > γ > y > yy | 400–449 | mudou: change, conditions | S; L p.124, p.167 | ch10, ch11 | V3 pede conferência |
| `palat_ka` | k + a > k̮ | 400–499 | mudou: conditions | S (1re moitié Ve); L p.124 | ch10 | — |
| `dental_ka` | k̮ > t̮ | 400–499 | igual | L p.124 | ch10 | — |
| `assib_ka` | t̮ > t͜š | 400–499 | igual | L p.124 | ch10 | — |
| `palat_ga` | g + a > d͜ž | 400–499 | mudou: conditions, after | S; L p.126 (non lu) | ch10 | V3 pede conferência |
| `w_germ` | w > gw | 400–499 | sem código | L p.176 | ch12 | — |
| `au_monoph` | au̯ > aǫ > âǫ > ǫ́ | 450–499 | mudou: change, conditions | S; L p.10, p.43 | ch01, ch03 | — |

## Lote 9 (Ve s.² … VIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `bartsch_1` | á > ẹ́ > íę | 450–499 | mudou: change, conditions, date_end, after | L p.51-52 | ch04 | V3 tirou o ̯ olhando o dev: não copiar (D-5) |
| `spir_d` | d > δ | 500–599 | igual | L p.24 | ch02 | V3 pede conferência |
| `diph_fr_a` | á > áę | 500–599 | mudou: change | L p.41 | ch03 | — |
| `diph_fr_e` | ẹ́ > ẹ́ẹ > ẹ́i̯ | 500–599 | igual | L p.36 | ch03 | — |
| `diph_fr_o` | ọ́ > ọ́u | 500–599 | mudou: change | L p.39-40 | ch03 | V3 tirou o ̯ olhando o dev: não copiar (D-5) |
| `a_init_palat` | a > ẹ | 500–599 | mudou: change, after | L p.53 | ch04 | V3 pede conferência |
| `e_ferme_palat` | ẹ́i̯ > íi̯ > í | 500–599 | igual | L p.53 | ch04 | — |

## Lote 10 (VIIe s. … VIIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `nasal_prefermeture` | ę > ẹ ; ǫ > ọ ; áę > ái̯ | 600–699 | mudou: conditions, after | L p.69 | ch06 | — |
| `monoph_ae` | áę > ę̄́ | 600–699 | igual | L p.41 | ch03 | — |
| `diph_ie_rappr` | íę > íẹ | 600–699 | igual | L p.32 | ch03 | — |
| `diph_uo_rappr` | úǫ > úọ | 600–699 | igual | L p.34 | ch03 | — |
| `amuis_fin` | V > Ø | 600–699 | mudou: conditions | L p.23 | ch02 | — |
| `affaib_fin` | a > e̥ ; V > e̥ | 600–699 | mudou: change | L p.23 | ch02 | — |
| `depal` | t͜š > tš ; t͜s > ts ; d͜ž > dž ; d͜z > dz ; s̮ > s ; z̮ > z ; n̮ implosif > i̯n̮ ; r̮ > r | 600–699 | mudou: change, conditions | L p.119, p.124, p.132, p.150 | ch10 | V3 pede conferência |
| `gemin` | CC > C (yy > y) | 600–699 | mudou: conditions | L p.177 | ch12 | — |
| `assourd` | b > p ; d > t ; g > k ; δ > θ ; v > f ; z > s | 600–699 | igual | L p.116 | ch09 | — |
| `epenth_t` | ns > nts ; n̮s > n̮ts | 600–699 | mudou: change, conditions | L p.137 | ch10 | — |

## Lote 11 (VIIe s. … Xe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `groupe_3c` | CCC > CC ; ttš > tš | 600–699 | mudou: change, conditions | L p.179 | ch12 | — |
| `coalesc_y` | V + y > V i̯ | 600–899 | mudou: conditions, date_start | L p.55, p.165 | ch05, ch11 | — |
| `trit_ie_i` | íę̯i̯ > íi̯i̯ > í ; íẹ̯i̯ > íi̯i̯ > í | 600–899 | sem código | L p.47-48, p.55-63 | ch04, ch05 | — |
| `u_long_palat` | u > ü | 700–799 | igual | S (IVe s.?); L p.18 | ch02 | V3 pede conferência |
| `labiales_impl` | p, b, v + s, t > f > Ø ; m + C > n | 800–899 | mudou: change, conditions | L p.179 | ch12 | mudança da V3 D-4: conferir na fonte |
| `t_final_apres_V` | t > Ø ; θ > Ø | 800–1099 | igual | L p.115 | ch09 | — |
| `nasal_diph_2` | V i̯ > V ĩ | 900–999 | mudou: change, conditions, after | L p.69 | ch06 | — |
| `trit_uo_i` | úọ̯i̯ > úę̯i̯ > úi̯ > ǘi̯ ; úǫ̯i̯ > úę̯i̯ > úi̯ > ǘi̯ | 900–999 | sem código | L p.62-63 | ch05 | — |

## Lote 12 (XIe s. … XIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `nasal_a` | a + n/m > ã | 1000–1099 | igual | L p.71 | ch06 | — |
| `nasal_e` | ẹ + n/m > ẹ̃ | 1000–1099 | mudou: change, conditions, after | L p.69, p.141 | ch06, ch10 | — |
| `nasal_diph_1` | áị̯ > á̃ị̯̃ ; ẹ́i̯ > ẹ̃́ĩ̯ | 1000–1099 | mudou: change, conditions | L p.69 | ch06 | — |
| `vocal_l` | ł + C > u̯ + C (diphtongue par coalescence) | 1000–1099 | mudou: conditions | L p.89 | ch07 | — |
| `ferm_e_long` | ę̄́ > ẹ̄́ | 1000–1099 | igual | L p.41 | ch03 | — |
| `init_centr` | ẹ > e̥ | 1000–1099 | igual | L p.17 | ch02 | — |
| `s_preconson` | s > Ø | 1000–1299 | igual | L p.177 | ch12 | V3 pede conferência |
| `delta_amuis` | δ > Ø | 1000–1099 | sem código | L ch.8 | — | V3 pede conferência |
| `eau_transition` | ę́u̯ > ę́a̯u̯ | 1000–1099 | sem código | L p.94-95 | ch07 | — |
| `iu_l_i` | iu̯ > i ; üu̯ > ü | 1000–1099 | sem código | L p.97 | ch07 | — |

## Lote 13 (XIe s. … XIe s.²-XIIe s.¹)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `trit_uo_u` | úọ̯u̯ > úę̯u̯ > ǘę̯u̯ > ǘœ̣̯u̯ | 1000–1099 | sem código | L p.66-67 | ch05 | — |
| `kw_forte` | kw > k ; gw > g ; ku̯ > k ; gu̯ > g | 1000–1099 | sem código | L p.176-177 | ch12 | — |
| `nasal_e_ouv` | ẹ̃ > ã (entravé ou initial) ; ẹ̃ tonique libre > ę̃ | 1050–1099 | mudou: conditions | L ch.6 pp.71-73 | ch06 | — |
| `ou_eu` | ọ́u̯ > ẹ́u̯ | 1050–1099 | igual | L p.39-40 | ch03 | — |
| `uo_ue` | úọ > úę | 1050–1149 | igual | L p.34 | ch03 | — |

## Lote 14 (XIIe s.¹ … XIIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `ei_oi` | ẹ́i̯ > ǫ́i̯ | 1100–1149 | igual | L p.36 | ch03 | — |
| `eu_oeu` | ẹ́u̯ > œ̣́u̯ | 1100–1149 | igual | L p.40 | ch03 | — |
| `init_ouverture` | ẹ > ę | 1100–1199 | igual | L p.17 | ch02 | — |
| `ai_e` | ai̯ > ẹi̯ > ę | 1100–1199 | mudou: conditions, after | L p.55-56 | ch05 | — |
| `init_o_u` | ọ > u | 1100–1199 | sem código | L p.17 | ch02 | — |
| `e_ton_entr_ouv` | ẹ́ > ę́ | 1100–1199 | sem código | L p.28-32 | ch03 | — |
| `depal_n_impl` | n̮ > n | 1100–1199 | sem código | L p.132 | ch10 | — |
| `eau_bascule` | ę́a̯u̯ > ẹ̯áu̯ > e̥̯áu̯ | 1100–1199 | sem código | L p.94-95 | ch07 | — |
| `o_l_u` | ǫ́u̯ > ọ́u̯ > úu̯ > ú ; ọ́u̯ > úu̯ > ú | 1100–1199 | sem código | L p.96 | ch07 | — |
| `au_u_coalesc` | ǫ́u̯ > ọ́u̯ > ẹ́u̯ | 1100–1199 | sem código | L p.64 | ch05 | — |

## Lote 15 (XIIe s.² … XIIe²)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `trit_uo_u_reduc` | ü̯œ̣́u̯ > i̯œ̣́u̯ > yœ̣́ ; ü̯œ̣́u̯ > œ̣́u̯ > œ̣́ | 1100–1199 | sem código | L p.66-67, p.100-101 | ch05, ch07 | — |
| `trit_ie_u` | íę̯u̯ > íœ̣̯u̯ ; íẹ̯u̯ > íœ̣̯u̯ | 1100–1199 | sem código | L p.63-66, p.98 | ch05, ch07 | — |
| `gw_germ_g` | gw > g | 1100–1199 | sem código | L p.176 | ch12 | — |
| `oi_ue` | ǫ́i̯ > úẹ̯ | 1150–1199 | mudou: date_start | L p.36 | ch03 | — |
| `bascule` | V́V > VV́ | 1150–1249 | mudou: change, conditions | L p.32, p.36 | ch03 | — |
| `consonif` | u̯ > w ; i̯ > y ; ü̯ > ẅ | 1150–1249 | mudou: change | L p.32, p.36, p.60 | ch03, ch05 | — |
| `o_nasal` | ọ + n/m > ọ̃ | 1150–1199 | mudou: conditions, date_start, after | L p.69 | ch06 | — |
| `ue_oe` | úę > ǘœ̣ > œ̣́ | 1150–1299 | sem código | L p.34-35 | ch03 | V3 pede conferência |
| `o_ton_entr_u` | ọ́ > ú | 1150–1199 | sem código | L p.28-32 | ch03 | — |

## Lote 16 (XIIIe¹ … XIIIe s.²)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `oeu_oe` | œ̣́u̯ > œ̣́ | 1200–1249 | mudou: date_start | L p.40 | ch03 | — |
| `o_nasal_ouv` | ọ̃ > ǫ̃ | 1200–1299 | igual | L p.40 | ch03 | — |
| `we_ouv` | wẹ́ > wę́ | 1200–1299 | mudou: change, conditions, after | L p.36 | ch03 | — |
| `reduc_affr` | tš > š ; ts > s ; dž > ž ; dz > z | 1200–1299 | igual | L p.119, p.124, p.156 | ch10, ch11 | — |
| `s_final` | s > (z) > Ø | 1200–1299 | igual | L p.116 | ch09 | — |
| `t_final_apres_C` | t > Ø | 1200–1299 | igual | L p.115 | ch09 | — |
| `y_amuis` | y > Ø | 1200–1299 | igual | L p.56 | ch05 | — |
| `l_mouille_y` | l̮ > y | 1200–1799 | igual | L p.141 | ch10 | — |
| `we_wa` | wę́ > wá | 1200–1799 | mudou: date_start | L p.39 | ch03 | — |
| `nasal_i_u` | i + n/m > ĩ ; ü + n/m > ü̃ | 1250–1299 | sem código | L p.76-78 | ch06 | — |

## Lote 17 (XIVe s. … fin XVIe-1re moitié XVIIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `hiatus_e` | e̥ > Ø ; ọ > w | 1300–1399 | mudou: change, conditions | L p.24 | ch02 | — |
| `r_final` | r > Ø | 1300–1399 | igual | L p.116 | ch09 | — |
| `nasal_i_u_ouv` | ĩ > ẹ̃ > ę̃ ; ü̃ > œ̣̃ > œ̨̃ | 1300–1399 | sem código | L p.76-78 | ch06 | — |
| `e_central_oe` | e̥ > œ | 1400–1499 | mudou: conditions | L p.23 | ch02 | — |
| `eau_monoph` | e̥̯áu̯ > œ̯áu̯ > œ̯ọ́ > ọ́ | 1400–1699 | sem código | L p.94-95 | ch07 | — |
| `au_l_o` | au̯ > ọ | 1500–1599 | sem código | L p.90-91 | ch07 | — |
| `erasme` | œ > ẹ ; u initial > ọ | 1550–1599 | sem código | L p.18 | ch02 | V3 pede conferência |
| `loi_position` | œ̣ > œ̨ ; ẹ > ę (devant consonne articulée) | 1550–1799 | mudou: conditions, date_end | L p.34, p.40 | ch03 | — |
| `denasal` | Ṽ + n implosive > Ṽ ; Ṽ + n explosive > V + n | 1575–1649 | mudou: conditions | L p.70 | ch06 | — |

## Lote 18 (XVIIe s. … XVIIe s.)

| regra | mudança | data | situação no motor | fonte V3 | skill | alertas |
|---|---|---|---|---|---|---|
| `retab_fin` | Ø > R ; Ø > C | 1600–1699 | mudou: change, conditions | L p.116 | ch09 | — |
| `oe_final_amuis` | œ > e̥ > Ø | 1600–1699 | mudou: change | L p.23 | ch02 | — |
| `r_uvulaire` | r > R | 1600–1699 | igual | L p.40 | ch03 | — |
| `gemin_rr` | rr > r | 1600–1699 | sem código | L p.177 | ch12 | — |
