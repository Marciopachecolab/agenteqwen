from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from pact_panphon_agent import OllamaConfig, PactPanPhonAgent, normalize_nfc
from evaluate_suite_v2 import WORD_EVALUATORS, evaluate_results

DEFAULT_SUITE_V2: List[Dict[str, str]] = [
    {"block": "A_dev", "latin": "[bonitáte]", "target": "bonté", "focus": "syncope_pret vs sonorisation"},
    {"block": "A_dev", "latin": "[púṅnos]", "target": "poings", "focus": "palatal_nasal + nasal_oi"},
    {"block": "A_dev", "latin": "[kálĭdu]", "target": "chaud", "focus": "early_syncope + l_vocalization"},
    {"block": "A_dev", "latin": "[rége]", "target": "roi", "focus": "false_palatalization + oi_coalescence"},
    {"block": "B_bench", "latin": "[kabállum]", "target": "cheval", "focus": "k+a_palatalization + b>v"},
    {"block": "B_bench", "latin": "[wī́tam]", "target": "vie", "focus": "full_dental_lenition_chain_t>d>ð>Ø"},
    {"block": "B_bench", "latin": "[pĕ́dem]", "target": "pied", "focus": "open_tonic_diphthongization_ie"},
    {"block": "B_bench", "latin": "[fĕ́rrum]", "target": "fer", "focus": "checked_syllable_blocks_diphthong"},
    {"block": "C_sC", "latin": "[blastemáre]", "target": "blâmer", "focus": "stage1_s_loss_before_nasal"},
    {"block": "C_sC", "latin": "[tĕ́stam]", "target": "tête", "focus": "stage2_s_loss_before_voiceless_stop"},
    {"block": "C_sC", "latin": "[spū́sam]", "target": "épouse", "focus": "prothesis_without_comp_lengthening"},
    {"block": "C_sC", "latin": "[másle]", "target": "mâle", "focus": "sl_cluster_blocks_epenthesis"},
    {"block": "D_palat", "latin": "[kḗram]", "target": "cire", "focus": "1st_palatalization_k+e"},
    {"block": "D_palat", "latin": "[gámbam]", "target": "jambe", "focus": "2nd_palatalization_g+a"},
    {"block": "D_palat", "latin": "[kárum]", "target": "cher", "focus": "bartsch_open_syllable"},
    {"block": "D_palat", "latin": "[kárrum]", "target": "char", "focus": "bartsch_blocked_closed_syllable"},
    {"block": "E_agreg", "latin": "[laksáre]", "target": "laisser", "focus": "ks>ys + bartsch + ai_coalescence"},
    {"block": "E_agreg", "latin": "[lḗgem]", "target": "loi", "focus": "agreg_2023_g+e_coalescence"},
    {"block": "E_agreg", "latin": "[sapiátis]", "target": "sachez", "focus": "labial+yod + bartsch + yod_absorption"},
    {"block": "E_agreg", "latin": "[komměátŭm]", "target": "congé", "focus": "m+y>ndž + bartsch + nasal"},
    {"block": "F_edge", "latin": "[púṅktŭm]", "target": "point", "focus": "velar_nasal_ṅ + kt>yt"},
    {"block": "F_edge", "latin": "[matū́rum]", "target": "mûr", "focus": "regular_hiatus_vs_savant_mature"},
]


def format_rate(value: Optional[float]) -> str:
    return f"{value * 100:.1f}%" if value is not None else "inconclusiva"


