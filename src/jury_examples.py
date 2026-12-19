"""jury_examples: retrieve worked derivations from the jury corpus as few-shot examples.

This is the lever nobody had used: the agent already has the jury's answers, so for a new
word we can show the model ONE OR TWO COMPLETE derivations of SIMILAR words, in the jury's
own Bourciez notation, and let it imitate the method (which rules, in which order, with
which forms). A small model follows a concrete worked example far better than an abstract
method description.

    python -m src.jury_examples cantare                      # best examples for "cantare"
    python -m src.jury_examples cantare --corpus data/dataset/phonetics/test.json --k 2

Leakage control (important):
  - The target etymon is ALWAYS excluded, so the model never sees the answer of the very
    word it is solving.
  - `exclude` / `exclude_split` let you drop whole groups of words (e.g. every word of the
    split you are about to evaluate on). If you evaluate on dev and your corpus IS dev,
    you must exclude the dev words, otherwise you are teaching to the test. The cleanest
    setup is a jury corpus separate from both dev and test; see TUTORIAL_boost.md.

Similarity is dependency-free (difflib only): etymon string similarity + phonetic overlap
between the target and the candidate's Latin form, when a Latin form is available.
"""

import argparse
import difflib
import json
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


# ---------- loading ----------

def load_corpus(path) -> list:
    """A jury corpus: a JSON list of derivations (same shape as dev.json / test.json)."""
    path = Path(path)
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        data = [data]
    return [e for e in data if e.get("etymon") and e.get("steps")]


def load_exclude(split: str) -> set:
    """Every etymon of a dataset split (data/dataset/phonetics/<split>.json), to exclude it."""
    path = ROOT / f"data/dataset/phonetics/{split}.json"
    if not path.exists():
        return set()
    return {e["etymon"] for e in json.loads(path.read_text(encoding="utf-8"))}


# ---------- similarity ----------

def _norm(s: str) -> str:
    """Lowercase, strip diacritics and brackets: compare letters, not marks."""
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if not unicodedata.combining(c) and c not in "[]() ").strip()


def _letters(s: str) -> set:
    return {c for c in _norm(s) if c.isalpha()}


def similarity(target_etymon: str, entry: dict, target_latin_form: str = "") -> float:
    """0..1: how similar `entry`'s derivation is to the target word. Higher = more useful
    as a few-shot example. Etymon string similarity dominates; phonetic overlap of the Latin
    forms refines it when a Latin form for the target is known."""
    etym_sim = difflib.SequenceMatcher(None, _norm(target_etymon), _norm(entry["etymon"])).ratio()
    score = 0.7 * etym_sim
    if target_latin_form:
        cand = entry.get("latin_form", "") or entry["etymon"]
        overlap = len(_letters(target_latin_form) & _letters(cand))
        union = len(_letters(target_latin_form) | _letters(cand)) or 1
        score += 0.3 * (overlap / union)
    else:
        # no Latin form yet: reward sharing the target's opening sounds (same initial cluster)
        cand = entry.get("latin_form", "") or entry["etymon"]
        t_head, c_head = _norm(target_etymon)[:3], _norm(cand)[:3]
        score += 0.3 * (1.0 if t_head and t_head == c_head else 0.0)
    return round(score, 4)


# ---------- retrieval ----------

def retrieve_examples(target_etymon: str, corpus: list, k: int = 2,
                      exclude: set = None, target_latin_form: str = "") -> list:
    """The k corpus entries most similar to the target, best first. The target's own etymon
    is always excluded; `exclude` drops any further etymon (e.g. the whole eval split)."""
    exclude = (exclude or set()) | {target_etymon}
    scored = []
    for e in corpus:
        if e["etymon"] in exclude:
            continue
        scored.append((similarity(target_etymon, e, target_latin_form), e))
    scored.sort(key=lambda x: -x[0])
    return [{"score": s, "entry": e} for s, e in scored[:k]]


# ---------- formatting for the prompt ----------

def _forms(entry: dict) -> list:
    """The derivation as a chain of forms: latin_form, each step's form(s), final_form."""
    chain = [entry.get("latin_form", "")]
    for st in entry["steps"]:
        chain.extend(st.get("forms") or ([st["form"]] if st.get("form") else []))
    if entry.get("final_form"):
        chain.append(entry["final_form"])
    # drop consecutive duplicates, keep order
    out = []
    for f in chain:
        if f and f not in out[-1:]:
            out.append(f)
    return out


def format_example(hit: dict) -> str:
    """One retrieved derivation as a compact worked example the model can imitate."""
    e = hit["entry"]
    lines = [f"Exemple résolu ({e['etymon']} > {e.get('text_form', e.get('modern_form', '?'))}) :"]
    lines.append(f"Forme latine : {e.get('latin_form', '?')}")
    for st in e["steps"]:
        tags = ", ".join(st.get("phenomenon_tags") or [])
        form = (st.get("forms") or ["?"])[-1]
        lines.append(f"- {st.get('date', '?')} : {form}" + (f"  [{tags}]" if tags else ""))
    lines.append(f"Forme finale : {e.get('final_form', '?')}")
    return "\n".join(lines)


def build_fewshot_block(target_etymon: str, corpus: list, k: int = 2,
                        exclude: set = None, target_latin_form: str = "") -> str:
    """The full few-shot block to inject into the system prompt ('' if nothing is found)."""
    hits = retrieve_examples(target_etymon, corpus, k, exclude, target_latin_form)
    if not hits:
        return ""
    body = "\n\n".join(format_example(h) for h in hits)
    return ("\n\nVoici des dérivations complètes du jury, d'autres mots, pour montrer la méthode "
            "(mêmes types de changements, dans l'ordre, avec la forme entière après chacun). "
            "Imite cette méthode — ne recopie pas ces mots :\n\n" + body)


# ---------- CLI ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("etymon")
    ap.add_argument("--corpus", default=str(ROOT / "data/dataset/phonetics/dev.json"))
    ap.add_argument("--k", type=int, default=2)
    ap.add_argument("--exclude-split", default=None, help="exclude every etymon of this split")
    args = ap.parse_args()
    corpus = load_corpus(args.corpus)
    exclude = load_exclude(args.exclude_split) if args.exclude_split else set()
    hits = retrieve_examples(args.etymon, corpus, args.k, exclude)
    if not hits:
        print("no examples found")
        return
    for h in hits:
        print(f"--- score {h['score']} ---")
        print(format_example(h))
        print()


if __name__ == "__main__":
    main()