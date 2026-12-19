"""Experimental, independently testable writer for one phonetic rule."""

import json
from typing import Callable

from .tools.check import _units, diff_units
from .tools.check_v3 import check_notation, check_step, target_hint
from .tools.facts import word_facts


# Synthetic forms, checked against the dev and test datasets by the unit tests.
EXAMPLES = [
    {
        "rule_id": "syncope_pen",
        "change": "V > Ø",
        "before": "[kópĭta]",
        "good": "[kópta]",
        "bad": "[kópĭta]",
    },
    {
        "rule_id": "boulev_quant",
        "change": "V́ > V̄́",
        "before": "[kará]",
        "good": "[karā́]",
        "bad": "[kárā́]",
    },
    {
        "rule_id": "diph_fr_a",
        "change": "á > áę",
        "before": "[pará]",
        "good": "[paráę]",
        "bad": "[paráé]",
    },
    {
        "rule_id": "assourd",
        "change": "b > p",
        "before": "[karáb]",
        "good": "[karáp]",
        "bad": "[karát]",
    },
]

WRITER = """Ton seul rôle : décider si UNE règle s'applique, puis écrire la forme entière du mot.
Réponds seulement en JSON avec trois champs : possible (booléen), new_form (texte), explanation (une phrase courte).
Si la règle s'applique, possible=true et new_form est le mot entier entre crochets, modifié selon la règle.
Recopie les autres sons et leurs signes. Garde exactement un accent tonique ; ne le déplace que si la règle l'exige.
Si la règle ne s'applique pas ou si tu ne peux pas déterminer une transformation justifiée, réponds
possible=false, new_form="", avec une brève explication. Une condition inconnue n'est pas une preuve
que la règle est impossible ; n'invente pas non plus un changement.
Ne mets jamais de points de suspension, d'espace ou de forme tronquée dans new_form.

Exemples artificiels : les conditions sont supposées satisfaites.
- Syncope V > Ø : [kópĭta] -> bon [kópta] ; mauvais [kópĭta] (aucun changement).
- Allongement V́ > V̄́ : [kará] -> bon [karā́] ; mauvais [kárā́] (deux accents).
- Diphtongaison á > áę : [pará] -> bon [paráę] ; mauvais [paráé] (deux accents, mauvais son).
- Assourdissement b > p : [karáb] -> bon [karáp] ; mauvais [karát] (mauvais son).

Exemple de réponse : {"possible":true,"new_form":"[kópta]","explanation":"voyelle atone supprimée"}
Si une réponse est refusée, relis le problème et corrige-la, ou signale que tu ne peux pas l'appliquer."""

# The model fills fields in this order: the form comes before a bounded explanation,
# otherwise a rambling explanation used up num_predict before new_form was written.
WRITE_SCHEMA = {
    "type": "object",
    "properties": {
        "possible": {"type": "boolean"},
        "new_form": {"type": "string"},
        "explanation": {"type": "string", "maxLength": 200},
    },
    "required": ["explanation", "possible", "new_form"],
    "additionalProperties": False,
}

WRITER_TRIES = 2


def write_rule(
    form: str,
    rule: dict,
    ask: Callable,
    trace: list,
    diagnostics: dict,
    system_base: str = "",
) -> tuple[str, str] | None:
    """Write one rule, recording distinct outcomes and allowing one correction.

    Args:
        form: Current complete phonetic form.
        rule: Rule information; unreviewed examples are deliberately ignored.
        ask: Model callback that appends its response to ``trace``.
        trace: Mutable model-call trace.
        diagnostics: Mutable counters for writer and checker outcomes.
        system_base: Existing system instructions.

    Returns:
        The accepted form and explanation, or None when no step can be accepted.
    """
    example = next((item for item in EXAMPLES if item["rule_id"] == rule["id"]), None)
    example_text = (
        f"Exemple artificiel : {example['before']} -> {example['good']} ({example['change']}).\n"
        if example else ""
    )
    messages = [
        {"role": "system", "content": system_base + "\n" + WRITER},
        {
            "role": "user",
            "content": (
                f"Mot actuel : {form}\n"
                f"Faits sur le mot :\n{word_facts(form)}\n\n"
                f"Règle {rule['id']} ({rule['name']}) : {rule['change']}\n"
                f"Conditions : {rule['conditions']}\n"
                f"{target_hint(rule['id'], rule['change'], form)}"
                f"{example_text}\n"
                "Donne la forme entière après cette seule règle et explique pourquoi elle s'applique."
            ),
        },
    ]
    outcomes = diagnostics.setdefault("writer_outcomes", {})

    def record(status: str) -> None:
        outcomes[status] = outcomes.get(status, 0) + 1
        trace[-1]["writer_status"] = status

    for attempt in range(1, WRITER_TRIES + 1):
        response = ask("writer", messages, schema=WRITE_SCHEMA)
        content = response.get("content") or ""
        try:
            answer = json.loads(content)
        except (json.JSONDecodeError, TypeError):
            answer = None
            status = "invalid_json"
            feedback = "Réponds avec un objet JSON complet et valide."
        else:
            if (
                not isinstance(answer, dict)
                or set(answer) != {"possible", "new_form", "explanation"}
                or type(answer["possible"]) is not bool
                or not isinstance(answer["new_form"], str)
                or not isinstance(answer["explanation"], str)
            ):
                status = "invalid_schema"
                feedback = "Utilise les trois champs du schéma avec les types demandés."
            elif answer["possible"] is False:
                record("declined")
                return None
            else:
                new = answer["new_form"].strip()
                if not new or len(new.split()) > 1:
                    status = "invalid_form"
                    feedback = "new_form doit contenir une seule forme complète entre crochets."
                elif not diff_units(_units(form), _units(new)):
                    status = "no_change"
                    feedback = (
                        f"La forme proposée est identique à {form}. Si la règle s'applique, "
                        "modifie uniquement le son concerné ; sinon réponds possible=false."
                    )
                else:
                    checked = check_step(form, new, rule["id"])
                    trace[-1]["check"] = checked
                    condition_status = checked.get("condition_status")
                    if condition_status:
                        statuses = diagnostics.setdefault("condition_status_counts", {})
                        statuses[condition_status] = statuses.get(condition_status, 0) + 1
                    if checked["ok"]:
                        record("accepted")
                        print(f"        {form} -> {new}  accepted (conditions: {condition_status})",
                              flush=True)
                        return new, answer["explanation"]
                    status = "check_rejected"
                    diagnostics["check_step_rejections_total"] = (
                        diagnostics.get("check_step_rejections_total", 0) + 1
                    )
                    categories = set()
                    if check_notation(new):
                        categories.add("notation")
                    if any(
                        problem.startswith(("rule ", "unknown rule "))
                        for problem in checked["problems"]
                    ):
                        categories.add("rule_mismatch")
                    if not categories:
                        categories.add("other")
                    rejection_types = diagnostics.setdefault("check_step_rejections_by_type", {})
                    for category in categories:
                        rejection_types[category] = rejection_types.get(category, 0) + 1
                    feedback = (
                        "Forme refusée : "
                        + json.dumps(checked["problems"], ensure_ascii=False)
                        + f". Repars de {form}."
                    )

        record(status)
        print(f"        writer {status} ({attempt}/{WRITER_TRIES}): {feedback}", flush=True)
        if attempt < WRITER_TRIES:
            # A truncated answer sent back is reproduced verbatim: send only the feedback.
            if status != "invalid_json":
                messages.append({"role": "assistant", "content": content})
            messages.append({"role": "user", "content": feedback})

    outcomes["exhausted"] = outcomes.get("exhausted", 0) + 1
    return None
