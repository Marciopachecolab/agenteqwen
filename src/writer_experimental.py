"""Experimental, independently testable writer for one phonetic rule.

The model names the sounds a rule changes, by their number in the word, and the code
builds the new form. In the dev run cc75a685, asked to rewrite the whole form, the
model copied it unchanged in 442 of 812 calls, even when told which sound to change.
"""

import dataclasses
import json
import unicodedata
from typing import Callable

from .tools.check import VOWEL_BASES, _show, _units, diff_units
from .tools.check_v3 import check_notation, check_step, target_hint
from .tools.facts import word_facts


# Synthetic forms, checked against the dev and test datasets by the unit tests.
EXAMPLES = [
    {
        "rule_id": "syncope_pen",
        "change": "V > Ø",
        "before": "[kópĭta]",
        "edits": [{"son": 4, "ancien": "ĭ", "nouveau": ""}],
        "good": "[kópta]",
        "bad": "[kópĭta]",
    },
    {
        "rule_id": "boulev_quant",
        "change": "V́ > V̄́",
        "before": "[kará]",
        "edits": [{"son": 4, "ancien": "á", "nouveau": "ā́"}],
        "good": "[karā́]",
        "bad": "[kárā́]",
    },
    {
        "rule_id": "diph_fr_a",
        "change": "á > áę",
        "before": "[pará]",
        "edits": [{"son": 4, "ancien": "á", "nouveau": "áę"}],
        "good": "[paráę]",
        "bad": "[paráé]",
    },
    {
        "rule_id": "assourd",
        "change": "b > p",
        "before": "[karáb]",
        "edits": [{"son": 5, "ancien": "b", "nouveau": "p"}],
        "good": "[karáp]",
        "bad": "[karát]",
    },
]

WRITER = """Ton seul rôle : décider si UNE règle s'applique, puis dire quels sons elle change.
Réponds seulement en JSON avec trois champs : possible (booléen), edits (liste), explanation (une phrase courte).
Les sons du mot sont numérotés. Chaque edit est {"son": numéro, "ancien": le son tel qu'il est écrit, "nouveau": le son après la règle}.
nouveau="" : le son disparaît. Pour ajouter un son, réécris le son voisin avec l'ajout (á devient áę).
Un edit par son changé ; ne liste pas les sons qui ne changent pas. Garde exactement un accent tonique ;
ne le déplace que si la règle l'exige.
Si la règle ne s'applique pas ou si tu ne peux pas déterminer une transformation justifiée, réponds
possible=false, edits=[], avec une brève explication. Une condition inconnue n'est pas une preuve
que la règle est impossible ; n'invente pas non plus un changement.

Exemples artificiels : les conditions sont supposées satisfaites.
- Syncope V > Ø : [kópĭta] -> bon {"son":4,"ancien":"ĭ","nouveau":""}, soit [kópta] ; mauvais nouveau="ĭ", soit [kópĭta] (aucun changement).
- Allongement V́ > V̄́ : [kará] -> bon {"son":4,"ancien":"á","nouveau":"ā́"}, soit [karā́] ; mauvais : en plus {"son":2,"ancien":"a","nouveau":"á"}, soit [kárā́] (deux accents).
- Diphtongaison á > áę : [pará] -> bon {"son":4,"ancien":"á","nouveau":"áę"}, soit [paráę] ; mauvais nouveau="áé", soit [paráé] (deux accents, mauvais son).
- Assourdissement b > p : [karáb] -> bon {"son":5,"ancien":"b","nouveau":"p"}, soit [karáp] ; mauvais nouveau="t", soit [karát] (mauvais son).

Exemple de réponse : {"possible":true,"edits":[{"son":4,"ancien":"ĭ","nouveau":""}],"explanation":"voyelle atone supprimée"}
Si une réponse est refusée, relis le problème et corrige-la, ou signale que tu ne peux pas l'appliquer."""

# The model fills fields in this order: the edits come before a bounded explanation,
# otherwise a rambling explanation used up num_predict before the answer was written.
WRITE_SCHEMA = {
    "type": "object",
    "properties": {
        "possible": {"type": "boolean"},
        "edits": {
            "type": "array",
            "maxItems": 8,
            "items": {
                "type": "object",
                "properties": {
                    "son": {"type": "integer", "minimum": 1},
                    "ancien": {"type": "string", "maxLength": 12},
                    "nouveau": {"type": "string", "maxLength": 12},
                },
                "required": ["son", "ancien", "nouveau"],
                "additionalProperties": False,
            },
        },
        "explanation": {"type": "string", "maxLength": 200},
    },
    "required": ["explanation", "possible", "edits"],
    "additionalProperties": False,
}

