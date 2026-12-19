# Auditoria offline Fase F — `rules.csv` → `rules_v3.csv` (base para a V3)

- **Escopo:** somente `src/tools/rules.csv` (113 regras). V1 e V2teste preservadas; nenhum arquivo de pipeline alterado (`configs/qwen8b_boost*.json`, `src/agent_boost*.py`, `src/run.py`, `src/prompts.py`, `src/tools/rules.csv`, `src/tools/rule_filter.py`, `src/tools/check.py`, `runs/**` intocados).
- **Fonte de verdade:** skill `leonard-phonetique-historique` atualizada — `reference-guide.md` (§2 tabela cronológica mestra, §3 síntese por capítulo, §5 fichas), `chapters/ch01–ch13`, `cheatsheet.md`, `glossary.md`, `patterns.md`.
- **Método:** inventário mecânico (Explore) + 3 clusters independentes (A: ch01–03; B: ch04–07; C: ch08–13) + merge do orquestrador + verificador independente. Regra de decisão: **sem evidência na skill = DÚVIDA, nunca chute**; nenhuma regra criada/removida/fundida (entrega fixa: 113 IDs, mesmos cabeçalhos).
- **Reprodutibilidade:** as correções aplicadas estão literalmente no dicionário `CORRECTIONS` de `auditoria_rules_v3/audit_rules.py` (rodar o script regenera `rules_v3.csv`, `diff_summary.md` e `pool_simulation.txt`). Detalhe campo a campo: `diff_summary.md`.

## Resumo executivo

| Veredito | n | Significado |
|---|---:|---|
| OK | 37 | Mantida sem alteração na v3 |
| CORRIGIR | 66 | Corrigida na v3 (ver `diff_summary.md`) |
| DÚVIDA | 6 | Mantida; evidência divergente/ausente — decisão humana |
| SEM-FONTE | 4 | Mantida; sem fonte Léonard localizável — decisão humana |
| **Total** | **113** | |

Antes/depois estrutural: `_patterns(change) is None` cai de 7 para 2 regras (restam `prothese` e `retab_fin`, inserções `Ø > X` ilegíveis **por desenho** do filtro — limitação do filtro, não erro da regra).

## Casos-semente (verificação obrigatória)

| Caso | Resultado |
|---|---|
| `sonorisation` | **CORRIGIR (pós-verificação).** `change` reescrito sem subcasos `pr/tr/kr` sem evidência IVe²: `V + p > V + b ; V + t > V + d ; V + k > V + g ; V + f > V + β ; V + s > V + z ; V + kw > V + gw ; y + t͜s > y + d͜z ; y + t͜š > y + d͜ž`; condições: "consonne sourde entre voyelles (aussi devant r); aussi les affriquées après yod de transition (yt͜s > yd͜z, yt͜š > ydž)" (Ref §2 IVe² l.121; Cap.8 l.225). Simulação: sai do pool de `[kantā́rē]` (k inicial/appuyée). Evidência: ch08 pp.105–108. |
| `b_w_spirant` | **CORRIGIR.** `change: V + b > V + β ; V + w > V + β ; V + br/wr > V + βr`; condições: *b* intervocalique (jamais initiale), *w* intervocalique. Simulação: sai do pool de `[bŏnĭtā́tĕ]` (b inicial). *w* inicial fica em `w_init_beta` (corrigida com exemplo `videre`). Evidência: Ref §2 Ier s.; Ch8:18; Ch12:16. |
| `beta_v` / `beta_amuis` | **CORRIGIR (pós-verificação).** Removidos "préférence à la suivante", "-ívi" (sem evidência) e corrigida "branche Φ > β: Ve s." → "IVe²" (Ref §2 IVe² l.121; Cap.8 l.225, errata §7 l.429). |
| `palat_ka` | **CORRIGIR (conditions).** Confirmado Ve s., position forte. Acrescentado o relógio da síncope: síncope <IVe² ⇒ k forte ⇒ `š`; síncope >IVe² ⇒ `k>g` ⇒ `palat_ga`/`ž` (Ch10:23,83). |
| `g_a_y` | **CORRIGIR.** `change: g > γ > y`; condições: após `a,e,i`, devant `a`; **jamais após `o,u`** (blocage vélaire → `g_ou_amuis`). Evidência: Ch11:28–29,71. Ramo "devant u final" (Straka) segue em `to_check` como DÚVIDA. |
| `syncope_pen` | **OK.** Condições/datas conferem (Ch2 pp.19–20). |
| `boulev_quant` | **CORRIGIR.** Removido fragmento frasal do `change` (2ª alternativa sem `>` tornava a regra ilegível ao filtro); resta `V́ libre > V̄́`. Evidência: Ref §2 IIIe; Ch1 pp.10–11. |
| `boulev_voc_e_o` | **CORRIGIR.** `date_end 199→499` (segmento `ā,ă > a` é IIe–Ve s.). Evidência: Ch1 Tabela 1, p.10. |
| `nasal_*` | **CORRIGIR (b)(e)(diph_1)(diph_2).** Pré-fechamento VIIe como pré-requisito (`after=nasal_prefermeture`); imunidade de `ə`; abertura só pós-monotongação. Evidência: Ch6 pp.69–88. Lacuna: `nasal_i`/`nasal_ü` ausentes (ver Dúvidas). |
| `s_preconson` | **CORRIGIR (date_label).** `XIe¹ (devant sonore) ; XIIe² (devant sourde)`; numérico 1000–1299 já certo. Evidência: Ch12:24; Ref §2 XIe/XIIe. |
| `pugnos` (júri dev) | Cobertura conferida **sem copiar exemplo do gabarito**: yod de transition (`yod_transition`+`palat_ngn`), réduction de géminée (`gemin`), [t] épenthétique (`epenth_t`, regime VIIe pós-apócope `ns > nts`), coalescência (`coalesc_y`, ramo VIIe), nasalização (`nasal_diph_2` Xe → `nasal_diph_1` XIe: `áị̯ > á̃ị̯̃`) — todas presentes; lacuna de DAG registrada (nenhum `after` liga essa cadeia às `nasal_*`). |

