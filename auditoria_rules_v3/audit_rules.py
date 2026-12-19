"""Auditoria offline Fase F: gera rules_v3.csv a partir de rules.csv.

Uso:
    python auditoria_rules_v3/audit_rules.py

Nao altera src/tools/rules.csv nem o pipeline. Escreve:
    src/tools/rules_v3.csv          (UTF-8 sem BOM, mesmos cabecalhos; 113 regras originais + NEW_RULES)
    auditoria_rules_v3/diff_summary.md
    auditoria_rules_v3/pool_simulation.txt  (simulacao rule_filter antes/depois)
"""

from __future__ import annotations

import csv
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src" / "tools" / "rules.csv"
DST = ROOT / "src" / "tools" / "rules_v3.csv"
OUTDIR = ROOT / "auditoria_rules_v3"


def load(path: Path) -> tuple[list[str], list[dict[str, str]]]:
    """Le CSV com utf-8-sig (compat) e devolve (cabecalhos, linhas)."""
    with path.open(encoding="utf-8-sig", newline="") as fh:
        reader = csv.DictReader(fh)
        return list(reader.fieldnames or []), list(reader)


# campo -> novo valor, apenas correcoes com evidencia em reference-guide/capitulo/ficha
CORRECTIONS: dict[str, dict[str, str]] = {
    "amuis_n_s": {
        "change": "ns > s",
        "conditions": "n devant s; maintenu par analogie dans les préfixes in-, con-, com-",
        "to_check": "nf > f supprime (sans source Léonard); date_start approximative ('époque archaïque')",
    },
    "hiatus_accent": {
        "change": "íV > yV́ ; éV > yV́",
        "conditions": "proparoxyton dont la voyelle tonique est ĭ/ĕ en hiatus (muliere > mulyére); paroxyton: pas de déplacement (VÍA > voie)",
        "after": "",
    },
    "boulev_quant": {
        "change": "V́ libre > V̄́",
        "to_check": "",
    },
    "boulev_voc_e_o": {
        "date_end": "499",
        "date_label": "IIe s. ; ā, ă > a IIe–Ve s.",
    },
    "au_monoph": {
        "change": "au̯ > aǫ > âǫ > ǫ́",
        "conditions": "diphtongue au̯ latine ou romane, toutes positions; non issue de ł (XVIe s.)",
        "date_label": "fin Ve s.",
        "to_check": "",
    },
    "syncope_pret": {
        "change": "V > Ø ; V > ẹ",
        "conditions": "voyelle prétonique interne (contrefinale): syllabe libre Ø (a > ẹ > ə VIIe s.); syllabe entravée > ẹ (a maintenu); deux prétoniques: la 1ère Ø, la 2nde maintenue (sauf 1ère = a)",
        "date_label": "IIIe–Ve s. (a libre > ẹ > ə VIIe s.)",
        "to_check": "",
    },
    "epenthese": {
        "conditions": "contact de deux consonnes après amuïssement d'une voyelle pénultième ou prétonique interne",
    },
    "init_fermeture": {"date_start": "350"},
    "velar_l": {
        "date_end": "899",
        "date_label": "IIIe s. (primaire) ; secondaire dès le contact jusqu'au IXe s.",
        "conditions": "l devant consonne (antéconsonantique), primaire ou secondaire après syncope/apocope",
        "example": "alba: [álba] > [áłba] (IIIe s.)",
        "example_source": "leonard",
    },
    "amuisfin_placeholder": {},
    "amuisfin": {},
    "amuisfin2": {},
    "affaib_fin": {"change": "a > e̥ ; V > e̥"},
    "hiatus_e": {
        "change": "e̥ > Ø ; ọ > w",
        "conditions": "e̥ secondaire ou ọ en hiatus après effacement d'une consonne intervocalique; hors a + i (traïtre)",
    },
    "e_central_oe": {
        "conditions": "e̥ central (final, initial ou interne)",
    },
    "oe_final_amuis": {"change": "œ > e̥ > Ø"},
    "erasme": {
        "change": "œ > ẹ ; u initial > ọ",
        "conditions": "voyelles initiales, 2e moitié du XVIe s., selon les mots; querelle des ouïstes jusqu'au milieu du XVIIe s.",
    },
    "diph_fr_a": {
        "change": "á > áę",
        "date_label": "VIe s. (diphtongaison supposée)",
    },
    "diph_fr_o": {"change": "ọ́ > ọ́u"},  # notacao do juri (D-5): ọ́u, sem ̯
    "loi_position": {
        "date_end": "1799",
        "date_label": "XVIe²–XVIIe¹ (œ̣) ; XVIIIe s. (ẹ < á)",
        "conditions": "voyelle tonique moyenne (ẹ, œ̣): fermée en syllabe ouverte/finale, ouverte devant consonne articulée",
    },
    "oi_ue": {"date_start": "1150", "date_end": "1199", "date_label": "XIIe²"},
    "oeu_oe": {"date_start": "1200", "date_end": "1249", "date_label": "XIIIe¹"},
    "we_ouv": {
        "change": "wẹ́ > wę́",
        "conditions": "wẹ́ issu de ẹ́i̯/ọ́i̯ via úẹ (loi, foi)",
        "after": "consonif",
        "example": "loi: [lwẹ́] > [lwę́] (XIIIe s.)",
        "example_source": "leonard",
    },
    "we_wa": {
        "date_start": "1200",
        "date_end": "1799",
        "date_label": "XIIIe s. (populaire) – XVIIIe² (généralisé)",
    },
    "diph_cond_e": {
        "change": "ę́ > ę́ę > íę",  # notacao do juri (D-5): íę, sem ̯
        "conditions": "ę ouvert tonique entravé par yod, l̮ ou n̮: + y tritongue íę + i̯ > í (VIIe/IXe); + l̮/n̮ sans yod de transition, évolution romane régulière",
        "to_check": "",
    },
    "bartsch_1": {
        "change": "á > ẹ́ > íę",  # notacao do juri (D-5): íę, sem ̯
        "conditions": "a tonique libre précédé d'une consonne palatale (entravé: maintenu); réduction yẹ́ > ẹ́ XIIIe s. après l̦, n̦, š, ž ou par analogie",
        "date_start": "450",
        "date_end": "499",
        "date_label": "Ve s.²",
        "after": "",
    },
    "a_init_palat": {
        "change": "a > ẹ",
        "conditions": "a initial libre précédé d'une consonne palatale (entravé: maintenu)",
        "date_end": "599",
        "date_label": "VIe s.",
        "after": "",
        "example": "caballos: [tšavállos] > [tšẹvállos] (VIe s.)",
        "to_check": "XIe s. (ẹ > e̥) traité par init_centr",
    },
    "nasal_prefermeture": {
        "conditions": "ę, ǫ ouvertes, et 2e élément de áę, devant m, n ou n̮",
        "after": "boulev_voc_e_o",
    },
    "coalesc_y": {
        "date_start": "600",
        "date_end": "899",
        "date_label": "VIIe s. (yod voyelle) ; IXe s. (yod consonne)",
        "conditions": "yod vocalisé en i̯ devant consonne, en finale ou devant voyelle (tritongues íę̯ + i̯, úǫ̯ + i̯ inclus); date selon l'origine du yod",
    },
    "vocal_l": {
        "conditions": "l vélaire devant consonne, y compris secondaire après syncope/apocope (VIIe s.)",
        "example": "alba: [áłba] > [áu̯ba] (XIe s.)",
        "example_source": "leonard",
        "to_check": "",
    },
    "nasal_diph_2": {
        "change": "V i̯ > V ĩ",
        "conditions": "second élément d'une diphtongue devant m, n ou n̦ (Xe s.)",
        "after": "nasal_prefermeture",
    },
    "nasal_e": {
        "change": "ẹ + n/m > ẹ̃",
        "conditions": "ẹ (< ę, VIIe s.) devant m, n ou n̮, toutes positions; ə central: jamais nasalisé",
        "after": "nasal_prefermeture",
    },
    "nasal_e_ouv": {
        "conditions": "e nasalisé: syllabe entravée ou initiale > ã (XIe²); syllabe ouverte > ę̃ (seigneur)",
        "source": "L ch.6 pp.71-73",
    },
    "nasal_diph_1": {
        "change": "áị̯ > á̃ị̯̃ ; ẹ́i̯ > ẹ̃́ĩ̯",
        "conditions": "premier élément de aị̯ / ẹ́i̯ déjà nasalisé (XIe s.); íę̯ / úǫ̯ exclus (í, ú jamais nasalisés)",
    },
    "o_nasal": {
        "date_start": "1150",
        "date_end": "1199",
        "date_label": "XIIe²",
        "conditions": "ọ fermé devant m, n ou n̮ (libre et entravé)",
        "after": "nasal_prefermeture",
    },
    "denasal": {
        "conditions": "voyelle nasale + consonne nasale: explosive/intervocalique = voyelle oralisée, nasale maintenue (cultes in/ün); implosive/finale = nasale amuïe, voyelle nasale maintenue avec allongement",
    },
    "ai_e": {
        "conditions": "ai̯ issu de a + y > i̯ (coalescence VIIe/IXe s.), toutes positions; monophtongaison XIIe s.",
        "after": "coalesc_y",
    },
    "bascule": {
        "change": "V́V > VV́",
        "conditions": "diphtongue à deux éléments dont le second est plus ouvert que le premier: l'accent passe sur le second; hors tritongues íę̯ + i̯ et úǫ̯ + i̯",
    },
    "consonif": {"change": "u̯ > w ; i̯ > y ; ü̯ > ẅ"},
    "b_w_spirant": {
        "change": "V + b > V + β ; V + w > V + β ; V + br > V + βr ; V + wr > V + βr",
        "conditions": "b intervocalique (jamais initiale); w intervocalique; aussi dans les groupes br, wr",
    },
    "w_init_beta": {
        "conditions": "w initial uniquement (b/w latin)",
        "example": "videre: [wídere] > [βídere]",
        "example_source": "leonard",
        "to_check": "Straka: 'tend à passer'",
    },
    "dy_gy": {
        "conditions": "dy/gy intervocaliques > yy (Ier s.); dy fort: yy > d̦ž (IIIe s.); gy fort non documenté",
    },
    "kt_ps": {
        "change": "kty > tty ; ps > ss",
        "conditions": "kty > tty (voie forte, IIe s.); ps > ss sans source Léonard (Straka seul)",
    },
    "palat_ty": {
        "conditions": "t devant yod en position forte, y compris kty > tty; intervocalique: + yod de transition et sonorisation",
    },
    "palat_ly": {
        "conditions": "l devant yod; sans yod de transition (Francien); pas de dépalatalisation au VIIe s.",
    },
    "palat_sy": {
        "conditions": "s simple devant yod (ss + y: pas de sonorisation, i̯s au VIIe s.)",
    },
    "palat_ngn": {
        "change": "ṅn > n̮n̮",
        "conditions": "groupe ṅn (graphie gn): intervocalique [ɲ]; implosif i̯n̮ au VIIe s. (voir depal)",
    },
    "yod_transition": {
        "conditions": "consonne palatalisée intervocalique (k̮/t̮ de k + e,i et t + y, s̮, ss̮, r̮); jamais devant l̮, n̮ simples intervocaliques; n̮ implosif seulement au VIIe s.",
    },
    "spir_d": {
        "to_check": "δr Ve (p.111) écarté: suivre la synthèse VIe (p.108, errata Ref §7)",
    },
    "palat_ry": {
        "date_start": "100",
        "date_end": "349",
        "date_label": "IIe–IVe¹ s. (ficha CORIUM: IIe; Rappel: IVe¹)",
    },
    "dental_ke": {
        "conditions": "k̮ issu de k + e, i (branche + y: voir palat_ky, IIe s.)",
    },
    "assib_ke": {
        "date_label": "IIe s. (y) ; IIIe s. (e,i)",
    },
    "palat_ke_interv": {"after": "yod_transition"},
    "y_init": {
        "conditions": "yod initial (graphie i/j); aussi yy issu de dy fort (initial ou post-consonantique)",
    },
    "beta_v": {
        "conditions": "β devant voyelle palatale, en initiale, ou βr; exception -ávi > Ø; branche Φ > β: IVe².",
    },
    "beta_amuis": {
        "date_start": "200",
        "date_end": "299",
        "date_label": "IIIe s.",
        "conditions": "β au contact d'une voyelle vélaire; branche Φ > β: IVe².",
    },
    "kg_preconson": {
        "change": "ks > ys ; kt > yt",
        "conditions": "k implosif devant s ou t seulement (kr/gr: autre phénomène)",
        "date_start": "200",
        "date_end": "299",
        "date_label": "IIIe s.",
        "to_check": "",
    },
    "sonorisation": {
        "change": "V + p > V + b ; V + t > V + d ; V + k > V + g ; V + f > V + β ; V + s > V + z ; V + kw > V + gw ; y + t͜s > y + d͜z ; y + t͜š > y + d͜ž",
        "conditions": "consonne sourde entre voyelles (aussi devant r); aussi les affriquées après yod de transition (yt͜s > yd͜z, yt͜š > ydž)",
    },
    "g_ou_amuis": {
        "change": "g > γ > Ø",
        "conditions": "g (< k) intervocalique devant o, u, ou après o, u devant a",
    },
    "g_a_y": {
        "change": "g > γ > y",
        "conditions": "après a, e, i et devant a (k intervocalique sonorisé); jamais après o, u (blocage vélaire, voir g_ou_amuis)",
    },
    "palat_ka": {
        "conditions": "k devant a, en position forte (initiale ou après consonne); k implosif ne se palatalise pas; issu de syncope < IVe² (k fort); syncope > IVe²: k > g, voir palat_ga",
    },
    "palat_ga": {
        "conditions": "g devant a, en position forte; aussi k sonorisé (IVe²) suivi de syncope tardive (manger)",
        "after": "sonorisation",
    },
    "depal": {
        "change": "t͜š > tš ; t͜s > ts ; d͜ž > dž ; d͜z > dz ; s̮ > s ; z̮ > z ; n̮ implosif > i̯n̮ ; r̮ > r",
        "conditions": "consonnes palatalisées (sauf l̮ et n̮ intervocalique); n̮ implosif: i̯n̮ au VIIe s., puis n̮ > n au XIIe s. (voir depal_n_impl)",
    },
    "gemin": {
        "date_label": "VIIe s.",
        "conditions": "toutes les géminées sauf ll après voyelle longue (voir gemin_ll_long) et rr (voir gemin_rr)",
    },
    "epenth_t": {
        "change": "ns > nts ; n̮s > n̮ts",
        "conditions": "n/m + s final après apocope (m > n d'abord)",
    },
    "groupe_3c": {
        "change": "CCC > CC ; ttš > tš",
        "conditions": "groupe de trois consonnes (la médiane s'efface), sauf groupes avec s; géminée devant affriquée",
    },
    "s_preconson": {"date_label": "XIe¹ (devant sonore) ; XIIe² (devant sourde)"},
    "retab_fin": {
        "conditions": "restitution sélective: R en -ir, -oir, -eur et monosyllabes; autres consonnes finales en monosyllabes; jamais en infinitifs -er",
    },
    "diph_ie_rappr": {
        "example": "caelum: [kíęlŭ] > [kíẹlŭ] (VIIe s.)",
        "example_source": "leonard",
    },
    "diph_uo_rappr": {
        "example": "opera: [úǫpera] > [úọpera] (VIIe s.)",
        "example_source": "leonard",
    },
}