def load_suite(
    suite_path: Optional[Path] = None,
    block_filter: Optional[str] = None,
    limit: Optional[int] = None,
) -> List[Dict[str, str]]:
    if suite_path is not None:
        with suite_path.open("r", encoding="utf-8") as f:
            items = json.load(f)
        if isinstance(items, dict):
            items = items.get("words")
        if not isinstance(items, list):
            raise ValueError("Suíte deve ser uma lista ou objeto contendo a lista 'words'.")
    else:
        items = DEFAULT_SUITE_V2
    if block_filter:
        items = [it for it in items if it.get("block") == block_filter]
    if limit is not None and limit > 0:
        items = items[:limit]
    if not items:
        raise ValueError("Nenhuma palavra selecionada para execução.")
    reserved = [it["target"] for it in items if "reservado" in it.get("block", "").lower()
                or "reserved" in it.get("partition", "").lower()
                or it.get("target", "").casefold() in {"maison", "engin"}]
    if reserved:
        raise ValueError(f"Casos reservados bloqueados: {', '.join(reserved)}")
    missing = [it["latin"] for it in items if normalize_nfc(it["latin"]) not in WORD_EVALUATORS]
    if missing:
        raise ValueError(f"Sem avaliador filológico integrado: {', '.join(missing)}")
    for it in items:
        if normalize_nfc(it["latin"]) == normalize_nfc("[lḗgem]") and any(
            normalize_nfc(f) == normalize_nfc("[Rwá]") for f in it.get("target_bourciez", [])
        ):
            raise ValueError("Gabarito de loi contém [Rwá], forma associada a roi; revisão necessária.")
    return items


def _save_atomic_json(path: Path, data: object) -> None:
    tmp_path = path.with_suffix(path.suffix + ".tmp")
    with tmp_path.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    tmp_path.replace(path)


