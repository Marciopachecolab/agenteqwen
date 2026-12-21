"""Web interface for the project: results, agent traces, and one word run live.

    python -m src.app            then open http://127.0.0.1:7860

Derive a word   the main tab: write the exam question (cantare > chanter), choose a system,
                and get the derivation, next to the jury's answer when the word is in the dataset.
                Systems: the rules (no model, always available), Qwen 27B (needs GROQ_API_KEY),
                Qwen 14B and 8B (need KAGGLE_BASE_URL: the Kaggle tunnel or an Ollama server).
Experiments     the comparison table and the report of any run (Results), and everything one
                run did on one word (Trace: model calls, reasoning, tools, tokens), read from
                runs/, so they work without any model.
"""

import html
import inspect
import json
import os
from pathlib import Path

import gradio as gr

from .convert import convert_prediction
from .evaluation import RUN_COLUMNS, load_runs, mean_and_range, run_number, score_entry
from .prompts import build_messages
from .providers import PROVIDERS
from .run import AGENTS, OUTPUTS, ROOT, RUNS
from .schema import OUTPUT_SCHEMA

CONFIGS = ROOT / "configs"
DATA = ROOT / "data/dataset/phonetics"
SPLITS = ("dev", "test")

esc = html.escape


# ---------- reading runs/ ----------

def run_folders(split: str) -> dict:
    """{label: folder} for every config with at least one evaluated run on this split,
    grouped by model then baselines / simple runs / agents, as in src.compare."""
    found = []
    for rank, group in enumerate(OUTPUTS):
        for folder in (RUNS / group).glob("*/"):
            if list(folder.glob(f"{split}_evaluation*.json")):
                label = f"{folder.name} (baseline)" if group == "baselines" else folder.name
                found.append(((folder.name.split("_")[0], rank, folder.name), label, folder))
    return {label: folder for _, label, folder in sorted(found)}


def run_numbers(folder: Path, split: str) -> list:
    return sorted(run_number(f) for f in folder.glob(f"{split}_evaluation*.json"))


def suffix(n: int) -> str:
    return "" if n == 1 else f"_run{n}"


