"""The tools of Loops 5 and 6: start_derivation, apply_rule and submit. The model only chooses the
Latin form and the rules; the code checks each rule's conditions and writes the new form.

One Derivation = one word. It remembers the word as segments (rule_engine.Seg), not as text:
later rules need details that are not written in the form (Latin lengths, where a sound comes from).

apply_rule(rule_id, explanation) answers with a "status":
    applied            the form changed: one step is saved (two for bartsch_1), dated by the rule
    no_visible_change  the rule applies but the written form stays the same: no step, not a refusal
    refused            the conditions are not met in the current form: nothing changes; "reason" is
                       sound_not_in_word or conditions_not_met
    error              unknown rule, rule without code (erasme), or no derivation started
A rule that is older than one already applied is accepted, with a "warning".

The conditions are those of the code of rule_engine.py.

Loop 6 ("context": "rebuilt" in the config) uses the same tools, but the model does not see its
past calls: at each turn, context() writes what it needs from the derivation kept here, with what
is already done, what to do next and the last calls in one line each (without this, GPT-5 called
latin_form and start_derivation again and again). The Latin form can then be fixed only once. save()
writes the same information to a file, to follow a word (an interrupted word starts again).
"""

import difflib
import json
import unicodedata
from pathlib import Path

from .. import rule_engine as engine
from .latin import latin_form
from .rule_filter import can_apply
from .rules import BY_ID, _year, rules_in_period

# k̮ and t̮ are written the same whether they come from k + e, i or from k + a: these rules need
# the one before them in the same series (the rule engine gets this from its fixed order)
SERIES = {"dental_ke": "palat_ke", "assib_ke": "dental_ke", "dental_ka": "palat_ka", "assib_ka": "dental_ka"}
LENGTHS = (engine.MACRON, engine.BREVE)


def _clean(form: str) -> str:
    return unicodedata.normalize("NFC", unicodedata.normalize("NFD", form)).strip().strip("[]").replace(" ", "")


def _sound(seg) -> str:
    """A segment as text, with its Latin length as long as it is marked."""
    length = "".join(m for m in LENGTHS if m in seg.marks)
    if not length:
        return unicodedata.normalize("NFC", seg.text())
    text = unicodedata.normalize("NFD", seg.text())
    return unicodedata.normalize("NFC", text[0] + length + text[1:])


def show(word: list) -> str:
    return "[" + "".join(_sound(s) for s in word) + "]"


def _diff(before: list, after: list) -> str:
    a, b = [_sound(s) for s in before], [_sound(s) for s in after]
    return " ; ".join(f"{''.join(a[i:j]) or 'Ø'} > {''.join(b[k:m]) or 'Ø'}"
                      for op, i, j, k, m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()
                      if op != "equal")


def run_rule(rule_id: str, word: list, etymon: str = "") -> tuple:
    """Tries one rule on the word. Returns (forms, bookkeeping): forms is the list of forms it
    gives (usually one), or None if its conditions are not met; bookkeeping is the word with what
    the rule noted on it (kept even when it does not apply, as in rule_engine.derive)."""
    if rule_id == "boulev_quant":   # only lengths: nothing to write, and the Latin lengths are still needed
        return [word], word
    if rule_id == "affaib_fin":     # amuis_fin marks the final vowel that stays as a support
        _, word = run_rule("amuis_fin", word, etymon)
    names = ["syncope_pen_early", "syncope_pen_late"] if rule_id == "syncope_pen" else [rule_id]
    for name in names:
        work = [s.copy() for s in word]
        fn = getattr(engine, "r_" + name)
        res = fn(work, etymon) if name == "retab_fin" else fn(work)
        if res is not None:
            return (res if res and isinstance(res[0], list) else [res]), work
    return None, (work if rule_id == "amuis_fin" else word)


def refusal(rule_id: str, form: str) -> dict:
    """Why a rule does not apply."""
    if not can_apply(rule_id, form):
        return {"reason": "sound_not_in_word",
                "message": f"refused: the sound that this rule changes ({BY_ID[rule_id]['change']}) is not in {form}"}
    return {"reason": "conditions_not_met",
            "message": f"refused: the conditions are not met in {form}. Conditions: {BY_ID[rule_id]['conditions']}"}


