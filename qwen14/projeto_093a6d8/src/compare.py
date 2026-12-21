"""Compare every baseline and run on one split: average over their runs, with the range.

    python -m src.compare            (dev)
    python -m src.compare --split test

Prints the table and writes it to runs/comparison_<split>.md, ready for the report.
Rows are grouped by model (the start of the name: qwen27b, qwen8b, gpt5...),
baseline first, then the other runs of that model.
"""

import argparse

from .evaluation import RUN_COLUMNS, load_runs, mean_and_range
from .run import OUTPUTS, RUNS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--split", default="dev")
    args = ap.parse_args()

    rows = []
    for rank, group in enumerate(OUTPUTS):  # baselines, simple_model, react/loop1, react/loop2...
        for folder in (RUNS / group).glob("*/"):
            runs = load_runs(folder, args.split)
            if not runs:
                continue
            name = folder.name
            model = name.split("_")[0]          # qwen27b_ipa-conversion -> qwen27b
            label = f"{name} (baseline)" if group == "baselines" else name
            cells = [mean_and_range(runs, k, f) for _, k, f in RUN_COLUMNS]
            rows.append(((model, rank, name), f"| {label} | {len(runs)} | " + " | ".join(cells) + " |"))

    lines = ["| config | runs | " + " | ".join(c[0] for c in RUN_COLUMNS) + " |",
             "|---" * (len(RUN_COLUMNS) + 2) + "|"]
    lines += [row for _, row in sorted(rows)]
    table = "\n".join(lines) + "\n"
    print(table)
    path = RUNS / f"comparison_{args.split}.md"
    path.write_text(f"# All configs on {args.split} (average over runs, min–max in brackets)\n\n" + table,
                    encoding="utf-8")
    print(f"-> {path}")


if __name__ == "__main__":
    main()