# amuis_fin: adicionado via chave real (placeholder removido apos validacao de cobertura)
CORRECTIONS["amuis_fin"] = {
    "conditions": "voyelle finale atone autre que a. Exceptions (e̥ de soutien): après consonne + l/r; après syncope tardive de la pénultième; après les affriquées dž/tš; après ł + m/n, yy + r, mn; -nt 3e pers. plur.; hiatus précoce incorporé en diphtongue; emprunts germaniques et cultismes",
}
for _k in ("amuisfin_placeholder", "amuisfin", "amuisfin2"):
    CORRECTIONS.pop(_k, None)

# Auditoria 2026-12-18 (auditoria_traces_2026-12-18.md, secao F): erros do proprio catalogo
# e exemplos que o check_step recusava. Fontes conferidas na skill de Leonard.
_AUDIT_2026_12_18: dict[str, dict[str, str]] = {
    "kt_ps": {  # ps > ss so em Straka (politica D5); kty > tty no IIe s. (L p.148)
        "change": "kty > tty",
        "conditions": "kty > tty (voie forte); ps > ss retiré: Straka seul, sans source Léonard",
        "date_start": "100",
        "date_end": "199",
        "date_label": "IIe s.",
        "source": "S; L p.148",
    },
    "prothese": {  # campo ilegivel: oferecida a toda palavra e 2o estagio nunca validado
        "change": "s + C > ĭs + C",
        "conditions": "mot commençant par s + consonne occlusive; ĭ > ẹ ensuite par boulev_voc_i",
        "example": "schola: [skóla] > [ĭskóla]",
    },
    "retab_fin": {"change": "Ø > R ; Ø > C"},  # "autres consonnes" nunca validavam
    "palat_ke_interv": {  # a sonorizacao yt͜s > yd͜z ja e de sonorisation (IVe²)
        "change": "V + k + e, i > V + y + t͜s",
        "conditions": "k intervocalique devant e ou i: k > k̮ > t̮ > yt͜s avec yod de transition; yt͜s > yd͜z au IVe s.² par sonorisation",
        "date_end": "299",
        "date_label": "IIIe s.",
        "after": "",
    },
    "beta_amuis": {  # CLAVUM: absorcao de β e coalescencia á + ŭ > áu̯ no mesmo passo (L p.43)
        "change": "β > Ø ; β + ŭ > u̯",
        "conditions": "β au contact d'une voyelle vélaire; ŭ final: coalescence avec la voyelle précédente (á + ŭ > áu̯); branche Φ > β: IVe².",
        "source": "S; L p.43, p.102",
    },
    "g_a_y": {"change": "g > γ > y > yy"},  # yy trava a tonica e dispara Bartsch (L cap. 11)
    "g_ou_amuis": {"date_start": "400", "date_end": "499", "date_label": "Ve s."},  # k > g IVe², γ > Ø Ve
    "y_init": {"change": "yy > d̮ > d͜ž ; y > d̮ > d͜ž"},  # notacao C̮ do catalogo em vez de ḑ
    # exemplos: um passo por regra, com acento, na notacao das formas
    "ae_oe": {"example": "caelum: [káelŭ] > [kę́lŭ]"},
    "palat_ky": {"example": "dulcia: [dúlkya] > [dúlt͜sa]"},
    "bartsch_1": {"example": "basiare: [bayz̮áre] > [bayz̮íęre] (p.52)"},
    "nasal_prefermeture": {"example": "manum: [máęnu] > [mái̯nu] (p.69)"},
    "monoph_ae": {"example": "laudare: [lǫδáęre] > [lǫδę̄́re] (p.24)"},
    "labiales_impl": {"example": "capus: [t͜šiéfs] > [t͜šiés] (p.179)"},
    "nasal_a": {"example": "animam: [ámme̥] > [ã́mme̥] (p.71)"},
    "s_final": {"example": "insignias: [ãnsę́n̮e̥s] > [ãnsę́n̮e̥] (p.141)"},
}
for _id, _fields in _AUDIT_2026_12_18.items():
    CORRECTIONS.setdefault(_id, {}).update(_fields)

