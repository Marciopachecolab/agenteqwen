"""Materializa o catalogo V2 independente; nao altera o catalogo original."""

import csv
from pathlib import Path


def main():
    path = Path(__file__).parent / "src/tools/rules.csv"
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        rows = list(reader)
    by_id = {r["id"]: r for r in rows}
    by_id["gemin"]["after"] = "amuis_fin"
    by_id["epenth_t"]["after"] = "amuis_fin,gemin"
    by_id["depal"]["after"] = "gemin,epenth_t"
    additions = [
        ("theta_s_t", "assimilation dentale", "θs > ts", "groupe dental final θs", 650, 699, "assourd"),
        ("nasal_oi_ue", "assimilation du diphtongue nasal", "ọ̃́ĩ > ọ̃́ẹ̃ > ṹẹ̃", "deux elements nasalises, accent sur le premier", 1100, 1199, "nasal_diph_1"),
        ("au_l_assim", "assimilation du au tardif", "áu̯ > áọ", "u issu de la vocalisation de l velar, origine conservee", 1500, 1549, "vocal_l"),
        ("au_l_velar", "velarisation du au tardif", "áọ > ấọ", "second element issu de au_l_assim", 1525, 1575, "au_l_assim"),
        ("au_l_monoph", "monophtongaison du au tardif", "ấọ > ọ́", "diphtongue tardive preparee par au_l_velar", 1550, 1599, "au_l_velar"),
        ("loi_position_retab", "ouverture apres retablissement", "œ̣ > œ̨ ; ẹ > ę", "voyelle tonique devant r/R restabli, origine conservee", 1650, 1699, "retab_fin"),
    ]
    for rid, name, change, conditions, start, end, after in additions:
        row = {field: "" for field in fields}
        row.update(id=rid, name=name, change=change, conditions=conditions,
                   date_start=str(start), date_end=str(end), date_label=f"V2: {start}–{end}", after=after)
        if "source" in row:
            row["source"] = "V2: ajustement experimental confronte aux parcours du corpus dev; voir README"
        if rid in by_id:
            by_id[rid].update(row)
        else:
            rows.append(row)
    with path.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Catalogue V2: {len(rows)} regles.")


if __name__ == "__main__":
    main()
