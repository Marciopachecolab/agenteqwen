"""Compares the CHANGES of the model with the changes of the jury, instead of the whole forms.

    python -m src.change_metric                          every run on dev -> runs/changes_dev.md
    python -m src.change_metric gpt5_agent-period-ex     also prints every change of that run

[kantáre] > [k̮antáre] and [kantárę] > [k̮antárę] are the same change, k > k̮, even if the two words
are different because of an earlier mistake.

1. Each form is compared with the one before (the first with the Latin form) and split into changes:
   a sound replaced (k > k̮), lost (e > Ø) or added (Ø > d). Affricates (t͜š, ts...) are one sound.
2. Length is ignored, and i̯ = i, u̯ = u. Stress is ignored too, unless it is the only thing that changes in the step.
3. Two changes are the same if the new sound is identical and the old sound is the same letter: the
   dots and hooks of an old vowel don't count (e > Ø = ę > Ø), they may come from an earlier step.
4. Each change is paired once. The position in the word, the date and the explanation are not checked.
changes found = jury changes found / jury changes;  changes right = model changes right / model changes
(per word, then averaged over the words and the runs). Uses the saved predictions: no model call.
"""

import json
import re
import sys
import unicodedata
from dataclasses import dataclass
from pathlib import Path

from .evaluation import _parse_units, load_entries, load_runs
from .run import OUTPUTS

ROOT = Path(__file__).resolve().parents[1]
NOTHING, TIE, SEMI = "Ø", "͜", "̯"
VOWELS = set("aeiouœəɛɔ")
GLIDES = {"y", "w", "i", "u", "ẅ"}                         # when not syllabic
AFFRICATES = {("t", "s"), ("t", "š"), ("d", "z"), ("d", "ž")}


@dataclass
class Sound:
    text: str            # without length and stress
    stressed: bool
    vowel: bool          # syllabic vowel (i̯ and u̯ are not)

    @property
    def letter(self) -> str:
        """What is compared for the OLD sound: a vowel without its marks, a consonant as it is."""
        return unicodedata.normalize("NFD", self.text)[0] if self.vowel else self.text.replace(TIE, "")


def sounds(form: str, latin: bool = False) -> list:
    """The sounds of a form. Optional sounds, e.g. (z), are left out, except the Latin final (m)."""
    inside = re.findall(r"\[([^\]]*)\]", form or "")
    text = inside[-1] if inside else (form or "").strip("[]")
    text = re.sub(r"[()]", "", text) if latin else re.sub(r"\([^)]*\)", "", text)
    text = re.sub(r"[\s.\-ˈˌ'’]", "", text)
    out, joined = [], False
    for u in _parse_units(text)[0]:
        key = unicodedata.normalize("NFC", u.base + "".join(sorted(u.other_diacritics)))
        if u.base in "iu":                                   # the jury writes both u and u̯ in diphthongs
            key = key.replace(SEMI, "")
        if out and (joined or (out[-1].text, key) in AFFRICATES):
            out[-1].text += key
        else:
            out.append(Sound(key, u.has_acute, u.base in VOWELS and SEMI not in u.other_diacritics))
        joined = TIE in u.other_diacritics
    return out


def _cost(a: Sound, b: Sound) -> float:
    if a.text == b.text:
        return 0
    if unicodedata.normalize("NFD", a.text)[0] == unicodedata.normalize("NFD", b.text)[0]:
        return 0.3
    if a.vowel == b.vowel:
        return 0.9
    glide = b if a.vowel else a
    return 1.5 if glide.text in GLIDES else 2.5              # u > w is one change; ę > d is a loss and an addition


def align(a: list, b: list) -> list:
    """Pairs (index in a or None, index in b or None), with the fewest and smallest changes."""
    n, m = len(a), len(b)
    d = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(n, -1, -1):
        for j in range(m, -1, -1):
            if i == n or j == m:
                d[i][j] = float(n - i + m - j)
            else:
                d[i][j] = min(_cost(a[i], b[j]) + d[i + 1][j + 1], 1 + d[i + 1][j], 1 + d[i][j + 1])
    out, i, j = [], 0, 0
    while i < n or j < m:
        if i < n and j < m and abs(d[i][j] - _cost(a[i], b[j]) - d[i + 1][j + 1]) < 1e-9:
            out.append((i, j)); i += 1; j += 1
        elif i < n and (j == m or abs(d[i][j] - 1 - d[i + 1][j]) < 1e-9):
            out.append((i, None)); i += 1
        else:
            out.append((None, j)); j += 1
    return out