## Tabela por regra

Legenda: **OK** = mantida · **CORRIGIR** = aplicada na v3 (campo entre parênteses; antes/depois em `diff_summary.md`) · **DÚVIDA/SEM-FONTE** = mantida, decisão humana. Evidência abreviada: Ref = `reference-guide.md`.

| id | veredito | evidência / campo corrigido |
|---|---|---|
| amuis_m_final | OK | Ref §2 Ier av.; Ch1 pp.14–16 |
| amuis_n_s | CORRIGIR (change, conditions) | `nf > f` removido (sem fonte Léonard); Ref §2 Ier av.; Ch1. Data `-300` segue em `to_check` |
| amuis_h | OK | Ref §2 Ier ap.; Ch1 pp.14–16 |
| hiatus_y_w | OK | Ref §2 Ier av. (`ĭ,ĕ > y; ŭ > w` átono em hiato); Ch1 pp.14–15 |
| hiatus_accent | CORRIGIR (change, conditions, after) | `change` sentença → `íV > yV́ ; éV > yV́` (testado em `check_step`); `after` vazio (desfechos tônica/átono disjuntos). Ch1 pp.14–15 (`MULĬ́ĔRE > mulyére`) |
| b_w_spirant | CORRIGIR (change, conditions) | Ver caso-semente. Ch8:18; Ref §2 |
| w_init_beta | CORRIGIR (conditions, example) | `w initial uniquement` + exemplo `videre [wídere] > [βídere]` (Ch12:16). Fusão com `b_w_spirant` **não** feita (113 IDs fixos) — ver Dúvidas |
| prothese | OK | Ref §2 IIe; Ch1 p.15. Nota: `Ø > ĭ` é inserção — filtro a mantém sempre (desenho) |
| dy_gy | CORRIGIR (conditions) | Intervoc. `> yy` Ier; forte `> d̦ž` IIIe; `gy` fort non documenté. Ch11:14–15; Ref §2 |
| lw_rw | SEM-FONTE | Nenhuma ocorrência de `lw/rw` em ch08–13/Ref/cheatsheet (busca integral); fonte só `S` |
| kt_ps | CORRIGIR (conditions) | Restringido `kt`: só `kty > tty` (IIe, Ch10:45); `ps > ss` sem fonte Léonard (sinalizado). Ramo `kt` implosivo geral é `> yț` (`kg_preconson`), não `tt` |
| boulev_quant | CORRIGIR (change) | Removido fragmento "autres voyelles brèves". Ref §2 IIIe; Ch1 pp.10–11 |
| boulev_voc_e_o | CORRIGIR (date_end, date_label) | `ā,ă > a` IIe–Ve s. ⇒ fim 499. Ch1 p.10 Tabela 1 |
| boulev_voc_i | OK | `ĭ > ẹ` IIIe. Ch1 p.10; Ref §2 |
| boulev_voc_u | DÚVIDA | Ref §2 diz IVe¹ (300–349); Ch1 só "IVe s." Não arbitrado sem decisão humana |
| boulev_voc_u_final | OK | `ŭ` final > ọ, Ve s. Ch1 p.10; Ref §2 |
| ae_oe | DÚVIDA | Dois casos lexicais (Ier `PRAEDA` / IIe `CAELU`) sem preditor nas condições; split em 2 regras exige V4 |
| au_monoph | CORRIGIR (change, conditions, date_label) | Cadeia `au̯ > aǫ > âǫ > ǫ́`; exclusão `a+ł` (XVIe). Ref §2 Ve; Ch3 pp.43–44 |
| u_long_palat | OK | `ū > ü` VIIIe (Léonard). Conflito Straka IVe segue em `to_check` |
| syncope_pen | OK | Ch2 pp.19–20 Tabela 2; Ref §2 |
| syncope_pret | CORRIGIR (change, conditions, date_label) | `V > Ø ; V > ẹ`; loi completa (livre/entravée, 2 prétoniques). Ch2:24 (pp.20–22) |
| epenthese | CORRIGIR (conditions) | Gatilho alargado: pénultième **ou** prétonique. Datas mantidas (borne Léonard só `< IVe²`) — DÚVIDA residual, ver lista |
| init_fermeture | CORRIGIR (date_start) | `300→350` ("fin IVe" = IVe², convenção já usada em `sonorisation`). Ref §2 IVe; Ch2 pp.17–19 |
| velar_l | CORRIGIR (date_end, date_label, conditions, example) | Arco primário IIIe + secundário pós-síncope ≤IXe ⇒ fim 899; exemplo `alba`. Ch7 pp.89–90; Ref §2/§3-Ch7 |
| diph_romane_e | OK | `ę́ > íę` IIIe livre. Ch3 pp.32–34 |
| diph_romane_o | OK | `ǫ́ > úǫ` IVe livre. Ch3 pp.34–36 |
| diph_cond_e | CORRIGIR (change, conditions, to_check) | Cadeia com `i̯`; divergência `+y` (tritongo) vs `+l̦/n̦` (sem yod). Ch4 §2 pp.46–51. Lacuna `diph_cond_o` registrada em `to_check` |
| palat_ky | OK | `k+y` IIe todas posições, gemina intervoc. Ch10:18; Ref §2 |
| palat_ty | CORRIGIR (conditions) | Acrescentado `kty > tty` (voie forte). Ch10:45 |
| palat_ly | CORRIGIR (conditions) | "Sans yod de transition; pas de dépalatalisation VIIe". Ch10:39 |
| palat_ny | OK | `n+y > n̮` IIe sem yod. Ch10:29 |
| palat_sy | CORRIGIR (conditions) | `s` simples vs `ss+y` (pas de sonorisation). Ch10:47–48 |
| palat_ry | DÚVIDA | Regra diz IVe¹ (p.153), ficha CORIUM diz IIe (p.154) — errata Ref §5 #20. Datas mantidas 250–349 |
| palat_ngn | CORRIGIR (change, conditions) | Removido "(+ yod de transition)" do `change`; interv. `[ɲ]`, implosivo `i̯n̮` VIIe. Ch10:34 |
| yod_transition | CORRIGIR (conditions) | Removido `n̮n̮` intervoc.; incluídos `ss̮, r̮`; `n̮` implosivo só VIIe. Ch10:118; Ref §4 |
| palat_ke | OK | Forte `k+e,i` IIIe. Ch10:19 |
| dental_ke | CORRIGIR (conditions) | Ramo `+y` remetido a `palat_ky` (IIe ≠ IIIe). Ch10:18–19 |
| assib_ke | CORRIGIR (date_label) | `IIe s. (y) ; IIIe s. (e,i)`. Ch10:18,45 vs 19 |
| palat_ke_interv | CORRIGIR (after) | `after = yod_transition` (única direção; sentido inverso criaria ciclo). Ch10:20 |
| spir_g_ei | OK | `V+g+e,i > γ > y > yy` IIIe. Ch11:26 |
| y_init | CORRIGIR (conditions) | Acrescentado `yy` issu de `dy` fort. Ch11:14,63–64 |
| beta_v | CORRIGIR (conditions) | Preferência à vogal seguinte (sauf tonique); exc. `-ávi/-ívi`; ramo `Φ` Ve sinalizado. Ch8:15–17,33 |
| beta_amuis | CORRIGIR (date, conditions) | `250–349 → 200–299` IIIe (espelha `beta_v`). Ref §2 IIIe; Ch8 §1 |
| g_velaire_amuis | SEM-FONTE | Fonte só `S`; queda velar de `g` em Léonard é Ve (`g_a_y`/`g_ou_amuis` pós-IVe²), não IIIe–IVe¹ |
| kg_preconson | CORRIGIR (change, conditions, date) | `ks > ys ; kt > yt` devant `s/t` seulement, IIIe. Ch11:32; Ref §3-Ch11. `to_check` limpo |
| gm | SEM-FONTE | Nenhuma ocorrência de `gm` nas fontes (busca integral); fonte só `S` |
| finale_proparox | SEM-FONTE | Fonte só `S` (admitido no próprio CSV); mecanismo Léonard está em `amuis_fin`/`affaib_fin` (VIIe) |
| sonorisation | CORRIGIR (change, conditions) | Ver caso-semente. Ch8:22,28,65–67; Ref §2 IVe² |
| g_ou_amuis | CORRIGIR (change, conditions) | Condições passam a cobrir o próprio exemplo (`o/u` antes de `a`); `g > γ > Ø`. Ch8:32; Ch11:29 |
| b_v | OK | `b (<p) > β > v` Ve, toujours `v`. Ch8:30,65 |
| g_a_y | CORRIGIR (change, conditions) | Ver caso-semente. Ch11:28–29,71 |
| palat_ka | CORRIGIR (conditions) | Ver caso-semente (relógio da síncope). Ch10:13,23,83 |
| dental_ka | OK | `k̮ > t̮` de `k+a`, Ve. Ch10:83 |
| assib_ka | OK | `t̮ > t͜š` (chuintante ≠ sifflante). Ch10:22 |
| palat_ga | CORRIGIR (conditions, after) | Ramo `<k` sonorisé IVe² + syncope tardive; `after=sonorisation`. Ch10:22–23,84 |
| spir_d | DÚVIDA | `d>δ` VIe (p.108, adotado) vs `δr` Ve (p.111) — divergência interna da fonte (errata Ref §7). Mantida VIe |
| diph_fr_a | CORRIGIR (change, date_label) | `á > áę` (removido estágio `áa`); rótulo "(supposée)" — ditongação de `á` marcada como suposta no Ref §2/§3-Ch3 |
| diph_fr_e | OK | `ẹ́ > ẹ́i̯` VIe. Ch3 pp.36–39 |
| diph_fr_o | CORRIGIR (change) | `ọ́ > ọ́u̯` (removido estágio `ọ́ọ`). Ch3 pp.39–41 |
| bartsch_1 | CORRIGIR (date, after, change, conditions) | `450–599 → 450–499` Ve²; `after=palat_ka` removido (só vale p/ `k+a`; geral = qualquer palatal anterior); removida "autre explication" sem fonte. Ch4 §3.1 pp.51–53; Ref §5 #06 |
| a_init_palat | CORRIGIR (date, after, example) | Arco `VIe (> e̥ XIe)` ⇒ fim 1099; `after` removido (idem Bartsch); exemplo fixado `[tšavállos] > [tšẹvállos]` (β anacrônico), `to_check` limpo. Ch4 pp.53–54; Ref §5 #10 |
| e_ferme_palat | OK | Núcleo VIe confere (Ch4:33 `CÉRA > cire`); exemplo vazio mantido (forma de passo único exigiria notação não atestada) |
| nasal_prefermeture | CORRIGIR (conditions, after) | Restrito a `ę/ǫ` (+2º elem. de `áę`) devant `m/n/n̦`; `after=boulev_voc_e_o`. Ch6 §1.2 p.69 |
| monoph_ae | OK | VIIe confere; exemplo LAUDARE comprime apócope (já anotado no CSV) |
| diph_ie_rappr | CORRIGIR (example) | Adicionado `caelum [kíęlŭ] > [kíẹlŭ]` VIIe. Ch3 p.32 |
| diph_uo_rappr | CORRIGIR (example) | Adicionado `opera [úǫpera] > [úọpera]` VIIe. Ch3 pp.34–35 |
| amuis_fin | CORRIGIR (conditions) | Acrescentadas exceções (5) `-nt` 3ª pl., (6) hiato précoce em ditongo, (7) germ./cultismes. Ch2:28 (7 exceções) |
| affaib_fin | CORRIGIR (change) | `(voyelle de soutien) > e̥` (parêntese descartado pelo filtro) → `a > e̥ ; V > e̥` (testado em `check_step`). Ch2 pp.23–24 |
| depal | CORRIGIR (change, conditions) | Adicionados `d͜z > dz ; z̮ > z` (antes só via remendo `ALSO` no filtro); `n̮` implosivo VIIe/XIIe explicitado. Ch10:29,81 |
| gemin | CORRIGIR (date_label) | Exceções (`ll/V̄` fin IVe²; `rr` XVIIe) movidas também para o rótulo (busca por período). Ch12:23,60 |
| assourd | OK | VIIe, `after=amuis_fin`. Ch9:13–15 |
| epenth_t | CORRIGIR (change, conditions) | Alargado: `ns > nts ; n̮s > n̮ts` (regime VIIe pós-apócope). Ch12:34; Ref §2 VIIe |
| groupe_3c | CORRIGIR (change, conditions) | `C1 C2 C3 > C1 C3` ilegível (dígito) → `CCC > CC ; ttš > tš`; exceção grupos com `s`. Ch12:27. Data VIIe sem fonte no capítulo — ver Dúvidas |
| coalesc_y | CORRIGIR (date, conditions) | Guarda-chuva scindido no rótulo: `600–899`, VIIe *yod voyelle* / IXe *yod consonne*. Ch5 §1; Ch13:15,62; Cheatsheet §3 |
| labiales_impl | DÚVIDA | Capítulo restringe a `+ s/t` (Ch12:26); tabela mestra diz `+C` genérico (Ref §2 IXe). Mantido `+C` com "(surtout s ou t)" |
| t_final_apres_V | OK | IXe–XIe pós-vocálico. Ch9:21,36 |
| nasal_diph_2 | CORRIGIR (change, conditions, after) | `V i̯ + n > V ĩ` → `V i̯ > V ĩ` devant nasale; `after=nasal_prefermeture`. Ch6 §1.2 (Xe, 2º elem.) |
| nasal_a | OK | XIe, entrave début-XIe/livre XIe. Ch6 §1.2; Ref §5 #04 |
| nasal_e | CORRIGIR (change, conditions, after) | Entrada só `ẹ` (pós pré-fechamento); imunidade de `ə`; `after=nasal_prefermeture`. Ch6 p.73 |
| nasal_e_ouv | CORRIGIR (conditions, source) | Eixo corrigido: entravée/initiale `> ã` (XIe²); aberta `> ẹ̃` (*seigneur*). Ch6 pp.71–73 |
| nasal_diph_1 | CORRIGIR (change, conditions) | Restrito a `áị̯/ẹ́i̯` (exclui `íę̯/úǫ̯`); `change` legível testado em `check_step`. Ch6 quadro `aị/ẹị+N` |
| vocal_l | CORRIGIR (conditions, example) | Inclui `l` secundário pós-síncope/apócope; exemplo `alba [áłba] > [áu̯ba]`. Ch7 §1–2; Ref §3-Ch7 |
| ferm_e_long | OK | `ę̄́ > ẹ̄́` XIe `< áę`. Ch3 pp.41–42 |
| init_centr | OK | `ẹ > e̥` inicial livre XIe. Ch2 pp.17–19 |
| ou_eu | OK | `ọ́u̯ > ẹ́u̯` XIe². Ch3 pp.39–41 |
| uo_ue | OK | `úọ > úę` XIe²–XIIe¹. Ch3 pp.34–35 |
| ei_oi | DÚVIDA | CSV `ẹ́i̯ > ǫ́i̯` (aberto) vs série tônica do Ref/Ch3 `ọ́į` (fechado); cláusula "pas dans l'Ouest" sem fonte nos sumários. Não fixado |
| oi_ue | CORRIGIR (date, date_label) | `1100–1199 → 1150–1199`, XIIe². Ch3 pp.36–38 |
| bascule | CORRIGIR (change, conditions) | Removidos exemplos entre parênteses do `change` (o `;` interno gerava padrões-fantasma no filtro); condições excluem tritongos `íę̯+i̯`/`úǫ̯+i̯`. Ch5 Anti-patterns |
| consonif | CORRIGIR (change) | Glide explícito: `u̯ > w ; i̯ > y ; ü̯ > ẅ`. Ch4/Ch5 (séries pós-bascule) |
| eu_oeu | OK | `ẹ́u̯ > œ̣́u̯` XIIe¹. Ch3 pp.39–41 |
| oeu_oe | CORRIGIR (date_start) | `1175→1200` XIIIe¹ (monotongação `œ̣́u̯ > œ̣́`). Ref §2 XIIIe; §3-Ch3. Cluster A propunha faixa XIIe¹–XIIIe¹ — registrado como divergência menor |
| init_ouverture | OK | `ẹ > ę` inicial travado XIIe. Ch2 pp.17–19 |
| ai_e | CORRIGIR (conditions, after) | `ai̯` de coalescência (formação VIIe/IXe, monotongação XIIe); `after=coalesc_y`. Ch5 §1.1 |
| o_nasal | CORRIGIR (date, conditions, after) | `1100–1199 → 1150–1199` XIIe²; `ọ` fermé élargi; `after=nasal_prefermeture`. Ch6 §1.2 passo 4 |
| o_nasal_ouv | OK | `ọ̃ > ǫ̃` XIIIe. Ch6 §1.2 |
| we_ouv | CORRIGIR (change, conditions, after, example) | `after: bascule → consonif` (o `w` nasce na consonificação XIIIe¹); removido `(> wá pop.)` do `change` (é `we_wa`); exemplo `loi`. Ch3 pp.36–38 |
| reduc_affr | OK | XIIIe `tš>š, ts>s, dž>ž, dz>z`. Ref §2 XIIIe |
| s_final | OK | XIIIe, `[z]` em ligação. Ch9:23 |
| t_final_apres_C | OK | XIIIe pós-C/`yt,wt,θt`. Ch9:22,36 |
| s_preconson | CORRIGIR (date_label) | Ver caso-semente |
| y_amuis | OK | XIIIe pós-palat. Ch8:79; Ch4:41 |
| l_mouille_y | OK | XIIIe pop. → XVIIIe² culto. Ch10:39,65 |
| hiatus_e | CORRIGIR (change, conditions) | `e̥ > Ø ; ọ > w`; restrito a `e̥` secundário/`ọ`, hors `a+i`. Ch2 pp.24–26 |
| r_final | OK | XIVe. Ch9:24 |
| e_central_oe | CORRIGIR (conditions) | `(final ou initial) → final, initial ou interne`. Ch2 p.21–22 (`SACRAMENTUM` XVe interno) |
| erasme | CORRIGIR (change, conditions) | Removida alternativa `ǫ` sem fonte; querelle até meados XVIIe. Ch2:44–46; Ref §2 XVIe |
| loi_position | CORRIGIR (date_end, date_label, conditions) | Fim `1649→1799`; rótulo bipartite `œ̣` XVIe²–XVIIe¹ / `ẹ<á` XVIIIe (split em 2 regras = V4). Ref §2 XVIIe/XVIIIe; Cheatsheet §3 |
| denasal | CORRIGIR (conditions) | Bifurcação explosiva (oraliza) vs implosiva (nasal cai + alongamento); cultas `in/ün`. Ch6 §1.3 p.70 |
| retab_fin | CORRIGIR (conditions) | Lógica invertida ("sauf -er") → lista positiva `-ir/-oir/-eur`, monossílabos; jamais `-er`. Ch9:24–25 |
| oe_final_amuis | CORRIGIR (change) | `œ > e̥ > Ø` (`ə` é rejeitado pelo `check`: IPA_ONLY). Ch2 Tabela 2 pp.23–24 |
| r_uvulaire | OK | XVIIe `r > R`. Ref §2 XVIIe |
| we_wa | CORRIGIR (date, date_label) | `1750–1799 → 1200–1799`: emergência popular XIIIe, generalização XVIIIe². Ch3 pp.36–38; Ref §2 |

