"""Emit LaTeX table bodies for the paper directly from saved experiment artifacts.

Usage (from D:\\final_year_project):  python paper_submission\\make_tables.py
Writes paper_submission\\generated\\*.tex ; nothing is typed in by hand.
"""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "generated"
OUT.mkdir(exist_ok=True)
RES = ROOT / "results_improvement"
SWEEP = RES / "phase1_centralized_seed_sweep_v1_manual" / "generic_spam" / "full"
ABL = pd.read_csv(RES / "phase2_feature_ablation_v1" / "mean_sample_std.csv")
SEEDS = (42, 43, 44, 45, 46)


def emit(lines):
    return "\n".join(line.rstrip().removesuffix("\\\\").rstrip() + (" \\\\" if i < len(lines) - 1 else "") for i, line in enumerate(lines)) + "\n"


def pct(mean, sd=None):
    return f"{100 * mean:.2f}" if sd is None else f"{100 * mean:.2f} $\\pm$ {100 * sd:.2f}"


def baselines():
    df = pd.read_csv(SWEEP / "seed_sweep_metrics.csv")
    rows = [("Accuracy", "accuracy"), ("Macro precision", "macro_precision"), ("Macro recall", "macro_recall"),
            ("Macro F1", "macro_f1"), ("ROC-AUC", "roc_auc"), ("PR-AUC", "pr_auc"),
            ("Spam precision", "generic_spam_precision"), ("Spam recall", "generic_spam_recall"),
            ("Spam F1", "generic_spam_f1"), ("False-positive rate", "false_positive_rate")]
    lines = []
    for label, col in rows:
        cells = []
        for model in ("logistic_regression", "random_forest"):
            s = df[df.model == model][col]
            assert len(s) == 5
            cells.append(pct(s.mean(), s.std(ddof=1)))
        lines.append(f"{label} & {cells[0]} & {cells[1]} \\\\")
    (OUT / "tab_baselines.tex").write_text(emit(lines), encoding="utf-8")


def confusion():
    lines = []
    for model, name in (("logistic_regression", "LR"), ("random_forest", "RF")):
        seen = {}
        for seed in SEEDS:
            d = json.loads((SWEEP / f"seed_{seed}" / "baseline_evaluation.json").read_text(encoding="utf-8"))
            cm = d["models"][model]["confusion_matrix"]
            (tn, fp), (fn, tp) = cm
            seen.setdefault((tn, fp, fn, tp), []).append(seed)
        for (tn, fp, fn, tp), seeds in seen.items():
            tag = str(seeds[0]) if len(seeds) == 1 else f"{seeds[0]}--{seeds[-1]} (identical)"
            lines.append(f"{name} & {tag} & {tn:,} & {fp:,} & {fn:,} & {tp:,} \\\\".replace(",", "{,}"))
    (OUT / "tab_confusion.tex").write_text(emit(lines), encoding="utf-8")


CFG = [("text_only", "Text-only"), ("numeric_binary_only", "Numeric/binary-only"), ("full_combined", "Full combined")]
MOD = [("logistic_regression", "LR"), ("random_forest", "RF")]


def ablation():
    lines = []
    for cfg, cname in CFG:
        for model, mname in MOD:
            r = ABL[(ABL.feature_configuration == cfg) & (ABL.model == model)].iloc[0]
            g = lambda m: pct(r[f"test_{m}_mean"], r[f"test_{m}_sample_std"])
            lines.append(f"{cname} & {mname} & {int(r.feature_count)} & {g('accuracy')} & {g('macro_f1')} & "
                         f"{g('generic_spam_f1')} & {g('generic_spam_recall')} & {g('roc_auc')} & {g('pr_auc')} \\\\")
    (OUT / "tab_ablation.tex").write_text(emit(lines), encoding="utf-8")


def gap():
    lines = []
    for cfg, cname in CFG:
        for model, mname in MOD:
            r = ABL[(ABL.feature_configuration == cfg) & (ABL.model == model)].iloc[0]
            v, t = r["validation_macro_f1_mean"], r["test_macro_f1_mean"]
            sel = " (selected)" if bool(r["selected_by_validation"]) else ""
            lines.append(f"{cname} & {mname}{sel} & {pct(v)} & {pct(t)} & {100 * (v - t):.2f} \\\\")
    (OUT / "tab_gap.tex").write_text(emit(lines), encoding="utf-8")


if __name__ == "__main__":
    baselines(); confusion(); ablation(); gap()
    for f in sorted(OUT.glob("*.tex")):
        print("==", f.name); print(f.read_text(encoding="utf-8"))