def changes(latin: str, forms: list) -> list:
    """Every change, in order: {step, old, new, old_letter}."""
    before, out = sounds(latin, latin=True), []
    for step, form in enumerate(forms, 1):
        after, here = sounds(form), []
        pairs = align(before, after)
        for i, j in pairs:
            a, b = before[i] if i is not None else None, after[j] if j is not None else None
            if a is None or b is None or a.text != b.text:
                here.append({"step": step, "old": a.text if a else NOTHING, "new": b.text if b else NOTHING,
                             "old_letter": a.letter if a else NOTHING})
        if not here:                                         # same sounds: did the stress move?
            lost = [i for i, j in pairs if before[i].stressed and not after[j].stressed]
            won = [j for i, j in pairs if after[j].stressed and not before[i].stressed]
            if lost and won:
                here.append({"step": step, "old": f"accent on {before[lost[0]].text}", "new": f"accent on {after[won[0]].text}",
                             "old_letter": before[lost[0]].letter})
        out += here
        before = after
    return out


def _same(a: dict, b: dict) -> bool:
    return a["old_letter"] == b["old_letter"] and a["new"] == b["new"]


def pair(jury: list, model: list) -> None:
    """Marks the changes that are in both lists with "pair"; each change is used once."""
    for j in jury:
        m = next((m for m in model if "pair" not in m and _same(j, m)), None)
        if m:
            j["pair"], m["pair"] = f"{m['old']} > {m['new']}", f"{j['old']} > {j['new']}"


def score_word(pred: dict, gold: dict) -> dict:
    """When the jury accepts several forms, the version closest to the model is used."""
    best = None
    for k in range(max(len(s["forms"]) for s in gold["steps"])):
        jury = changes(gold["latin_form"], [s["forms"][min(k, len(s["forms"]) - 1)] for s in gold["steps"]])
        model = changes(pred.get("latin_form", ""), [s["form"] for s in pred["steps"]])
        pair(jury, model)
        found, right = sum("pair" in c for c in jury), sum("pair" in c for c in model)
        res = {"found": found / len(jury), "right": right / len(model) if model else 0.0, "jury": jury, "model": model,
               "counts": (found, len(jury), right, len(model))}
        if best is None or (res["found"], res["right"]) > (best["found"], best["right"]):
            best = res
    return best


def score_file(pred_path: Path, gold: dict) -> dict:
    preds = load_entries(pred_path)
    return {i: score_word(preds[i], gold[i]) for i in gold if i in preds}


def main():
    split, detail = "dev", set(sys.argv[1:])
    gold = load_entries(ROOT / f"data/dataset/phonetics/{split}.json")
    mean = lambda xs: sum(xs) / len(xs)
    rows = []
    for folder in [f for group in OUTPUTS for f in sorted((ROOT / "runs" / group).glob("*/"))]:
        runs = [score_file(p, gold) for p in sorted(folder.glob(f"{split}_predictions*.json"))]
        runs = [r for r in runs if len(r) == len(gold)]      # complete runs only, as in comparison_dev.md
        if not runs:
            continue
        old = [r["summary"] if "summary" in r else r for r in load_runs(folder, split)]
        found, right = ([mean([w[k] for w in r.values()]) for r in runs] for k in ("found", "right"))
        rows.append((folder.name, len(runs), mean([o["exact_recall"] for o in old]), mean([o["exact_precision"] for o in old]),
                     mean(found), min(found), max(found), mean(right), min(right), max(right)))
        if folder.name in detail:
            for i, w in runs[0].items():
                f, nj, r, nm = w["counts"]
                print(f"\n## {gold[i]['etymon']}: {f}/{nj} jury changes found, {r}/{nm} model changes right")
                for who in ("jury", "model"):
                    print(f"  {who:5s}", " | ".join(f"{c['step']}. {c['old']} > {c['new']} {'✓' if 'pair' in c else '✗'}" for c in w[who]))
    table = ["| config | runs | jury steps found (whole form) | model steps right (whole form) | **changes found** | **changes right** |", "|---" * 6 + "|"]
    for n, k, a, b, f, f0, f1, r, r0, r1 in rows:
        rng = lambda x, y: f" ({x:.2f}–{y:.2f})" if k > 1 else ""
        table.append(f"| {n} | {k} | {a:.2f} | {b:.2f} | {f:.2f}{rng(f0, f1)} | {r:.2f}{rng(r0, r1)} |")
    out = ROOT / "runs" / f"changes_{split}.md"
    out.write_text(f"# Changes compared with the jury's changes ({split})\n\nMethod: see src/change_metric.py.\n\n" + "\n".join(table) + "\n", encoding="utf-8")
    print("\n" + "\n".join(table) + f"\n-> {out}")


if __name__ == "__main__":
    main()