## Dúvidas pendentes (decisão humana)

1. **Regras ausentes (lacunas V3, não criadas — teto de 113 IDs):** `diph_cond_o` (ǫ́ condicionado, IVe²); `nasal_i`/`nasal_ü` (XIIIe² entr./pop. → XVe sav.; abertura XIVe); sub-regras de coalescência por núcleo (`u+i̯`, `íę̯+i̯`, `úǫ̯+i̯`, `ọ+i̯` tardio); desfechos de `vocal_l` por ditongo (Ch7 §3.1–3.9); `kr/gr` intervoc.; labiais `+y`; `ṅ+k/g+e,i`, `ṅ+k+s/t`; `Φ > β` Ve; `ss+y`; `bry/pry/try`; `kw/gw` forte×interv. (Ch10–12).
2. **`boulev_voc_u`** — IVe¹ (Ref §2) × IVe genérico (Ch1). Arbitrar antes de fixar 300–349.
3. **`ae_oe`** — split lexical Ier×IIe sem preditor; manter regra única ou scinder na V4?
4. **`ei_oi`** — `ǫ́i̯` (aberto, CSV/Ch5 átona) × `ọ́į` (fechado, Ref/Ch3 tônica); cláusula "Ouest" sem fonte. Harmonizar com Ch3 antes de fixar notação.
5. **`palat_ry`** — IIe (ficha CORIUM p.154) × IVe¹ (regra p.153). Errata interna da obra.
6. **`spir_d`** — VIe (p.108) × Ve para `δr` (p.111). Mantida VIe; confirmar se o ramo `dr` deve ser regra separada Ve.
7. **`labiales_impl`** — `+s/t` (Ch12) × `+C` (tabela mestra). Qual âmbito entra no `change`?
8. **`epenthese` (datas)** — Léonard só dá borne superior `< IVe²`; `date_start=200` mantido é convenção do CSV, não fonte. Limpar para vazio (regra não-datada) na promoção?
9. **`groupe_3c` (data VIIe)** — Ch12 descreve o mecanismo sem século; data atual sem fonte local.
10. **`amuis_n_s` (date_start −300)** — "époque archaïque" sem início datável; manter −300, −100 (Ier av.) ou vazio?
11. **`amuis_fin` (contagem de exceções)** — texto ora diz 6, ora 7 exceções (Ch2:28 lista 7); condições da v3 listam as 7 nomeadas.
12. **`w_init_beta × b_w_spirant`** — fusão proposta pelo Cluster C não executada (113 IDs). Na promoção, fundir e aposentar um ID, ou manter separação posicional explícita?
13. **SEM-FONTE (4):** `lw_rw`, `gm`, `g_velaire_amuis`, `finale_proparox` — remover da V4 ou sourcer em Straka com página?
14. **`kt_ps` (ramo `ps > ss`)** e **`g_a_y` (ramo "devant u final")** — só Straka; confirmar página ou remover ramos na V4.
15. **`prothese`/`retab_fin`** — inserções `Ø > X`: filtro sempre mantém (desenho). Decidir se V4 codifica contexto no `change` (ex.: `s + C` à direita não é legível como LHS) ou aceita o sempre-manter.