def run_suite_v2(
    model_name: str = "qwen3:8b",
    auditor_model: Optional[str] = None,
    runs_per_word: int = 3,
    enable_thinking: bool = False,
    use_auditor: bool = True,
    max_turns: int = 28,
    suite_path: Optional[Path] = None,
    output_results_path: Path = Path("pact_panphon_suite_v2_results.json"),
    output_eval_path: Path = Path("evaluation_report_v2.json"),
    block_filter: Optional[str] = None,
    limit: Optional[int] = None,
    resume: bool = False,
) -> Dict[str, object]:
    items = load_suite(suite_path=suite_path, block_filter=block_filter, limit=limit)
    if resume:
        raise ValueError("Retomada não disponível no executor legado: não verifica identidade da configuração.")
    if output_results_path.exists() or output_eval_path.exists():
        raise FileExistsError("Arquivos de resultado já existem; escolha outros nomes para preservá-los.")
    cfg = OllamaConfig(
        model=model_name,
        auditor_model=auditor_model,
        temperature=0.2,
        num_ctx=4096,
        enable_thinking=enable_thinking,
    )
    agent = PactPanPhonAgent(cfg=cfg, max_turns=max_turns, use_auditor=use_auditor)

    # Indexação por (latin, run_id) evita duplicatas ao re-executar corridas com erro ou não submetidas
    records_by_key: Dict[Tuple[str, int], Dict[str, object]] = {}
    if resume and output_results_path.exists():
        with output_results_path.open("r", encoding="utf-8") as f:
            for rec in json.load(f):
                key = (normalize_nfc(str(rec.get("latin", ""))), int(rec.get("run_id", 1)))
                records_by_key[key] = rec

    for item in items:
        latin = normalize_nfc(item["latin"])
        target = item["target"]
        for run_id in range(1, runs_per_word + 1):
            key = (latin, run_id)
            prev_rec = records_by_key.get(key)
            # Só pula na retomada se não houve erro E a derivação foi efetivamente submetida
            if resume and prev_rec is not None and not prev_rec.get("error") and bool(prev_rec.get("submitted", False)):
                print(f"[SKIP] {latin} (run={run_id}) já submetido com sucesso.")
                continue

            try:
                res = agent.run(latin, target_hint=target)
                record: Dict[str, object] = {
                    "block": item["block"],
                    "latin": latin,
                    "target": target,
                    "focus": item.get("focus", ""),
                    "model": model_name,
                    "run_id": run_id,
                    "submitted": res.submitted,
                    "turns_used": res.turns_used,
                    "final_century": res.final_century,
                    "final_form": res.final_form,
                    "prompt_tokens": res.total_prompt_tokens,
                    "completion_tokens": res.total_completion_tokens,
                    "invalid_branches": res.invalid_branches,
                    "trace": [asdict(s) for s in res.trace],
                }
                print(
                    f"[{item['block']}] {latin} -> {target} | "
                    f"run={run_id} ok={res.submitted} turns={res.turns_used} out={res.final_form}"
                )
            except Exception as exc:
                record = {
                    "block": item["block"],
                    "latin": latin,
                    "target": target,
                    "focus": item.get("focus", ""),
                    "model": model_name,
                    "run_id": run_id,
                    "submitted": False,
                    "turns_used": 0,
                    "final_century": "ERROR",
                    "final_form": "",
                    "prompt_tokens": 0,
                    "completion_tokens": 0,
                    "invalid_branches": [],
                    "trace": [],
                    "error": str(exc),
                }
                print(f"[ERROR] [{item['block']}] {latin} (run={run_id}): {exc}")

            # Sobrescreve registro anterior (em caso de erro ou não submetido) sem duplicar
            records_by_key[key] = record
            _save_atomic_json(output_results_path, list(records_by_key.values()))

    report = evaluate_results(output_results_path, output_eval_path, suite_path=suite_path)
    dev_s = report["stratified"]["dev_subset"]
    hib_s = report["stratified"]["prior_hibrido_subset"]
    held_s = report["stratified"]["proveniencia_nao_certificada_subset"]
    print(
        f"\nResumo Global: corridas={report['total_runs']} ({report['distinct_words']} palavras distintas) | "
        f"submetidas={report['submitted_rate']*100:.1f}% | estrutura={report['structural_ok_rate']*100:.1f}% | "
        f"forma_final={report['final_form_match_rate']*100:.1f}% | aprovacao_completa={format_rate(report['completed_word_pass_rate'])}"
    )
    print(
        f"  - dev ({dev_s['distinct_words']} palavras, {dev_s['runs']} corridas): "
        f"forma_final={dev_s['final_form_match_rate']*100:.1f}% | aprovacao={format_rate(dev_s['completed_word_pass_rate'])}"
    )
    print(
        f"  - prior_hibrido ({hib_s['distinct_words']} palavras, {hib_s['runs']} corridas): "
        f"forma_final={hib_s['final_form_match_rate']*100:.1f}% | aprovacao={format_rate(hib_s['completed_word_pass_rate'])}"
    )
    print(
        f"  - proveniência não certificada ({held_s['distinct_words']} palavras, {held_s['runs']} corridas): "
        f"forma_final={held_s['final_form_match_rate']*100:.1f}% | aprovacao={format_rate(held_s['completed_word_pass_rate'])}"
    )
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Executor integrado da Suite V2/V3 (PACT + PanPhon + Ollama).")
    parser.add_argument("--model", default="qwen3:8b", help="Modelo no Ollama (ex.: qwen3:8b em Q4 padrão ou qwen3:8b-q8_0)")
    parser.add_argument("--auditor-model", default=None, help="Modelo opcional distinto para o Auditor Binário")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--thinking", action="store_true")
    parser.add_argument("--no-auditor", action="store_true")
    parser.add_argument("--max-turns", type=int, default=28)
    parser.add_argument("--suite-json", type=Path, default=None)
    parser.add_argument("--out-results", type=Path, default=Path("pact_panphon_suite_v2_results.json"))
    parser.add_argument("--out-eval", type=Path, default=Path("evaluation_report_v2.json"))
    parser.add_argument("--block", default=None, help="Filtrar bloco (ex.: A_dev, B_bench, C_sC)")
    parser.add_argument("--limit", type=int, default=None, help="Limitar quantidade de palavras para piloto rápido")
    parser.add_argument("--resume", action="store_true", help="Retomar pulando apenas corridas já submetidas sem erro")
    args = parser.parse_args()

    run_suite_v2(
        model_name=args.model,
        auditor_model=args.auditor_model,
        runs_per_word=args.runs,
        enable_thinking=args.thinking,
        use_auditor=not args.no_auditor,
        max_turns=args.max_turns,
        suite_path=args.suite_json,
        output_results_path=args.out_results,
        output_eval_path=args.out_eval,
        block_filter=args.block,
        limit=args.limit,
        resume=args.resume,
    )
