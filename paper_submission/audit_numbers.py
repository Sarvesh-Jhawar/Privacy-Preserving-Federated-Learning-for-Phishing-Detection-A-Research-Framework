"""Independent re-audit of numerical claims in the paper against saved models and the benchmark.

Recomputes, from the saved per-seed models and the derived benchmark (no retraining):
  * per-seed test confusion matrices (compared with the saved baseline_evaluation.json),
  * recurring vs. union false-negative / false-positive counts for Random Forest,
  * duplicate-component structure of the recurring errors,
  * validation-selected thresholds and the resulting test spam F1,
  * descriptive error-feature statistics quoted in the paper.
Writes paper_submission/numeric_audit.json. Usage (from D:\\final_year_project):
    python paper_submission/audit_numbers.py
"""
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import joblib
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ml.feature_extraction.features import extract_numeric_features  # noqa: E402
from ml.models.baseline import _featurize_rows  # noqa: E402
from ml.preprocessing.email_parser import EmailRecord  # noqa: E402

BENCH = ROOT / "data" / "validated" / "generic_spam_phase1_v1"
SWEEP = ROOT / "results_improvement" / "phase1_centralized_seed_sweep_v1_manual" / "generic_spam" / "full"
SEEDS = (42, 43, 44, 45, 46)
csv.field_size_limit(2**31 - 1)


def read(split):
    with (BENCH / f"{split}.csv").open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


val_rows, test_rows = read("validation"), read("test")
y_val = np.array([r["validated_label"] == "generic_spam" for r in val_rows])
y_test = np.array([r["validated_label"] == "generic_spam" for r in test_rows])
X_val, X_test = _featurize_rows(val_rows, "full"), _featurize_rows(test_rows, "full")
audit = {"test_rows": len(test_rows), "test_spam": int(y_test.sum()), "val_rows": len(val_rows)}


def cm(y, pred):
    tn = int(((~y) & (~pred)).sum()); fp = int(((~y) & pred).sum())
    fn = int((y & ~pred).sum()); tp = int((y & pred).sum())
    return [[tn, fp], [fn, tp]]


def spam_f1(y, pred):
    tp = (y & pred).sum(); fp = ((~y) & pred).sum(); fn = (y & ~pred).sum()
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    return p, r, (2 * p * r / (p + r) if p + r else 0.0)


probs = {}
for seed in SEEDS:
    bundle = joblib.load(SWEEP / f"seed_{seed}" / "baseline_models.joblib")
    saved = json.loads((SWEEP / f"seed_{seed}" / "baseline_evaluation.json").read_text(encoding="utf-8"))
    for name, model in bundle["models"].items():
        idx = list(model.classes_).index("generic_spam")
        pv, pt = model.predict_proba(X_val)[:, idx], model.predict_proba(X_test)[:, idx]
        probs[(name, seed)] = (pv, pt)
        recomputed = cm(y_test, pt >= 0.5)
        audit.setdefault("confusion_matches_saved", {})[f"{name}_{seed}"] = recomputed == saved["models"][name]["confusion_matrix"]

# ---- recurring vs union errors for Random Forest (default threshold 0.5)
fn_sets, fp_sets = [], []
for seed in SEEDS:
    pred = probs[("random_forest", seed)][1] >= 0.5
    fn_sets.append(set(np.where(y_test & ~pred)[0]))
    fp_sets.append(set(np.where((~y_test) & pred)[0]))