---

### Correções aplicadas pós-verificação independente

- `sonorisation.change`/`conditions`: removidos subcasos `pr/tr/kr` sem evidência IVe² (ver FAIL parcial do verificador).
- `beta_v.conditions` / `beta_amuis.conditions`: corrigido "Φ > β: IVe²" (era Ve s.), removidos "préférence à la suivante" e "-ívi" (sem evidência na skill).

## Validações executadas

- `rules_v3.csv`: lê com `encoding="utf-8-sig"`, gravado **sem BOM** (verificado por bytes); 113 linhas; cabeçalhos idênticos ao original; IDs únicos (0 duplicados).
- `date_start <= date_end` nas 113; todos os `after` existem; **DAG acíclico** (DFS, 0 ciclos — inclusive após `palat_ga.after=sonorisation` e `palat_ke_interv.after=yod_transition`).
- `conditions`/`change` não-vazios em todas as 66 regras corrigidas.
- `example_source`: nenhum `jury_dev`/`jury_test` na v1 nem na v3 (só `leonard`/`none`); exemplos novos vêm de fichas/tabelas da skill, nunca do júri de dev/test.
- Simulação de pool (`auditoria_rules_v3/pool_simulation.txt`, via `rule_filter.can_apply` com `BY_ID` trocado — sem alterar o módulo):
  - `[kantā́rē]`: 29 → 24 regras; perde `sonorisation` (k inicial/appuyée), `kg_preconson`, `groupe_3c`, `hiatus_accent`, `nasal_diph_1`.
  - `[bŏnĭtā́tĕ]`: 31 → 27; perde `b_w_spirant` (b inicial), `groupe_3c`, `hiatus_accent`, `nasal_diph_1`. (`sonorisation` permanece: o `t` é intervocálico na forma latina; o timing da síncope é trabalho das `conditions`/agente.)
  - `[pŭ́ṅnōs]`: 26 → 23; perde `groupe_3c`, `hiatus_accent`, `nasal_diph_1`.
  - `_patterns is None`: 7 → 2 (`prothese`, `retab_fin` — inserções, por desenho).
