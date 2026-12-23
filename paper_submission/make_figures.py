"""Regenerate paper figures from the saved experiment artifacts (no hand-entered values).

Usage (from D:\\final_year_project):  python paper_submission\\make_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "figures"
OUT.mkdir(exist_ok=True)
BENCH = ROOT / "data" / "validated" / "generic_spam_phase1_v1"
ABL = pd.read_csv(ROOT / "results_improvement" / "phase2_feature_ablation_v1" / "mean_sample_std.csv")

plt.rcParams.update({"font.size": 7.5, "axes.titlesize": 8, "axes.labelsize": 7.5,
                     "legend.fontsize": 6.5, "font.family": "serif"})
BLUE, ORANGE, GREY = "#4C72B0", "#DD8452", "#8C8C8C"

CONFIG_LABEL = {"text_only": "Text-only\n(47)", "numeric_binary_only": "Numeric/binary\n(24)",
                "full_combined": "Full combined\n(71)"}


def split_composition():
    rows = []
    for split in ("train", "validation", "test"):
        d = pd.read_csv(BENCH / f"{split}.csv", usecols=["source_family", "validated_label"])
        for (src, lab), n in d.groupby(["source_family", "validated_label"]).size().items():
            rows.append((split, src.replace(".csv", "").replace("SpamAssasin", "SpamAssassin"), lab, n))
    df = pd.DataFrame(rows, columns=["split", "source", "label", "n"])
    df["bar"] = df["split"].str.capitalize() + "\n" + df["source"]
    order = list(dict.fromkeys(df["bar"]))
    piv = df.pivot_table(index="bar", columns="label", values="n", aggfunc="sum").loc[order]
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    ax.bar(piv.index, piv["legitimate"], color=BLUE, label="Legitimate")
    ax.bar(piv.index, piv["generic_spam"], bottom=piv["legitimate"], color=ORANGE, label="Generic spam")
    for i, (leg, sp) in enumerate(zip(piv["legitimate"], piv["generic_spam"])):
        ax.text(i, leg + sp + 500, f"{int(leg + sp):,}", ha="center", fontsize=6.5)
    ax.set_ylabel("Emails (after deduplication)")
    ax.set_ylim(0, 44000)
    ax.legend(loc="upper left", frameon=False)
    ax.set_xticks(range(len(piv.index)))
    ax.set_xticklabels([b.replace("\n", ": ") for b in piv.index], rotation=30, ha="right", fontsize=6)
    fig.tight_layout()
    fig.savefig(OUT / "fig_split_composition.pdf")
    plt.close(fig)
    return piv


def get(config, model, metric):
    r = ABL[(ABL.feature_configuration == config) & (ABL.model == model)].iloc[0]
    return r[f"{metric}_mean"], r[f"{metric}_sample_std"]


def model_comparison():
    metrics = [("test_accuracy", "Acc."), ("test_macro_f1", "Macro-F1"), ("test_generic_spam_recall", "Spam rec."),
               ("test_generic_spam_f1", "Spam F1"), ("test_roc_auc", "ROC-AUC"), ("test_pr_auc", "PR-AUC")]
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    w = 0.38
    for j, (model, col, name) in enumerate((("logistic_regression", BLUE, "Logistic Regression"),
                                             ("random_forest", ORANGE, "Random Forest"))):
        vals = [get("full_combined", model, m)[0] for m, _ in metrics]
        errs = [get("full_combined", model, m)[1] for m, _ in metrics]
        xs = [i + (j - 0.5) * w for i in range(len(metrics))]
        ax.bar(xs, vals, w, yerr=errs, color=col, label=name, capsize=1.5, error_kw={"lw": 0.7})
    ax.set_xticks(range(len(metrics)))
    ax.set_xticklabels([l for _, l in metrics], rotation=30, ha="right")
    ax.set_ylim(0, 1)
    ax.set_ylabel("CEAS_08 test score (mean $\\pm$ SD)")
    ax.legend(frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "fig_model_comparison.pdf")
    plt.close(fig)


def ablation():
    metrics = [("test_accuracy", "Acc."), ("test_macro_f1", "Macro-F1"), ("test_generic_spam_f1", "Spam F1"),
               ("test_roc_auc", "ROC-AUC"), ("test_pr_auc", "PR-AUC")]
    cfgs = ["text_only", "numeric_binary_only", "full_combined"]
    cols = [GREY, ORANGE, BLUE]
    fig, ax = plt.subplots(figsize=(3.4, 2.5))
    w = 0.26
    for j, (cfg, col) in enumerate(zip(cfgs, cols)):
        vals = [get(cfg, "random_forest", m)[0] for m, _ in metrics]
        errs = [get(cfg, "random_forest", m)[1] for m, _ in metrics]
        xs = [i + (j - 1) * w for i in range(len(metrics))]
        ax.bar(xs, vals, w, yerr=errs, color=col, capsize=1.2, error_kw={"lw": 0.6},
               label=CONFIG_LABEL[cfg].replace("\n", " "))
    ax.set_xticks(range(len(metrics)))
    ax.set_xticklabels([l for _, l in metrics], rotation=30, ha="right")
    ax.set_ylim(0, 1)
    ax.set_ylabel("CEAS_08 test score (RF, mean $\\pm$ SD)")
    ax.legend(frameon=False, loc="upper left", ncol=1)
    fig.tight_layout()
    fig.savefig(OUT / "fig_ablation.pdf")
    plt.close(fig)


def generalization_gap():
    cfgs = ["text_only", "numeric_binary_only", "full_combined"]
    fig, axes = plt.subplots(1, 2, figsize=(3.4, 2.2), sharey=True)
    for ax, (model, title) in zip(axes, (("logistic_regression", "Logistic Regression"),
                                         ("random_forest", "Random Forest"))):
        val = [get(c, model, "validation_macro_f1")[0] for c in cfgs]
        tst = [get(c, model, "test_macro_f1")[0] for c in cfgs]
        xs = range(len(cfgs))
        ax.bar([x - 0.2 for x in xs], val, 0.38, color=BLUE, label="Validation")
        ax.bar([x + 0.2 for x in xs], tst, 0.38, color=ORANGE, label="CEAS_08 test")
        for x, v, t in zip(xs, val, tst):
            ax.text(x - 0.2, v + 0.015, f"{v:.2f}", ha="center", fontsize=5.5)
            ax.text(x + 0.2, t + 0.015, f"{t:.2f}", ha="center", fontsize=5.5)
        ax.set_xticks(list(xs))
        ax.set_xticklabels(["Text", "Num.", "Full"], fontsize=6.5)
        ax.set_title(title)
        ax.set_ylim(0, 1.08)
    axes[0].set_ylabel("Macro-F1 (mean over seeds)")
    h, l = axes[0].get_legend_handles_labels()
    fig.legend(h, l, frameon=False, loc="lower center", ncol=2)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    fig.savefig(OUT / "fig_generalization_gap.pdf")
    plt.close(fig)


if __name__ == "__main__":
    print(split_composition())
    model_comparison()
    ablation()
    generalization_gap()
    print("figures written to", OUT)