# Regras novas: etapas que uma linha antiga juntava com datas diferentes (Léonard)
NEW_RULES: list[dict[str, str]] = [
    {
        "id": "gemin_ll_long",
        "name": "réduction de la géminée",
        "change": "ll > l",
        "conditions": "ll après voyelle longue",
        "date_start": "350",
        "date_end": "399",
        "date_label": "fin IVe²",
        "after": "",
        "example": "",
        "example_source": "none",
        "source": "L p.177",
        "to_check": "",
    },
    {
        "id": "gemin_rr",
        "name": "réduction de la géminée",
        "change": "rr > r",
        "conditions": "rr (simplification tardive)",
        "date_start": "1600",
        "date_end": "1699",
        "date_label": "XVIIe s.",
        "after": "",
        "example": "",
        "example_source": "none",
        "source": "L p.177",
        "to_check": "",
    },
    {
        "id": "diph_cond_o",
        "name": "diphtongaison conditionnée",
        "change": "ǫ́ > ǫ́ǫ > úǫ",  # notacao do juri (D-5): úǫ, sem ̯
        "conditions": "ǫ ouvert tonique entravé par yod, l̮ ou n̮",
        "date_start": "350",
        "date_end": "399",
        "date_label": "seconde moitié du IVe s.",
        "after": "boulev_voc_e_o",
        "example": "",
        "example_source": "none",
        "source": "L p.47-50",
        "to_check": "",
    },
    {
        "id": "delta_amuis",
        "name": "amuïssement",
        "change": "δ > Ø",
        "conditions": "δ intervocalique (issu de d)",
        "date_start": "1000",
        "date_end": "1099",
        "date_label": "XIe s.",
        "after": "spir_d",
        "example": "",
        "example_source": "none",
        "source": "L ch.8",
        "to_check": "page exacte à préciser",
    },
    {
        "id": "init_o_u",
        "name": "fermeture de la voyelle initiale",
        "change": "ọ > u",
        "conditions": "ọ initial atone",
        "date_start": "1100",
        "date_end": "1199",
        "date_label": "XIIe s.",
        "after": "init_fermeture",
        "example": "",
        "example_source": "none",
        "source": "L p.17",
        "to_check": "",
    },
    {
        "id": "ue_oe",
        "name": "assimilation réciproque",
        "change": "úę > ǘœ̣ > œ̣́",
        "conditions": "diphtongue issue de ǫ ouvert",
        "date_start": "1150",
        "date_end": "1299",
        "date_label": "XIIe–XIIIe s.",
        "after": "uo_ue",
        "example": "",
        "example_source": "none",
        "source": "L p.34-35",
        "to_check": "étapes ü̯œ̣́ / ẅœ̣́ non détaillées",
    },
    {
        "id": "e_ton_entr_ouv",
        "name": "ouverture",
        "change": "ẹ́ > ę́",
        "conditions": "ẹ fermé tonique en syllabe entravée",
        "date_start": "1100",
        "date_end": "1199",
        "date_label": "XIIe s.",
        "after": "diph_fr_e",
        "example": "",
        "example_source": "none",
        "source": "L p.28-32",
        "to_check": "",
    },
    {
        "id": "o_ton_entr_u",
        "name": "fermeture",
        "change": "ọ́ > ú",
        "conditions": "ọ fermé tonique en syllabe entravée",
        "date_start": "1150",
        "date_end": "1199",
        "date_label": "XIIe²",
        "after": "diph_fr_o",
        "example": "",
        "example_source": "none",
        "source": "L p.28-32",
        "to_check": "",
    },
    {
        "id": "kr_gr_yr",
        "name": "fausse palatalisation",
        "change": "kr > γr > yr ; gr > γr > yr",
        "conditions": "kr/gr intervocaliques (gr: IVe s. ; kr: IVe²–Ve s.)",
        "date_start": "300",
        "date_end": "499",
        "date_label": "IVe s. (gr) ; IVe²–Ve s. (kr)",
        "after": "",
        "example": "",
        "example_source": "none",
        "source": "L ch.11",
        "to_check": "page exacte à préciser",
    },
    {
        "id": "depal_n_impl",
        "name": "dépalatalisation",
        "change": "n̮ > n",
        "conditions": "n̮ implosif après émission du yod (voir depal)",
        "date_start": "1100",
        "date_end": "1199",
        "date_label": "XIIe s.",
        "after": "depal",
        "example": "",
        "example_source": "none",
        "source": "L p.132",
        "to_check": "",
    },
]