- `check_step` (com `BY_ID` da v3) nos passos-exemplo: `sonorisation`, `b_w_spirant` (clavum/labra), `hiatus_accent`, `boulev_quant`, `affaib_fin`, `au_monoph`, `nasal_diph_1`, `oe_final_amuis`, `syncope_pret`, `groupe_3c` — todos OK.
- `python -m py_compile auditoria_rules_v3/audit_rules.py` OK. Ruff check OK. Mypy não executado: nenhum arquivo Python de produção foi tocado (só o script de auditoria, compilado e executado com sucesso).
- Verificador independente reexecutou simulação e comparação de CSVs — **PASS exato** em estrutura, datas, DAG, pools, diff.
- Correções pós-verificação aplicadas: `sonorisation` (removidos `pr/tr/kr` sem evidência IVe²), `beta_v`/`beta_amuis` (corrigido "Φ > β: IVe²", removidos itens sem evidência).

## Decisões posteriores (consolidação da V3)

Registadas depois da Fase F; o CSV é gerado por `CORRECTIONS`/`NEW_RULES` em `audit_rules.py`.

- **`ei_oi`**: notação `ẹ́i̯ > ǫ́i̯` confirmada pelo Cap. 3 (XIIe¹). Sem pendência.
- **`spir_d`**: adotada a síntese da p.108 (VIe s.), conforme a errata §7. A variante `δr` do Ve s. (p.111) fica registrada em `to_check`.
- **`palat_ry`**: datas alargadas para 100–349, cobrindo a ficha *CORIUM* (IIe) e o "Rappel" (IVe¹).
- **`boulev_voc_u`**: mantidas 300–399, que já cobrem IVe¹ e o IVe genérico.
- **Etapas separadas por data**: `gemin_ll_long` (IVe²), `gemin_rr` (XVIIe) e `depal_n_impl` (XIIe) foram criadas; o catálogo passa de 113 para 116 regras.
- **Lacunas prioritárias preenchidas**: `diph_cond_o`, `delta_amuis`, `init_o_u`, `ue_oe`, `e_ton_entr_ouv`, `o_ton_entr_u` e `kr_gr_yr`; o ramo `r̮ > r` entrou em `depal`. O catálogo tem agora 123 regras.
- **Regras sem fonte**: `lw_rw`, `gm`, `g_velaire_amuis` e `finale_proparox` permanecem no CSV, mas são retiradas dos pools (`rules_v3.RETIRED`).