fn_all, fn_any = set.intersection(*fn_sets), set.union(*fn_sets)
fp_all, fp_any = set.intersection(*fp_sets), set.union(*fp_sets)
comp = [r["duplicate_component_id"] for r in test_rows]
ids = [r["benchmark_record_id"] for r in test_rows]
audit["rf_errors"] = {
    "per_seed_fn": [len(s) for s in fn_sets], "per_seed_fp": [len(s) for s in fp_sets],
    "sum_of_per_seed_fn_occurrences": sum(len(s) for s in fn_sets),
    "fn_in_all_five_runs_unique_records": len(fn_all), "fn_in_at_least_one_run_unique_records": len(fn_any),
    "fp_in_all_five_runs_unique_records": len(fp_all), "fp_in_at_least_one_run_unique_records": len(fp_any),
    "unique_benchmark_record_ids_in_fn_all": len({ids[i] for i in fn_all}),
    "distinct_duplicate_components_in_fn_all": len({comp[i] for i in fn_all}),
    "distinct_duplicate_components_in_fn_any": len({comp[i] for i in fn_any}),
    "fn_all_share_of_test_spam": len(fn_all) / int(y_test.sum()),
}

# ---- descriptive error-feature statistics (raw, unscaled numeric features)
def raw(i):
    r = test_rows[i]
    f = extract_numeric_features(EmailRecord(subject=r["subject"], body=r["body"], sender=r.get("sender", ""),
                                             reply_to=r.get("reply_to", ""), html_content=r.get("html_content", "")))
    return f["text_char_count"], f["url_total_length"], f["text_word_count"]

spam_idx = np.where(y_test)[0]
ok_spam = [i for i in spam_idx if i not in fn_any]
err_stats = {}
for label, group in (("fn_any_union", sorted(fn_any)), ("spam_caught_in_all_runs", ok_spam)):
    arr = np.array([raw(i) for i in group], dtype=float)
    err_stats[label] = {"n": len(group), "mean_text_chars": float(arr[:, 0].mean()),
                        "mean_url_chars": float(arr[:, 1].mean()), "mean_words": float(arr[:, 2].mean())}
click = list(X_test[:, [n for n, name in enumerate(joblib.load(SWEEP / "seed_42" / "baseline_models.joblib")["feature_names"]) if name == "tfidf_click"][0]] > 0)
err_stats["click_share_fn_any"] = float(np.mean([click[i] for i in fn_any]))
err_stats["click_share_spam_caught_all"] = float(np.mean([click[i] for i in ok_spam]))
audit["error_feature_stats"] = err_stats

# ---- validation-selected thresholds (max spam F1 on validation; ties -> higher precision, then higher threshold)
thr = {}
for (name, seed), (pv, pt) in probs.items():
    best = None
    for t in sorted(set(pv.tolist()) | {0.0, 0.5, 1.0}):
        p, r, f = spam_f1(y_val, pv >= t)
        key = (f, p, t)
        if best is None or key > best[0]:
            best = (key, t)
    t = best[1]
    p, r, f = spam_f1(y_test, pt >= t)
    acc = float(((pt >= t) == y_test).mean())
    thr[f"{name}_{seed}"] = {"threshold": float(t), "val_spam_f1": best[0][0], "test_acc": acc,
                             "test_spam_precision": float(p), "test_spam_recall": float(r), "test_spam_f1": float(f),
                             "confusion": cm(y_test, pt >= t)}
audit["thresholds"] = thr
rf = [thr[f"random_forest_{s}"] for s in SEEDS]
audit["rf_threshold_summary"] = {
    "threshold_mean": float(np.mean([x["threshold"] for x in rf])), "threshold_sd": float(np.std([x["threshold"] for x in rf], ddof=1)),
    "test_spam_f1_mean": float(np.mean([x["test_spam_f1"] for x in rf])), "test_spam_f1_sd": float(np.std([x["test_spam_f1"] for x in rf], ddof=1)),
    "test_acc_mean": float(np.mean([x["test_acc"] for x in rf])), "test_acc_sd": float(np.std([x["test_acc"] for x in rf], ddof=1)),
}
(Path(__file__).resolve().parent / "numeric_audit.json").write_text(json.dumps(audit, indent=2), encoding="utf-8")
print(json.dumps({k: v for k, v in audit.items() if k != "thresholds"}, indent=2))
for k, v in thr.items():
    print(k, round(v["threshold"], 4), round(v["test_spam_f1"], 4), round(v["test_acc"], 4))