class Derivation:
    def __init__(self, rebuilt: bool = False):
        self.rebuilt = rebuilt  # Loop 6
        self.readings = {}      # cleaned form -> (form, word asked), from latin_form
        self.latin = None       # the Latin form chosen
        self.etymon = ""
        self.word = None        # the current form (segments)
        self.steps = []
        self.applied = []       # ids of the rules accepted, in order
        # what Loop 6 shows besides the steps
        self.analyses = None    # the last answer of latin_form, shown until start_derivation
        self.periods = []       # periods already looked at, in order
        self.rules = None       # the last list of rules, kept until another period is asked
        self.unchanged = []     # rules accepted that did not change the written form
        self.refused = {}       # rule id -> why, on the current form only
        self.last = []          # (call, answer) of the last turn, without the lists shown elsewhere
        self.calls = []         # every call with its result, in one line

    # ----- tools -----

    def latin_form(self, a: dict):
        out = latin_form(a["word"])
        for r in out if isinstance(out, list) else []:
            if r.get("latin_form"):
                self.readings[_clean(r["latin_form"])] = (r["latin_form"], a["word"])
        self.analyses = out
        return out

    def rules_in_period(self, a: dict) -> list:
        out = rules_in_period(a["date_from"], a["date_to"])
        self.rules = (a["date_from"], a["date_to"], out)
        if self.rules[:2] not in self.periods:
            self.periods.append(self.rules[:2])
        return out

    def start(self, a: dict) -> dict:
        if not self.readings:
            return {"error": "call latin_form first"}
        if self.steps:
            return {"error": "the derivation has already started", "current_form": show(self.word)}
        if self.rebuilt and self.word is not None:
            return {"error": "the Latin form is already fixed: apply a rule or look at the next period",
                    "current_form": show(self.word)}
        found = self.readings.get(_clean(a["form"]))
        if found is None:
            return {"error": "this form is not one of the readings of latin_form; copy one of them exactly",
                    "readings": [f for f, _ in self.readings.values()]}
        self.latin, self.etymon = found
        self.word, self.applied, self.unchanged, self.refused = engine.parse(self.latin), [], [], {}
        return {"status": "started", "current_form": show(self.word)}

    def apply(self, a: dict) -> dict:
        out = self._apply(a)
        if out.get("status") == "refused":
            self.refused[a["rule_id"]] = out["message"].split(" Conditions:")[0].removeprefix("refused: ")
        elif out.get("status") == "applied":
            self.refused = {}           # another form: a refused rule may now be possible
        elif out.get("status") == "no_visible_change" and a["rule_id"] not in self.unchanged:
            self.unchanged.append(a["rule_id"])
        return out

    def _apply(self, a: dict) -> dict:
        if self.word is None:
            return {"error": "call start_derivation first"}
        rule = BY_ID.get(a["rule_id"])
        now = show(self.word)
        if rule is None:
            return {"error": f"unknown rule '{a['rule_id']}': use the ids given by rules_in_period", "current_form": now}
        rid = rule["id"]
        if rid in engine.SKIPPED:
            return {"error": f"the rule '{rid}' cannot be applied by the tool", "current_form": now}
        missing = SERIES.get(rid)
        if missing and missing not in self.applied and can_apply(rid, now):
            return {"status": "refused", "reason": "conditions_not_met", "current_form": now,
                    "message": f"refused: this rule follows {missing}, which has not been applied. "
                               f"Conditions: {rule['conditions']}"}
        forms, noted = run_rule(rid, self.word, self.etymon)
        if forms is None:
            self.word = noted
            return {"status": "refused", **refusal(rid, now), "current_form": now}
        out = {"status": "applied", "previous_form": now}
        start, end = _year(rule["date_start"]), _year(rule["date_end"])
        later = [r for r in self.applied if end is not None and (_year(BY_ID[r]["date_start"]) or -999) > end]
        before, changed = self.word, False
        for f in forms:
            if show(f) == show(self.word):
                continue
            changed = True
            self.word = f
            self.steps.append({
                "step": len(self.steps) + 1, "date": rule["date_label"],
                "period": {"start": start if start is not None else 0, "end": end if end is not None else start or 0},
                "form": show(f), "explanation": f"{rule['name']} ({rid}) : {a.get('explanation', '')}", "rule_id": rid})
        self.applied.append(rid)
        if changed:
            out.update(changed=_diff(before, self.word), current_form=show(self.word))
        else:
            out.update(status="no_visible_change", current_form=now,
                       message="the rule applies, but the written form does not change: no step saved")
        if later:
            out["warning"] = f"this rule ({rule['date_label']}) is older than {later[-1]} ({BY_ID[later[-1]]['date_label']}), already applied"
        return out

    def answer(self):
        """The answer in OUTPUT_SCHEMA, from the saved steps; None if no Latin form was chosen."""
        if self.word is None:
            return None
        word = engine.parse(self.latin)
        k, n = engine.stress_nucleus(word), len(engine.nuclei(word))
        place = "" if k is None else {n - 1: "dernière", n - 2: "pénultième", n - 3: "antépénultième"}.get(k, "première")
        return {"latin_form": self.latin,
                "accent_justification": f"accent sur la syllabe {place}, selon la quantité de la pénultième (latin_form)",
                "steps": [{k: v for k, v in s.items() if k != "rule_id"} for s in self.steps],
                "final_form": show(self.word) if self.steps else self.latin}

    # ----- Loop 6 -----

    def note_turn(self, results: list):
        """Keeps the answers of the last turn: [(tool name, arguments, output)]."""
        self.last = [(f"{name}({json.dumps(args, ensure_ascii=False)})",
                      "voir plus haut" if name in ("latin_form", "rules_in_period") and isinstance(out, list) else out)
                     for name, args, out in results]
        self.calls += [self._one_line(*r) for r in results]

    @staticmethod
    def _one_line(name: str, args, out) -> str:
        args = args if isinstance(args, dict) else {}
        shown = ", ".join(str(v) for k, v in args.items() if k != "explanation")
        if isinstance(out, list):
            result = f"{len(out)} " + ("règles" if name == "rules_in_period" else "analyses")
        else:
            result = out.get("status") or "erreur"
            if result == "applied":
                result += f" {out['current_form']}"
        return f"{name}({shown}) -> {result}"

    def context(self) -> str:
        """Where the derivation is now: all that the model sees besides the instructions."""
        lines = ["=== ÉTAT ACTUEL ===",
                 "(Tu ne vois pas tes appels précédents : tout ce qui compte est résumé ici.)"]
        if self.word is None:
            lines.append("Forme latine : pas encore fixée")
            if self.analyses is not None:
                lines.append("Analyses de latin_form : " + json.dumps(self.analyses, ensure_ascii=False))
        else:
            lines += [f"Mot latin : {self.etymon}   Forme de départ : {self.latin}", "", "Dérivation jusqu'ici :"]
            before = self.latin
            for s in self.steps:
                lines.append(f"{s['step']}. {before} > {s['form']}   ({s['rule_id']}, {s['date']})")
                before = s["form"]
            if not self.steps:
                lines.append("(aucune étape)")
            lines += ["", f"Forme actuelle : {show(self.word)}   Dernière date atteinte : "
                      + (self.steps[-1]["date"] if self.steps else "aucune")]
            if self.unchanged:
                lines.append("Règles acceptées sans changement visible : " + ", ".join(self.unchanged))
            if self.refused:
                lines.append("Règles refusées sur cette forme :")
                lines += [f"- {rid} : {why}" for rid, why in self.refused.items()]
        if self.calls:
            lines += ["", "Tes derniers appels (du plus ancien au plus récent) :"]
            lines += [f"- {c}" for c in self.calls[-5:]]
            lines.append("")
        if self.periods:
            lines.append("Périodes déjà consultées : " + ", ".join(f"{a} à {b}" for a, b in self.periods))
        if self.rules is not None:
            a, b, found = self.rules
            lines += ["", f"Règles de la période {a} à {b} :", json.dumps(found, ensure_ascii=False)]
        if self.last:
            lines += ["", "Résultat du dernier appel :"]
            lines += [f"{call} -> {out if isinstance(out, str) else json.dumps(out, ensure_ascii=False)}"
                      for call, out in self.last]
        lines += ["", "À faire maintenant :"]
        if self.word is not None:
            lines.append("La forme latine est déjà fixée : n'appelle plus latin_form ni start_derivation. "
                         "Applique une règle de la liste ci-dessus ou, si plus aucune ne convient, demande la période "
                         "suivante, jamais encore consultée. Quand toutes les périodes jusqu'au français moderne sont "
                         "faites, appelle submit.")
        elif self.analyses is not None:
            lines.append("latin_form est fait : choisis une des analyses et appelle start_derivation.")
        else:
            lines.append("Appelle latin_form.")
        return "\n".join(lines)

    def save(self, path):
        """The derivation table as a JSON file, rewritten after each turn."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({
            "etymon": self.etymon, "latin_form": self.latin, "steps": self.steps,
            "current_form": show(self.word) if self.word is not None else None,
            "rules_applied": self.applied, "rules_without_visible_change": self.unchanged,
            "refused_on_current_form": self.refused, "periods_seen": self.periods,
        }, ensure_ascii=False, indent=2), encoding="utf-8")

    def submit(self, a: dict) -> dict:
        if self.word is None:
            return {"error": "call latin_form, then start_derivation, first"}
        return {"status": "submitted", "steps": self.answer()["steps"]}