WRITER_TRIES = 2


def numbered_sounds(form: str) -> str:
    """'1 m · 2 ū́ · 3 r', the numbers the writer uses in its edits."""
    return " · ".join(f"{number} {_show(unit)}" for number, unit in enumerate(_units(form), 1))


def _valid_edits(edits) -> bool:
    return isinstance(edits, list) and all(
        isinstance(item, dict) and set(item) == {"son", "ancien", "nouveau"}
        and type(item["son"]) is int and isinstance(item["ancien"], str) and isinstance(item["nouveau"], str)
        for item in edits
    )


def apply_edits(form: str, edits: list) -> tuple[str | None, str]:
    """Build the form after the edits; on a wrong edit, None and a French problem for the model."""
    sounds = [_show(unit) for unit in _units(form)]
    seen: set[int] = set()
    stressed_edit = 0
    for item in edits:
        number = item["son"]
        old = unicodedata.normalize("NFC", item["ancien"].strip().strip("`"))
        new = unicodedata.normalize("NFC", item["nouveau"].strip())
        if not 1 <= number <= len(sounds):
            return None, f"le mot n'a que {len(sounds)} sons (numéros 1 à {len(sounds)})"
        if number in seen:
            return None, f"le son {number} est modifié deux fois : un seul edit par son"
        seen.add(number)
        if old != sounds[number - 1]:
            return None, f"le son {number} est `{sounds[number - 1]}`, pas `{old}`"
        if any(char in new for char in "[]().") or len(new.split()) > 1:
            return None, "nouveau doit être un son, sans crochets, points ni espace"
        sounds[number - 1] = new
        if "́" in unicodedata.normalize("NFD", old):
            stressed_edit = number
    built = "".join(sounds)
    if stressed_edit and not any(unit.has_acute for unit in _units(built)):
        sounds[stressed_edit - 1] = _with_stress(sounds[stressed_edit - 1])
        built = "".join(sounds)
    return unicodedata.normalize("NFC", "[" + built + "]"), ""


def _with_stress(sound: str) -> str:
    """Put back the acute the model dropped, on the first vowel of its new sound.

    Only called when the built form has no stressed vowel, a form check_step
    always refuses: keeping the stress cannot hide a wrong change.
    """
    units = _units(sound)
    for index, unit in enumerate(units):
        if unit.base in VOWEL_BASES:
            units[index] = dataclasses.replace(unit, has_acute=True)
            return "".join(_show(item) for item in units)
    return sound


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
        f"Exemple artificiel : {example['before']} -> "
        f"{json.dumps(example['edits'][0], ensure_ascii=False)}, soit {example['good']} "
        f"({example['change']}).\n"
        if example else ""
    )
    messages = [
        {"role": "system", "content": system_base + "\n" + WRITER},
        {
            "role": "user",
            "content": (
                f"Mot actuel : {form}\n"
                f"Sons numérotés : {numbered_sounds(form)}\n"
                f"Faits sur le mot :\n{word_facts(form)}\n\n"
                f"Règle {rule['id']} ({rule['name']}) : {rule['change']}\n"
                f"Conditions : {rule['conditions']}\n"
                f"{target_hint(rule['id'], rule['change'], form)}"
                f"{example_text}\n"
                "Donne les sons que cette seule règle change (edits) et explique pourquoi elle s'applique."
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
                or set(answer) != {"possible", "edits", "explanation"}
                or type(answer["possible"]) is not bool
                or not _valid_edits(answer["edits"])
                or not isinstance(answer["explanation"], str)
            ):
                status = "invalid_schema"
                feedback = "Utilise les trois champs du schéma avec les types demandés."
            elif answer["possible"] is False:
                record("declined")
                return None
            else:
                new, problem = apply_edits(form, answer["edits"])
                if new is None:
                    status = "invalid_edit"
                    feedback = f"Edit refusé : {problem}. Sons numérotés : {numbered_sounds(form)}."
                elif not diff_units(_units(form), _units(new)):
                    status = "no_change"
                    feedback = (
                        f"La forme obtenue est identique à {form}. Si la règle s'applique, "
                        "donne dans nouveau le son changé ; sinon réponds possible=false."
                    )
                else:
                    trace[-1]["new_form"] = new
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
                        f"Forme obtenue {new} refusée : "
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