# Auditoria 2026-12-18, passo 9: lacunas do catalogo. Cada regra tem pagina de Leonard
# conferida na skill e um exemplo do livro (nenhum etimo de dev/test) que passa no check_step.
def _rule(id: str, name: str, change: str, conditions: str, ds: int, de: int, label: str, after: str,
          example: str, source: str, to_check: str = "") -> dict[str, str]:
    return {"id": id, "name": name, "change": change, "conditions": conditions,
            "date_start": str(ds), "date_end": str(de), "date_label": label, "after": after,
            "example": example, "example_source": "leonard", "source": source, "to_check": to_check}

_NEW_RULES_2026_12_18 = [
    _rule("palat_ge_forte", "palatalisation", "g > g̮ > d̮ > d͜ž",
      "g en position forte (initiale ou après consonne) devant e, i; intervocalique: spir_g_ei (fausse palatalisation)",
      200, 299, "IIIe s.", "", "gentem: [gę́nte] > [d͜žę́nte] (p.123)", "L p.123, p.125"),
    _rule("kl_gl_interv", "palatalisation", "kl > χl > yl > l̮ ; gl > γl > yl > l̮",
      "kl, gl intervocaliques (souvent secondaires après syncope); en position forte maintenus (oncle); skl > sl",
      200, 299, "IIIe s.", "syncope_pen", "maculam: [mákla] > [mál̮a] (p.144)", "L p.144-146"),
    _rule("au_l_o", "monophtongaison", "au̯ > ọ",
      "au̯ issu de a + ł vocalisé (XIe s.); le au̯ latin est traité par au_monoph (Ve s.)",
      1500, 1599, "XVIe s.", "vocal_l", "caballos: [še̥váu̯s] > [še̥vọ́s] (p.90-91)", "L p.90-91"),
    _rule("eau_transition", "voyelle de transition", "ę́u̯ > ę́a̯u̯",
      "ę́ suivi de u̯ issu de ł (XIe s.): voyelle de transition a",
      1000, 1099, "XIe s.", "vocal_l", "castellos: [tšastę́u̯s] > [tšastę́a̯u̯s] (p.94)", "L p.94-95"),
    _rule("eau_bascule", "déplacement d'accent", "ę́a̯u̯ > ẹ̯áu̯ > e̥̯áu̯",
      "triphtongue ę́a̯u̯: l'accent passe sur a, ę se ferme; forme savante ẹ̯ > e̥̯ (XIIe s.²); forme populaire yáu̯ > yọ́ (castiaus)",
      1100, 1199, "XIIe s.", "eau_transition", "castellos: [tšatę́a̯u̯s] > [tšatẹ̯áu̯s] (p.94)", "L p.94-95"),
    _rule("eau_monoph", "monophtongaison", "e̥̯áu̯ > œ̯áu̯ > œ̯ọ́ > ọ́",
      "forme savante (-eau): e̥̯ > œ̯ (XVe s.), áu̯ > ọ́ (XVe-XVIe s.), puis œ̯ s'amuït (XVIe-XVIIe s.)",
      1400, 1699, "XVe-XVIIe s.", "eau_bascule", "castellos: [šatœ̯áu̯z] > [šatœ̯ọ́z] (p.95)", "L p.94-95"),
    _rule("o_l_u", "monophtongaison", "ǫ́u̯ > ọ́u̯ > úu̯ > ú ; ọ́u̯ > úu̯ > ú",
      "ǫ́ ou ọ́ suivi de u̯ issu de ł (XIe s.); ǫ́u̯ de au̯ + u̯ (peu): au_u_coalesc",
      1100, 1199, "XIIe s.", "vocal_l", "folles: [fǫ́u̯s] > [fús] (p.96)", "L p.96"),
    _rule("iu_l_i", "assimilation", "iu̯ > i ; üu̯ > ü",
      "i ou ü suivi de u̯ issu de ł (XIe s.); le picard conserve iu̯",
      1000, 1099, "XIe s.", "vocal_l", "gentiles: [džẹntíu̯s] > [džẹntís] (p.97)", "L p.97"),
    _rule("nasal_i_u", "nasalisation", "i + n/m > ĩ ; ü + n/m > ü̃",
      "i, ü devant consonne nasale: XIIIe s.² en syllabe entravée et en syllabe libre populaire; XVe s. en syllabe libre savante",
      1250, 1299, "XIIIe s.²", "", "vinum: [vín] > [vĩ́n] (p.76)", "L p.76-78"),
    _rule("nasal_i_u_ouv", "ouverture des nasales", "ĩ > ẹ̃ > ę̃ ; ü̃ > œ̣̃ > œ̨̃",
      "ouverture de deux degrés des nasales populaires ou entravées; la forme savante (syllabe libre) garde ĩ, ü̃",
      1300, 1399, "XIVe s.", "nasal_i_u", "vinum: [vĩ́n] > [vę̃́n] (p.76)", "L p.76-78"),
    _rule("trit_ie_i", "coalescence", "íę̯i̯ > íi̯i̯ > í ; íẹ̯i̯ > íi̯i̯ > í",
      "triphtongue íę̯ + i̯: assimilation immédiate de l'élément médian (VIIe s. yod voyelle, IXe s. yod consonne)",
      600, 899, "VIIe-IXe s.", "coalesc_y", "medium: [míę̯i̯] > [mí] (p.47-48)", "L p.47-48, p.55-63"),
    _rule("trit_uo_i", "coalescence", "úọ̯i̯ > úę̯i̯ > úi̯ > ǘi̯ ; úǫ̯i̯ > úę̯i̯ > úi̯ > ǘi̯",
      "triphtongue úǫ̯ + i̯ (~Xe s.): i̯ antériorise ǫ > ę, assimile le médian, ú > ǘ; ensuite bascule et consonif (XIIe s.²: ẅí)",
      900, 999, "Xe s.", "coalesc_y", "postius: [púǫ̯i̯s] > [púę̯i̯s] (p.62-63)", "L p.62-63"),
    _rule("au_u_coalesc", "coalescence", "ǫ́u̯ > ọ́u̯ > ẹ́u̯",
      "ǫ (< au̯) + u̯ final en hiatus (dès le Ve s.): francien ǫ́u̯ > ọ́u̯ > ẹ́u̯, puis eu_oeu et oeu_oe (peu); Ouest ọ́u̯ > u (pou)",
      1100, 1199, "XIIe s.", "au_monoph", "paucum: [pǫ́u̯] > [pọ́u̯] (p.64)", "L p.64"),
    _rule("trit_uo_u", "coalescence", "úọ̯u̯ > úę̯u̯ > ǘę̯u̯ > ǘœ̣̯u̯",
      "triphtongue úǫ̯ + u̯ (XIe s.): seconde différenciation ọ > ę, ú > ǘ, labialisation ę > œ̣",
      1000, 1099, "XIe s.", "", "locum: [lúọ̯u̯] > [lúę̯u̯] (p.66-67)", "L p.66-67"),
    _rule("trit_uo_u_reduc", "dissimilation", "ü̯œ̣́u̯ > i̯œ̣́u̯ > yœ̣́ ; ü̯œ̣́u̯ > œ̣́u̯ > œ̣́",
      "après la bascule (ü̯œ̣́u̯, XIIe s.): dissimilation partielle ü̯ > i̯ (lieu, yeux); totale après f, v, k, g (feu, jeu)",
      1100, 1199, "XIIe s.²", "trit_uo_u", "locum: [lü̯œ̣́u̯] > [li̯œ̣́u̯] (p.66-67)", "L p.66-67, p.100-101"),
    _rule("trit_ie_u", "labialisation", "íę̯u̯ > íœ̣̯u̯ ; íẹ̯u̯ > íœ̣̯u̯",
      "íę̯ + u̯ (coalescence ou ł vocalisé): labialisation du médian; puis bascule (i̯œ̣́u̯), consonif (yœ̣́u̯) et oeu_oe (yœ̣́)",
      1100, 1199, "XIIe s.", "", "deum: [díę̯u̯] > [díœ̣̯u̯] (p.65)", "L p.63-66, p.98"),
    _rule("labial_y", "fausse palatalisation", "p + y > p + t͜š ; b + y > b + d͜ž ; v + y > v + d͜ž ; m + y > n + d͜ž",
      "labiale + y: les labiales ne se palatalisent pas; y se renforce en chuintante (yod sourd après p); m se dentalise en n; la labiale implosive tombe vers le IXe s. (labiales_impl)",
      200, 399, "IIIe-IVe s.", "hiatus_y_w", "sapiatis: [sapyátẹs] > [sapt͜šátẹs] (p.160)", "L p.160-163"),
    _rule("mny_mmy", "assimilation", "mny > mmy",
      "mny s'assimile en mmy avant la palatalisation de ny (IIe s.); suit ensuite m + y > nd͜ž (labial_y)",
      0, 99, "avant le IIe s.", "hiatus_y_w", "calumniam: [kalŭ́mnya] > [kalŭ́mmya] (p.163)", "L p.163-164"),
    _rule("palat_ng_ei", "palatalisation", "ṅg > n̮d̮ > n̮n̮ ; ṅk > n̮t̮ > n̮n̮ ; ng > n̮d̮ > n̮n̮ ; nk > n̮t̮ > n̮n̮",
      "ṅ + k, g devant e, i (n écrit pour ṅ admis); n̮n̮ entrave la tonique; implosif: i̯n̮ (VIIe s.) par depal",
      200, 299, "IIIe s.", "", "pungit: [pŭ́ṅgẹt] > [pŭ́n̮n̮ẹt] (p.139)", "L p.139"),
    _rule("palat_ng_y", "palatalisation", "ṅy > n̮ ; ny > n̮",
      "ṅ devant le y issu de k implosif (ṅ + k + t, s; kg_preconson): ṅ > n̮; le yod de transition suit par yod_transition; y > i̯ au VIIe s.",
      300, 349, "IVe s.¹", "kg_preconson", "punctum: [pŭ́ṅyt̮ŭ] > [pŭ́n̮t̮ŭ] (p.87-88)", "L p.87-88, p.137-138"),
    _rule("kw_forte", "réduction", "kw > k ; gw > g ; ku̯ > k ; gu̯ > g",
      "labiovélaire en position forte (initiale ou après consonne); intervocalique: gw > γw > w (non traité)",
      1000, 1099, "XIe s.", "", "linguam: [lẹ̃́ngwe̥] > [lẹ̃́nge̥] (p.176)", "L p.176-177"),
    _rule("w_germ", "renforcement", "w > gw",
      "w initial germanique (le w latin est déjà v au IIIe s.: w_init_beta, beta_v)",
      400, 499, "Ve s.", "", "werra: [wę́rra] > [gwę́rra] (p.176)", "L p.176"),
    _rule("gw_germ_g", "réduction", "gw > g",
      "gw issu du w germanique perd son appendice labial",
      1100, 1199, "XIIe s.", "w_germ", "werra: [gwę́rre̥] > [gę́rre̥] (p.176)", "L p.176"),
    _rule("palat_ssy", "palatalisation", "ssy > ss̮ > s̮s̮",
      "ss + y (IIe s.): palatalisation de la géminée, puis yod de transition (yod_transition); pas de sonorisation; ss > s au VIIe s.",
      100, 199, "IIe s.", "hiatus_y_w", "*bassiare: [bassyáre] > [bas̮s̮áre] (p.152)", "L p.152-153"),
    _rule("yod_bry", "yod de transition", "βry > yβr ; bry > ybr ; pry > ypr ; try > ytr",
      "b, p, t + r + y intervocaliques: le yod de transition se place devant l'occlusive (IVe s.¹); i̯ au VIIe s.",
      300, 349, "IVe s.¹", "hiatus_y_w", "ebrium: [ẹ́βryu] > [ẹ́yβru] (p.154)", "L p.154-155"),
]

