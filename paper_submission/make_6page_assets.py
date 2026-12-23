"""Assets for the 6-page version (main_6page.tex): one combined results figure and one combined table.

Usage (from D:\\final_year_project):  python paper_submission\\make_6page_assets.py
Reads the same saved experiment artifacts as make_figures.py / make_tables.py; no values are typed by hand.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
(HERE / "figures").mkdir(exist_ok=True)
(HERE / "generated").mkdir(exist_ok=True)
ABL = pd.read_csv(ROOT / "results_improvement" / "phase2_feature_ablation_v1" / "mean_sample_std.csv")

BLUE, ORANGE, GREY = "#4C72B0", "#DD8452", "#8C8C8C"
plt.rcParams.update({"font.size": 7, "axes.titlesize": 7.5, "axes.labelsize": 7, "legend.fontsize": 6,
                     "font.family": "serif"})


def get(cfg, model, metric):
    r = ABL[(ABL.feature_configuration == cfg) & (ABL.model == model)].iloc[0]
    return r[f"{metric}_mean"], r[f"{metric}_sample_std"]


def figure():
    fig, axes = plt.subplots(1, 3, figsize=(7.2, 2.1), gridspec_kw={"width_ratios": [1.15, 1.15, 1]})

    # (a) LR vs RF, full features
    ax = axes[0]
    metrics = [("test_accuracy", "Acc."), ("test_macro_f1", "Mac-F1"), ("test_generic_spam_recall", "Sp-Rec"),
               ("test_generic_spam_f1", "Sp-F1"), ("test_roc_auc", "ROC"), ("test_pr_auc", "PR")]
    w = 0.38
    for j, (model, col, name) in enumerate((("logistic_regression", BLUE, "LR"), ("random_forest", ORANGE, "RF"))):
        vals = [get("full_combined", model, m)[0] for m, _ in metrics]
        errs = [get("full_combined", model, m)[1] for m, _ in metrics]
        ax.bar([i + (j - 0.5) * w for i in range(len(metrics))], vals, w, yerr=errs, color=col, label=name,
               capsize=1.2, error_kw={"lw": 0.6})
    ax.set_xticks(range(len(metrics)))
    ax.set_xticklabels([l for _, l in metrics], rotation=30, ha="right")
    ax.set_ylim(0, 1)
    ax.set_ylabel("CEAS_08 test score")
    ax.set_title("(a) Baselines, 71 features")
    ax.legend(frameon=False, loc="upper left", ncol=2)

    # (b) RF ablation
    ax = axes[1]
    metrics = [("test_accuracy", "Acc."), ("test_macro_f1", "Mac-F1"), ("test_generic_spam_f1", "Sp-F1"),
               ("test_roc_auc", "ROC"), ("test_pr_auc", "PR")]
    cfgs = [("text_only", GREY, "Text (47)"), ("numeric_binary_only", ORANGE, "Num./bin. (24)"),
            ("full_combined", BLUE, "Full (71)")]
    w = 0.26
    for j, (cfg, col, name) in enumerate(cfgs):
        vals = [get(cfg, "random_forest", m)[0] for m, _ in metrics]
        errs = [get(cfg, "random_forest", m)[1] for m, _ in metrics]
        ax.bar([i + (j - 1) * w for i in range(len(metrics))], vals, w, yerr=errs, color=col, label=name,
               capsize=1.0, error_kw={"lw": 0.5})
    ax.set_xticks(range(len(metrics)))
    ax.set_xticklabels([l for _, l in metrics], rotation=30, ha="right")
    ax.set_ylim(0, 1)
    ax.set_title("(b) Random Forest ablation")
    ax.legend(frameon=False, loc="upper left", ncol=1)

    # (c) validation vs test macro-F1
    ax = axes[2]
    labels, val, tst = [], [], []
    for cfg, short in (("text_only", "Text"), ("numeric_binary_only", "Num."), ("full_combined", "Full")):
        for model, m in (("logistic_regression", "LR"), ("random_forest", "RF")):
            labels.append(f"{short}\n{m}")
            val.append(get(cfg, model, "validation_macro_f1")[0])
            tst.append(get(cfg, model, "test_macro_f1")[0])
    xs = range(len(labels))
    ax.bar([x - 0.2 for x in xs], val, 0.38, color=BLUE, label="Validation")
    ax.bar([x + 0.2 for x in xs], tst, 0.38, color=ORANGE, label="Test")
    ax.set_xticks(list(xs))
    ax.set_xticklabels(labels, fontsize=5.5)
    ax.set_ylim(0, 1.2)
    ax.set_title("(c) Macro-F1: validation vs test")
    ax.legend(frameon=False, loc="upper left", ncol=2)

    fig.tight_layout(pad=0.4)
    fig.savefig(HERE / "figures" / "fig6_results.pdf")
    plt.close(fig)


def pct(m, s=None):
    return f"{100 * m:.2f}" if s is None else f"{100 * m:.2f}$\\pm${100 * s:.2f}"


def table():
    cfgs = [("text_only", "Text-only"), ("numeric_binary_only", "Numeric/binary"), ("full_combined", "Full")]
    lines = []
    for cfg, cname in cfgs:
        for model, mname in (("logistic_regression", "LR"), ("random_forest", "RF")):
            r = ABL[(ABL.feature_configuration == cfg) & (ABL.model == model)].iloc[0]
            g = lambda m: pct(r[f"test_{m}_mean"], r[f"test_{m}_sample_std"])
            sel = "$^\\dagger$" if bool(r["selected_by_validation"]) else ""
            lines.append(f"{cname} & {mname}{sel} & {int(r.feature_count)} & {pct(r['validation_macro_f1_mean'])} & "
                         f"{g('accuracy')} & {g('macro_f1')} & {g('generic_spam_f1')} & {g('generic_spam_recall')} & "
                         f"{g('roc_auc')} & {g('pr_auc')}")
    body = " \\\\\n".join(lines) + "\n"
    (HERE / "generated" / "tab6_ablation.tex").write_text(body, encoding="utf-8")
    print(body)


if __name__ == "__main__":
    figure()
    table()