def read_json(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def read_responses(folder: Path, split: str, n: int) -> dict:
    path = folder / f"{split}_responses{suffix(n)}.jsonl"
    if not path.exists():
        return {}
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rec = json.loads(line)
            out[rec["id"]] = rec  # a word answered again replaces the earlier line
    return out


def gold_entries() -> dict:
    out = {}
    for split in SPLITS:
        for e in read_json(DATA / f"{split}.json") or []:
            out[e["id"]] = {**e, "split": split}
    return out


# ---------- HTML pieces ----------

def table(head: list, rows: list, cls: str = "") -> str:
    th = "".join(f"<th>{h}</th>" for h in head)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>'


def fold(summary: str, text: str) -> str:
    return f"<details><summary>{summary}</summary><pre>{esc(text)}</pre></details>"


def pretty(x, limit: int = 4000) -> str:
    text = x if isinstance(x, str) else json.dumps(x, ensure_ascii=False, indent=1)
    return text if len(text) <= limit else text[:limit] + f"\n… ({len(text) - limit} more characters)"


def comparison_html(split: str) -> str:
    rows = []
    for label, folder in run_folders(split).items():
        runs = load_runs(folder, split)
        rows.append([esc(label), len(runs)] + [mean_and_range(runs, k, f) for _, k, f in RUN_COLUMNS])
    if not rows:
        return f"<p>No run evaluated on {split} yet.</p>"
    return (table(["config", "runs"] + [c[0] for c in RUN_COLUMNS], rows, "results")
            + "<p class='note'>Average over the runs, lowest and highest run in brackets. "
              "Recall: share of the jury's steps found; precision: share of the model's steps that are right "
              "(exact forms). Order needs at least two steps found in a word.</p>")


def derivation_html(entry: dict) -> str:
    """The jury's steps next to the model's, from one entry of <split>_evaluation.json."""
    t = entry["transformations"]
    by_gold = {s["gold_step"]: s for s in t["steps"] if s["status"] in ("exact", "near")}
    latin_ok = not entry["etymon"]["tags"]
    rows = [["0", esc(entry["latin_form"]["jury"]), esc(entry["latin_form"]["model"]),
             "right" if latin_ok else "wrong: " + esc(", ".join(entry["etymon"]["tags"]))]]
    for j, form in enumerate(entry["jury_steps"], 1):
        s = by_gold.get(j)
        if s is None:
            rows.append([str(j), esc(form), "", "<span class='miss'>not found</span>"])
        else:
            mark = "found" if s["status"] == "exact" else "close"
            rows.append([str(j), esc(form), f"{esc(s['form'])} <span class='dim'>(step {s['step']})</span>",
                         mark + (f" <span class='dim'>{esc(', '.join(s['tags']))}</span>" if s["tags"] else "")])
    out = table(["", "jury", "model", ""], rows, "derivation")
    other = [s for s in t["steps"] if s["status"] in ("wrong", "extra")]
    if other:
        out += "<h4>Model steps that match no jury step</h4>" + table(
            ["step", "form", "closest jury step", "errors"],
            [[s["step"], esc(s["form"]), esc(f"{s['gold_step']}: {s['gold_form']}" if s["gold_step"] else "–"),
              esc(", ".join(s["tags"]))] for s in other], "derivation")
    return out


def prediction_html(pred: dict) -> str:
    """A model answer alone (no jury to compare with)."""
    rows = [["0", esc(pred.get("latin_form", "")), "", esc(pred.get("accent_justification", ""))]]
    rows += [[s.get("step", i + 1), esc(s.get("form", "")), esc(s.get("date", "")), esc(s.get("explanation", ""))]
             for i, s in enumerate(pred.get("steps", []))]
    return table(["", "form", "date", "explanation"], rows, "derivation") + \
        f"<p>Final form: {esc(pred.get('final_form', ''))}</p>"


def trace_html(rec: dict) -> str:
    """Every model call of one word. Works for the ReAct agent (turn / tool_calls / results)
    and for the stepwise version (node / input / check)."""
    usage = rec.get("usage") or {}
    head = [f"<b>{esc(rec['input']['etymon'])} &gt; {esc(rec['input']['french'])}</b>",
            f"model {esc(str(rec.get('model', '')))}",
            f"finish: {esc(str(rec.get('finish') or 'error: ' + str(rec.get('error'))))}",
            f"{rec.get('turns', len(rec.get('trace') or []))} model calls",
            f"{usage.get('prompt_tokens', '?')} tokens in, {usage.get('completion_tokens', '?')} out"]
    out = ["<p class='meta'>" + " &middot; ".join(head) + "</p>"]
    trace = rec.get("trace") or []
    if not trace:  # a simple run: one call, its reasoning and answer
        if rec.get("reasoning"):
            out.append(fold(f"reasoning ({len(rec['reasoning'])} characters)", rec["reasoning"]))
        if rec.get("content"):
            out.append(fold("answer", pretty(rec["content"])))
        return "".join(out)
    for i, t in enumerate(trace, 1):
        name = t.get("node") or f"turn {t.get('turn', i)}"
        flags = " (only submit_answer allowed)" if t.get("forced_submit") else ""
        out.append(f"<h4>{i}. {esc(str(name))}{flags}</h4>")
        if t.get("input"):
            out.append(fold("question sent", pretty(t["input"])))
        elif t.get("user"):
            out.append(fold("question sent", pretty(t["user"])))
        if t.get("reasoning"):
            out.append(fold(f"reasoning ({len(t['reasoning'])} characters)", t["reasoning"]))
        if t.get("content"):
            out.append(fold("text answer", pretty(t["content"])))
        results = {r["id"]: r["output"] for r in t.get("results") or []}
        calls = t.get("tool_calls") or []
        if calls:
            rows = []
            for c in calls:
                try:
                    args = json.loads(c.get("arguments") or "{}")
                except json.JSONDecodeError:
                    args = c.get("arguments")
                res = results.get(c.get("id"))
                rows.append([f"<code>{esc(c.get('name', ''))}</code>",
                             f"<pre>{esc(pretty(args, 600))}</pre>",
                             fold("result", pretty(res)) if res is not None else "<span class='dim'>–</span>"])
            out.append(table(["tool", "arguments", ""], rows, "calls"))
        if t.get("applied"):
            out.append(f"<p>rules applied: {esc(', '.join(t['applied']))}</p>")
        if t.get("check"):
            ok = t["check"].get("ok")
            out.append(fold(f"check_step: {'accepted' if ok else 'rejected'}", pretty(t["check"])))
    return "".join(out)


# ---------- tab callbacks ----------

def choose_config(split: str, label: str):
    folder = run_folders(split).get(label)
    runs = run_numbers(folder, split) if folder else []
    return gr.update(choices=[str(n) for n in runs], value=str(runs[0]) if runs else None)


def show_report(split: str, label: str, run: str) -> str:
    folder = run_folders(split).get(label)
    if not folder or not run:
        return ""
    path = folder / f"{split}_report{suffix(int(run))}.md"
    return path.read_text(encoding="utf-8") if path.exists() else f"No report at {path}"


def choose_run_words(split: str, label: str, run: str):
    folder = run_folders(split).get(label)
    if not folder or not run:
        return gr.update(choices=[], value=None)
    recs = read_responses(folder, split, int(run))
    words = [(f"{r['input']['etymon']} > {r['input']['french']}", i) for i, r in recs.items()]
    return gr.update(choices=words, value=words[0][1] if words else None)


def show_trace(split: str, label: str, run: str, word: str) -> str:
    folder = run_folders(split).get(label)
    if not folder or not run or not word:
        return ""
    n = int(run)
    rec = read_responses(folder, split, n).get(word)
    if rec is None:
        return "<p>No answer saved for this word.</p>"
    evaluation = read_json(folder / f"{split}_evaluation{suffix(n)}.json") or {}
    entry = next((e for e in evaluation.get("entries", []) if e["id"] == word), None)
    about = ""  # the tab shows what the run is above the trace
    if entry:
        part = "<h3>Derivation</h3>" + derivation_html(entry)
    elif rec.get("prediction"):
        part = "<h3>Answer (not evaluated)</h3>" + prediction_html(rec["prediction"])
    else:
        part = f"<p>No answer: {esc(str(rec.get('error')))}</p>"
    return about + part + "<h3>Trace</h3>" + trace_html(rec)


def config_files() -> list:
    return sorted(p.stem for p in CONFIGS.glob("*.json"))


def solve_word(config: dict, etymon: str, french: str) -> dict:
    """One attempt at one word with one config (same dispatch as run.py's answer_word)."""
    prov = dict(PROVIDERS[config["provider"]])
    model = config.get("model", prov["model"])
    extra = config.get("extra", prov["extra"])
    sleep = config.get("sleep", prov["sleep"])
    if prov.get("base_url_env"):
        prov["base_url"] = os.environ.get(prov["base_url_env"], "")
        if not prov["base_url"]:
            raise RuntimeError(f"set {prov['base_url_env']} in .env first")
    api_key = os.environ.get(prov["api_key_env"])
    messages = build_messages(config.get("prompt", "v1"), etymon, french, "")
    rec = {"id": "", "model": model, "input": {"etymon": etymon, "french": french}}
    kind = config.get("agent")
    if kind in ("stepwise", "rules"):
        if kind == "rules":
            from .rule_engine import solve
        else:
            from .agent_steps import solve
        rec.update(solve(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                         word=f"{etymon} > {french}", turn_sleep=config.get("turn_sleep", sleep)))
    elif kind:
        from .agent import solve
        rec.update(solve(messages, model, prov["base_url"], api_key, prov["stream"], extra,
                         config.get("max_turns", 15), config.get("turn_sleep", sleep),
                         tool_names=config.get("tools"), context=config.get("context", "full")))
    else:
        from .client import call
        res = call(model, prov["base_url"], messages, OUTPUT_SCHEMA, api_key, stream=prov["stream"], extra=extra)
        rec.update(res, prediction=json.loads(res["content"]))
    return rec


# ---------- the main tab: derive a word ----------

# The systems a user can choose, best first. Each is one config of configs/ (the best of its
# family on dev), and needs what "needs" says to run.
SYSTEMS = [
    ("Rules, no model", "rules_baseline", None,
     "the sound changes of the rule table, applied by code"),
    ("Qwen 27B", "qwen27b_ipa-conversion", "GROQ_API_KEY",
     "one call to the model on Groq, IPA converted to Bourciez"),
    ("Qwen 14B", "qwen14b_agent-latin", "KAGGLE_BASE_URL",
     "agent with the latin_form tool, on your Kaggle or Ollama server"),
    ("Qwen 8B", "qwen8b_agent-latin", "KAGGLE_BASE_URL",
     "agent with the latin_form tool, on your Kaggle or Ollama server"),
]


def dev_scores(config_name: str) -> str:
    """'4/8 final forms, recall 0.47' from the config's runs on dev, if there are any."""
    path = CONFIGS / f"{config_name}.json"
    if not path.exists():
        return ""
    config = json.loads(path.read_text(encoding="utf-8"))
    folder = RUNS / config.get("output", "") / config["name"]
    runs = load_runs(folder, "dev") if folder.exists() else []
    if not runs:
        return ""
    n = runs[0]["entries_scored"]
    final = sum(r["final_form_correct"] for r in runs) / len(runs)
    recall = [r["exact_recall"] for r in runs if r["exact_recall"] is not None]
    return (f"on the development set: {final:.1f}/{n} final forms right, "
            f"{sum(recall) / len(recall):.0%} of the jury's steps found" if recall else "")


def system_status(label: str) -> tuple:
    """(available, what is missing) for one system."""
    name, config, need, _ = next(x for x in SYSTEMS if x[0] == label)
    if not (CONFIGS / f"{config}.json").exists():
        return False, f"configs/{config}.json is missing"
    if need and not os.environ.get(need):
        return False, f"set {need} in .env" + (" (the address of your Kaggle tunnel or Ollama server)"
                                               if need == "KAGGLE_BASE_URL" else " (a free key from console.groq.com)")
    return True, ""


def system_note(label: str) -> str:
    _, config, _, what = next(x for x in SYSTEMS if x[0] == label)
    ok, missing = system_status(label)
    scores = dev_scores(config)
    return (f"<p class='about'>{esc(what)}." + (f" <span class='dim'>{esc(scores)}.</span>" if scores else "")
            + ("" if ok else f"<br><span class='miss'>Not available here: {esc(missing)}.</span>") + "</p>")


def system_choices() -> list:
    return [x[0] for x in SYSTEMS]


def parse_question(text: str) -> tuple:
    """'cantare > chanter' -> ('cantare', 'chanter'); 'cantare' -> ('cantare', '')"""
    parts = [p.strip() for p in (text or "").replace("→", ">").split(">")]
    return (parts[0], parts[1] if len(parts) > 1 else "")


def answer_html(pred: dict) -> str:
    """A model's answer laid out like a written answer: Latin form, steps, final form."""
    out = [f"<p class='latin'><span class='lbl'>Latin form</span> {esc(pred.get('latin_form', ''))}"
           + (f" <span class='dim'>— {esc(pred['accent_justification'])}</span>"
              if pred.get("accent_justification") else "") + "</p>"]
    rows = [[esc(s.get("date", "")), f"<span class='form'>{esc(s.get('form', ''))}</span>", esc(s.get("explanation", ""))]
            for s in pred.get("steps", [])]
    out.append(table(["date", "form", "change"], rows, "answer"))
    out.append(f"<p class='final'><span class='lbl'>Modern French</span> "
               f"<span class='form'>{esc(pred.get('final_form', ''))}</span></p>")
    return "".join(out)


def derive_word(question: str, label: str):
    etymon, french = parse_question(question)
    if not etymon:
        yield "<p>Write the word as in the exam question, e.g. <i>cantare &gt; chanter</i>.</p>"
        return
    ok, missing = system_status(label)
    if not ok:
        yield f"<p class='miss'>{esc(label)} is not available here: {esc(missing)}. The rules need nothing.</p>"
        return
    _, config_name, _, _ = next(x for x in SYSTEMS if x[0] == label)
    config = json.loads((CONFIGS / f"{config_name}.json").read_text(encoding="utf-8"))
    if config.get("agent") != "rules" and not french:
        yield ("<p>The models need the French form too, as in the exam question: "
               "<i>cantare &gt; chanter</i>.</p>")
        return
    if config.get("agent") != "rules":
        yield f"<p class='dim'>{esc(label)} is working on {esc(etymon)}… (from one to several minutes)</p>"
    try:
        rec = solve_word(config, etymon, french or etymon)
    except Exception as ex:  # unknown word, network, provider
        yield f"<p class='miss'>Failed: {esc(type(ex).__name__)}: {esc(str(ex)[:500])}</p>"
        return
    pred = rec.get("prediction")
    if not pred:
        yield "<p class='miss'>No answer.</p>" + fold("what happened", pretty(rec.get("trace") or rec.get("error")))
        return
    if config.get("convert_ipa"):
        pred = convert_prediction(pred)
    out = [f"<h3>{esc(etymon)}" + (f" &gt; {esc(french)}" if french else "") + "</h3>", answer_html(pred)]
    gold = next((g for g in gold_entries().values() if g["etymon"].lower() == etymon.lower()), None)
    if gold:
        out.append(f"<h3>Compared with the jury's answer ({gold['id'][:4]} exam)</h3>"
                   + derivation_html(score_entry({"id": gold["id"], **pred}, gold)))
    if rec.get("trace") and config.get("agent") not in (None, "rules"):
        out.append("<h3>How the model worked</h3>" + trace_html({**rec, "input": {"etymon": etymon, "french": french}}))
    yield "".join(out)


# ---------- page ----------

CSS = """
:root, .gradio-container { --radius: 0; }
* { border-radius: 0 !important; box-shadow: none !important; }
body, .gradio-container, .gradio-container * {
    font-family: "Charis SIL", "Gentium Plus", "Doulos SIL", Georgia, serif !important; }
.gradio-container { max-width: 1100px !important; width: 100% !important; margin: 0 auto !important; color: #111; }
code, pre, .gradio-container pre, .gradio-container code {
    font-family: "DejaVu Sans Mono", Consolas, monospace !important; font-size: 12.5px; }
h1 { font-weight: normal; font-size: 28px; margin: 18px 0 0; color: #7a1712; }
.kicker { font-variant: small-caps; letter-spacing: 0.04em; color: #7a1712; margin: 2px 0 8px; }
.about { margin: 4px 0 0; }
.sub { color: #555; margin: 0 0 14px; }
h3 { font-weight: normal; font-size: 18px; border-bottom: 1px solid #7a1712; color: #7a1712; padding-bottom: 2px; margin-top: 22px; }
h4 { font-weight: bold; font-size: 14px; margin: 16px 0 4px; }
table { border-collapse: collapse; width: 100%; margin: 6px 0 4px; font-size: 14px; }
thead th { border-top: 2px solid #111; border-bottom: 1px solid #111; text-align: left;
           font-weight: bold; padding: 4px 8px; background: none !important; }
tbody td { padding: 3px 8px; vertical-align: top; border: none; background: none !important; }
tbody tr:last-child td { border-bottom: 2px solid #111; }
tbody tr:nth-child(even), tbody tr:nth-child(odd) { background: none !important; }
table.calls td pre { margin: 0; white-space: pre-wrap; }
details { margin: 2px 0; }
summary { cursor: pointer; color: #333; text-decoration: underline; text-decoration-color: #999; }
details pre { white-space: pre-wrap; background: #f6f6f3; border-left: 2px solid #999; padding: 6px 10px;
              max-height: 420px; overflow: auto; }
.meta { color: #333; }
.note, .dim { color: #666; font-size: 13px; }
.miss { color: #7a1712; }
button { border: 1px solid #111 !important; background: #fff !important; color: #111 !important;
         font-weight: normal !important; }
button:hover { background: #111 !important; color: #fff !important; }
.tab-nav button, [role="tab"] { border: none !important; border-bottom: 2px solid transparent !important; }
[role="tab"][aria-selected="true"] { border-bottom: 2px solid #111 !important; }
.block, .form, .panel, fieldset { border: none !important; background: none !important; }
input[type=text], textarea { border: 1px solid #999 !important; background: #fff !important; padding: 4px 6px !important; }
footer { display: none !important; }
.latin, .final { font-size: 17px; margin: 10px 0; }
.lbl { font-variant: small-caps; letter-spacing: 0.04em; color: #7a1712; margin-right: 8px; }
.form { font-size: 16px; }
table.answer td:first-child { white-space: nowrap; color: #555; width: 1%; }
table.answer td:nth-child(2) { white-space: nowrap; width: 1%; padding-right: 18px; }
.gradio-container .gallery, .gradio-container .table-wrap, .gradio-container .examples-holder table {
    border: none !important; }
.gradio-container .examples-holder td, .gradio-container .examples-holder th,
.gradio-container .examples-holder td * { text-align: left !important; justify-content: flex-start !important; }
.gradio-container .examples-holder tr { cursor: pointer; }
.gradio-container .examples-holder tr:hover td { background: #f5efe3 !important; }
.gradio-container, .main, .wrap.main, .contain, gradio-app > div { border: none !important; }
.gradio-container table, .gradio-container th, .gradio-container td {
    border-left: none !important; border-right: none !important; }
.gradio-container td { border-top: none !important; border-bottom: none !important; }
.gradio-container table { border: none !important; }
.gradio-container thead th { border-top: 2px solid #111 !important; border-bottom: 1px solid #111 !important; }
.gradio-container tbody tr:last-child td { border-bottom: 2px solid #111 !important; }
.gradio-container tr { border: none !important; }
.gradio-container .wrap { border: none !important; }
.gradio-container .wrap-inner { border: 1px solid #999 !important; background: #fff !important; padding: 0 4px !important; }
[role="tab"]:hover, [role="tab"] { background: none !important; color: #111 !important; }
.gradio-container label, .gradio-container label span { background: none !important; color: #444; }
.gradio-container input[type=radio] { accent-color: #111; }
[role="tab"] { font-variant: small-caps; letter-spacing: 0.04em; font-size: 16px !important; }
[role="tab"][aria-selected="true"], .tab-wrapper button.selected { color: #7a1712 !important;
    border-bottom: 2px solid #7a1712 !important; }
thead th { font-variant: small-caps; letter-spacing: 0.03em; }
table.derivation td:nth-child(2), table.derivation th:nth-child(2) { background: #f5efe3 !important; }
.tab-wrapper, .tab-container { border-bottom: 1px solid #ccc !important; }
.tab-container::after, button.selected::after { background: #7a1712 !important; height: 2px !important; }
"""

THEME = gr.themes.Base(radius_size=gr.themes.sizes.radius_none, spacing_size=gr.themes.sizes.spacing_sm,
                       font=[gr.themes.Font(f) for f in ("Charis SIL", "Georgia", "serif")],
                       font_mono=[gr.themes.Font(f) for f in ("DejaVu Sans Mono", "Consolas", "monospace")]).set(
    input_background_fill="#fff", input_border_color="#999", input_border_width="1px",
    checkbox_background_color_selected="#111", checkbox_border_color_selected="#111",
    color_accent="#111", color_accent_soft="#eee", block_background_fill="#fff", background_fill_primary="#fff",
    background_fill_secondary="#fff", border_color_primary="#ccc")


def describe(folder: Path) -> str:
    """One line on what a run is: its "change" (or, for a baseline, its model and prompt)."""
    config = read_json(folder / "config.json") if folder else None
    if not config:
        return ""
    if config.get("change"):
        text = f"{esc(config['change'])} <span class='dim'>(compared with {esc(config.get('based_on', ''))})</span>"
    else:
        text = f"baseline: model {esc(str(config.get('model', '')))}, prompt {esc(str(config.get('prompt', '')))}, one call per word"
    return f"<p class='about'>{text}</p>"


def describe_label(split: str, label: str) -> str:
    return describe(run_folders(split).get(label))


def describe_file(name: str) -> str:
    path = CONFIGS / f"{name}.json"
    if not name or not path.exists():
        return ""
    config = json.loads(path.read_text(encoding="utf-8"))
    kind = ("agent with tools " + ", ".join(config.get("tools") or ["(all)"]) if config.get("agent") is True
            else "no model: the rules of rules.csv applied by code" if config.get("agent") == "rules"
            else f"{config['agent']} workflow" if config.get("agent") else "one call to the model")
    return (f"<p class='about'>{esc(config.get('change') or 'baseline')} "
            f"<span class='dim'>— {esc(kind)}, model {esc(str(config.get('model') or PROVIDERS[config['provider']]['model']))}"
            f" on {esc(config['provider'])}</span></p>")


def best_agent(split: str = "dev") -> str:
    """The agent run with the highest average recall, to open the Trace tab on something."""
    folders = run_folders(split)
    scored = []
    for label, folder in folders.items():
        recalls = [r["exact_recall"] for r in load_runs(folder, split) if r["exact_recall"] is not None]
        if recalls:
            scored.append((folder.parent.relative_to(RUNS).as_posix() in AGENTS, sum(recalls) / len(recalls), label))
    return max(scored)[2] if scored else (next(iter(folders), None))


def first_word(split: str, label: str, run: str):
    folder = run_folders(split).get(label)
    recs = read_responses(folder, split, int(run)) if folder and run else {}
    return next(iter(recs), None)


def example_line() -> str:
    gold = list(gold_entries().values())
    if not gold:
        return ""
    g = gold[0]
    return (f"<p class='sub'>For each Latin word of the exam, the system gives every sound change from the Latin form "
            f"to today's pronunciation, in Bourciez notation, and it is scored against the jury's answer. "
            f"For example, <i>{esc(g['etymon'])} &gt; {esc(g['text_form'])}</i>: "
            f"{esc(g['latin_form'])} &gt; … &gt; {esc(g['final_form'])}.</p>")


def build() -> gr.Blocks:
    # Gradio 6 takes the theme and the CSS in launch(), Gradio 5 in Blocks()
    old = "css" in inspect.signature(gr.Blocks.__init__).parameters
    style = {"theme": THEME, "css": CSS} if old else {}
    labels = list(run_folders("dev"))
    best = best_agent("dev")
    best_runs = [str(n) for n in run_numbers(run_folders("dev")[best], "dev")] if best else []
    best_words = []
    if best:
        recs = read_responses(run_folders("dev")[best], "dev", 1)
        best_words = [(f"{r['input']['etymon']} > {r['input']['french']}", i) for i, r in recs.items()]
    word0 = best_words[0][1] if best_words else None
    examples = [[f"{g['etymon']} > {g['text_form']}"] for g in gold_entries().values()]
    first = system_choices()[0]

    with gr.Blocks(title="Phonétique historique — agrégation", **style) as page:
        gr.HTML("<h1>Phonétique historique : du latin au français</h1>"
                "<p class='kicker'>Agrégation externe de lettres modernes &middot; ancien français, question 2a</p>")
        with gr.Tabs():
            with gr.Tab("Derive a word"):
                gr.HTML("<p class='sub'>Write the word as in the exam question: the Latin etymon and the form "
                        "of the text. You get every sound change from Latin to today's pronunciation, dated, "
                        "in Bourciez notation.</p>")
                with gr.Row():
                    question = gr.Textbox(label="Exam question", placeholder="cantare > chanter", scale=3)
                    system = gr.Radio(system_choices(), value=first, label="System", scale=2)
                note = gr.HTML(system_note(first))
                with gr.Row():
                    go = gr.Button("Derive", scale=0, min_width=140)
                if examples:
                    gr.Examples(examples, [question], label="Words of past exams (click one)")
                result = gr.HTML()
                system.change(system_note, system, note)
                go.click(derive_word, [question, system], result)
                question.submit(derive_word, [question, system], result)

            with gr.Tab("Experiments"):
                gr.HTML("<p class='sub'>The project's runs: every configuration tested, the report of a run, "
                        "and what an agent did on one word.</p>")
                with gr.Tabs():
                    with gr.Tab("Results"):
                        split = gr.Radio(list(SPLITS), value="dev", label="Split")
                        comparison = gr.HTML(comparison_html("dev"))
                        gr.HTML("<h3>Report of one run</h3>")
                        with gr.Row():
                            config = gr.Dropdown(labels, value=best, label="Config")
                            run = gr.Dropdown(best_runs, value=best_runs[0] if best_runs else None, label="Run")
                        about = gr.HTML(describe_label("dev", best) if best else "")
                        report = gr.Markdown(show_report("dev", best, best_runs[0]) if best_runs else "")
                        split.change(comparison_html, split, comparison)
                        split.change(lambda s: gr.update(choices=list(run_folders(s)), value=None), split, config)
                        config.change(choose_config, [split, config], run)
                        config.change(describe_label, [split, config], about)
                        run.change(show_report, [split, config, run], report)

                    with gr.Tab("Trace"):
                        with gr.Row():
                            t_split = gr.Radio(list(SPLITS), value="dev", label="Split")
                            t_config = gr.Dropdown(labels, value=best, label="Config")
                            t_run = gr.Dropdown(best_runs, value=best_runs[0] if best_runs else None, label="Run")
                            t_word = gr.Dropdown(best_words, value=word0, label="Word")
                        t_about = gr.HTML(describe_label("dev", best) if best else "")
                        trace = gr.HTML(show_trace("dev", best, best_runs[0], word0) if word0 else "")
                        t_split.change(lambda s: gr.update(choices=list(run_folders(s)), value=None), t_split, t_config)
                        t_config.change(choose_config, [t_split, t_config], t_run)
                        t_config.change(describe_label, [t_split, t_config], t_about)
                        t_run.change(choose_run_words, [t_split, t_config, t_run], t_word)
                        t_word.change(show_trace, [t_split, t_config, t_run, t_word], trace)
    return page


if __name__ == "__main__":
    page = build()
    if "css" in inspect.signature(gr.Blocks.launch).parameters:
        page.launch(theme=THEME, css=CSS)
    else:
        page.launch()