NEW_RULES += _NEW_RULES_2026_12_18

# Decisoes humanas de 2026-12-19, so com Leonard (o docx nao foi usado).
# D-3: L p.9-10 da oe > ẹ e ae > ẹ (PRAEDA) no Ier s., ae > ę (CAELUM) no IIe s.
_AUDIT_2026_12_19: dict[str, dict[str, str]] = {
    "ae_oe": {
        "change": "oe > ẹ ; ae > ẹ",
        "conditions": "diphtongues latines oe et ae (certains mots: praeda); les autres ae > ę au IIe s. (ae_ouv)",
        "date_start": "0",
        "date_end": "99",
        "date_label": "Ier s.",
        "example": "poena: [póena] > [pẹ́na] (p.10)",
        "source": "L p.10",
        "to_check": "",
    },
    # D-4: L §2.2.3 (p.179) so da as labiais antes de s ou t; m + C > n permanece.
    "labiales_impl": {
        "change": "p, b, v + s, t > f > Ø ; m + C > n",
        "conditions": "labiale implosive devant s ou t (p, b, v > f > Ø vers le IXe s.); m devant consonne se dentalise en n et reste",
        "to_check": "",
    },
}
for _id, _fields in _AUDIT_2026_12_19.items():
    CORRECTIONS.setdefault(_id, {}).update(_fields)

_NEW_RULES_2026_12_19 = [
    _rule("ae_ouv", "monophtongaison", "ae > ę",
      "diphtongue latine ae (cas général: caelum); les ae fermés en ẹ dès le Ier s. relèvent de ae_oe",
      100, 199, "IIe s.", "", "caelum: [káelŭ] > [kę́lŭ] (p.10)", "L p.10"),
]
NEW_RULES += _NEW_RULES_2026_12_19


def apply(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    """Aplica CORRECTIONS linha a linha, preservando ordem e campos."""
    out: list[dict[str, str]] = []
    for row in rows:
        new = dict(row)
        for field, value in CORRECTIONS.get(row["id"], {}).items():
            new[field] = value
        out.append(new)
    return out


def validate(headers: list[str], rows: list[dict[str, str]], orig: list[dict[str, str]]) -> list[str]:
    """Validacoes obrigatorias do catalogo; devolve lista de problemas."""
    problems: list[str] = []
    missing = {r["id"] for r in orig} - {r["id"] for r in rows}
    if missing:
        problems.append(f"regras originais ausentes: {sorted(missing)}")
    ids = [r["id"] for r in rows]
    if len(set(ids)) != len(ids):
        problems.append(f"ids duplicados: {[i for i, c in Counter(ids).items() if c > 1]}")
    by_id = {r["id"]: r for r in rows}
    unknown = set(CORRECTIONS) - set(by_id)
    if unknown:
        problems.append(f"CORRECTIONS com ids inexistentes: {sorted(unknown)}")
    for r in rows:
        try:
            start, end = int(r["date_start"]), int(r["date_end"])
            if start > end:
                problems.append(f"{r['id']}: date_start {start} > date_end {end}")
        except ValueError:
            problems.append(f"{r['id']}: datas nao inteiras {r['date_start']!r}/{r['date_end']!r}")
        after = r["after"].strip()
        if after and after not in by_id:
            problems.append(f"{r['id']}: after inexistente {after!r}")
        if r["id"] in CORRECTIONS and not r["change"].strip():
            problems.append(f"{r['id']}: change vazio apos correcao")
        if r["id"] in CORRECTIONS and not r["conditions"].strip():
            problems.append(f"{r['id']}: conditions vazio apos correcao")
    # ciclo no DAG after
    state: dict[str, int] = {}

    def visit(node: str, stack: list[str]) -> None:
        state[node] = 1
        nxt = by_id[node]["after"].strip()
        if nxt in by_id:
            if state.get(nxt) == 1:
                problems.append(f"ciclo after: {' -> '.join(stack + [node, nxt])}")
            elif state.get(nxt, 0) == 0:
                visit(nxt, stack + [node])
        state[node] = 2

    for rid in ids:
        if state.get(rid, 0) == 0:
            visit(rid, [])
    return problems


def write_csv(path: Path, headers: list[str], rows: list[dict[str, str]]) -> None:
    """Grava UTF-8 sem BOM."""
    with path.open("w", encoding="utf-8", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=headers, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def simulate(orig: list[dict[str, str]], new: list[dict[str, str]]) -> str:
    """Simula rule_filter.can_apply com rules.csv e com rules_v3.csv (read-only)."""
    import sys

    sys.path.insert(0, str(ROOT))
    from src.tools import rule_filter

    forms = ["[kantā́rē]", "[bŏnĭtā́tĕ]", "[pŭ́ṅnōs]"]
    lines: list[str] = []
    for label, dataset in (("rules.csv (original)", orig), ("rules_v3.csv (corrigido)", new)):
        rule_filter.BY_ID = {r["id"]: r for r in dataset}
        rule_filter.RULES = dataset
        lines.append(f"== {label} ==")
        for form in forms:
            kept = [r["id"] for r in dataset if rule_filter.can_apply(r["id"], form)]
            lines.append(f"{form}: {len(kept)} regras mantidas")
            lines.append(f"  mantidas: {' '.join(kept)}")
        none_ids = [r["id"] for r in dataset if rule_filter._patterns(r["change"]) is None]
        lines.append(f"_patterns is None ({len(none_ids)}): {' '.join(none_ids)}")
        lines.append("")
    lines.append("== diferencas de pool (v3 - original / original - v3) ==")
    for form in forms:
        pools = []
        for dataset in (orig, new):
            rule_filter.BY_ID = {r["id"]: r for r in dataset}
            rule_filter.RULES = dataset
            pools.append({r["id"] for r in dataset if rule_filter.can_apply(r["id"], form)})
        lines.append(f"{form}: ganha {sorted(pools[1] - pools[0])} | perde {sorted(pools[0] - pools[1])}")
    return "\n".join(lines) + "\n"


def diff_report(headers: list[str], orig: list[dict[str, str]], new: list[dict[str, str]]) -> str:
    """Resumo campo a campo antes/depois."""
    lines = [
        "# Diff summary — rules.csv -> rules_v3.csv (Fase F)",
        "",
        "Gerado por `auditoria_rules_v3/audit_rules.py`. Apenas correcoes decididas; "
        "nenhum id removido/adicionado; cabecalhos identicos.",
        "",
    ]
    changed = 0
    for o, n in zip(orig, new):
        diffs = [(f, o[f], n[f]) for f in headers if o[f] != n[f]]
        if not diffs:
            continue
        changed += 1
        lines.append(f"## `{o['id']}`")
        for field, before, after in diffs:
            lines.append(f"- `{field}`")
            lines.append(f"  - antes: `{before}`")
            lines.append(f"  - depois: `{after}`")
        lines.append("")
    for row in new[len(orig):]:
        changed += 1
        lines.append(f"## `{row['id']}` (nouvelle règle)")
        for field in headers:
            if row[field]:
                lines.append(f"- `{field}`: `{row[field]}`")
        lines.append("")
    lines.insert(4, f"Regras alteradas: {changed}/{len(orig)} (+{len(new) - len(orig)} novas)")
    return "\n".join(lines)


def main() -> int:
    """Gera rules_v3.csv, valida, simula pools e escreve diff/simulacao."""
    OUTDIR.mkdir(parents=True, exist_ok=True)
    headers, orig = load(SRC)
    new = apply(orig) + [dict(row) for row in NEW_RULES]
    problems = validate(headers, new, orig)
    write_csv(DST, headers, new)
    raw = DST.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        problems.append("rules_v3.csv gravado COM BOM")
    (OUTDIR / "diff_summary.md").write_text(
        diff_report(headers, orig, new), encoding="utf-8"
    )
    (OUTDIR / "pool_simulation.txt").write_text(simulate(orig, new), encoding="utf-8")
    print(unicodedata.normalize("NFC", f"regras={len(new)} alteradas={sum(1 for o, n in zip(orig, new) if o != n)}"))
    if problems:
        print("PROBLEMAS:")
        for p in problems:
            print(f" - {p}")
        return 1
    print(f"validacao OK ({len(new)} linhas, ids unicos, datas, DAG after, sem BOM)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
