# Multimodal Email Detection Prototype

This repository is being built in phases. It implements email parsing,
deterministic text/URL/HTML/sender feature extraction, preparation of the email
CSV files already present in `data/`, guarded text-only Logistic Regression /
Random Forest baseline training, and a fixed-schema PyTorch MLP for later
federated training. It also contains a three-client FedAvg simulation that
requires verified label and client-source mappings before it can train on the
provided data, a FastAPI backend, and a React dashboard.

## Setup (Windows PowerShell)

Use Python 3.10 or later. From the project root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Prepare the existing datasets

```powershell
python -m ml.preprocessing.prepare_datasets --input-dir data --output-dir data\processed
```

This writes `emails.csv`, `train.csv`, `test.csv`, `rejected_rows.csv`, and
`summary.json` to `data\processed`. The split holds complete independent source
groups on either side and uses normalized subject/body-template fingerprints
to group duplicates across input files. For safety, the script fails instead
of silently falling back to a row-random split when it cannot produce a
source-disjoint train and test set containing both raw label values.

## Verified dataset source

The supplied CSV files exactly match the public Kaggle
`Phishing Email Dataset` release. The release declares CC BY-SA 4.0 and its
exact file hashes are recorded in `data\dataset_provenance.json`. The release
describes binary spam/phishing and legitimate categories, but that does not
establish phishing semantics for every constituent source file. Do not apply
that global description as a source-independent label mapping.

For a new dataset, verify a direct public URL, license, and expected SHA-256
checksum before downloading without overwriting existing data:

```powershell
python -m scripts.download_dataset --url "https://example.org/dataset.csv" --sha256 "<64-character-sha256>" --output data\raw\dataset.csv
```

The downloader writes a `.source.json` sidecar with the URL, checksum, and
download time. The example URL is illustrative and is not a project dataset.

Raw labels are retained as `source_label`; research runners must consume the
source-specific `validated_label` field from `data\validated`. The legacy
`data\label_mapping.json` is not accepted by the current research runners.
Review [data/README.md](data/README.md) and
[results_improvement/dataset_audit_report.md](results_improvement/dataset_audit_report.md)
for label semantics, limitations, and provenance before interpreting results.
The source `urls` columns are not treated as actual URL values; links are
extracted from email body or HTML content only.

## Run focused tests

```powershell
python -m unittest discover -s tests -v
```

## Current feature schema

The fused vector contains a fixed vocabulary TF-IDF block followed by a fixed,
ordered numeric block. Use
`ml.feature_extraction.multimodal.feature_names()` as the authoritative column
order. The vocabulary and numeric feature definitions are documented in
[ml/feature_extraction/README.md](ml/feature_extraction/README.md). HTML-only
fields stay zero when an input has no HTML. Missing sender or Reply-To fields
stay empty, and their mismatch indicator stays off. Suspicious indicators are
review clues, not proof of phishing.
The PyTorch `FederatedEmailMLP` consumes this 71-value vector and returns
logits; it is not trained yet and does not produce calibrated probabilities.

## Experimental readiness and model runs

The legacy processed-data path and global raw-label mapping are not valid for
phishing-specific results. Run the readiness audit first; it does not train
models and records blockers in
[results_improvement/experimental_readiness_report.md](results_improvement/experimental_readiness_report.md)
and `.json`.

```powershell
python -m scripts.check_experimental_readiness --force
```

**Current disposition: do not run model experiments until every relevant gate
passes.** PhishingPot labels are heuristic weak labels, the real-phishing test
confounds source and class, and current split files contain duplicate-group
issues. E-PhishLLM remains an external test-only dataset. Generic spam uses its
own `generic_spam` class and is never mapped to phishing.

After a future benchmark passes the gates, the centralized runs use the
validated task partitions and fixed seeds:

```powershell
python -m scripts.run_centralized_seed_sweep --task real_phishing --feature-mode text --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task real_phishing --feature-mode text_url --seeds 42 43 44 45 46
python -m scripts.run_centralized_seed_sweep --task real_phishing --feature-mode full --seeds 42 43 44 45 46
```

The federated runner requires a separately verified source-family assignment
and three eligible clients. It uses sample-count-weighted aggregation and
refuses equal-weight research runs:

```powershell
python -m scripts.run_federated_seed_sweep --task real_phishing --algorithm fedavg --client-assignment data\validated\client_assignment.json --rounds 10 --seeds 42 43 44 45 46
python -m scripts.run_federated_seed_sweep --task real_phishing --algorithm fedprox --client-assignment data\validated\client_assignment.json --rounds 10 --proximal-mu 0.01 --seeds 42 43 44 45 46
```

Centralized and federated outputs record the SHA-256 identity of the same
validated train/validation/test CSV manifest. These commands are future
instructions, not authorization to train on the currently blocked partitions.
See [federated/README.md](federated/README.md) for simulation limitations.

## Run the API

The API parses `.eml` uploads and pasted email text, provides prediction and
evaluation routes, and can launch federated training after verified
configuration is supplied. Prediction returns an explicit unavailable status
until a trusted baseline model has been trained. See
[backend/README.md](backend/README.md) for endpoints, local storage, and
development limitations.

```powershell
python -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

Interactive docs: `http://127.0.0.1:8000/docs`.

## Run the dashboard

Start the backend in one PowerShell window using the command above. In a
second window, from the project root:

```powershell
Set-Location frontend
npm ci
npm run dev
```

Open the local URL printed by Vite (normally `http://127.0.0.1:5173`). The
dashboard supports `.eml` upload (including drag and drop) and pasted email
text, displays extracted email and multimodal signals, and shows model and
federated-learning status. To override the API address, create
`frontend\.env.local` with:

```text
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
```

The UI reports prediction and federated training as unavailable until the
corresponding models and verified dataset configuration exist; it does not
display invented metrics.

Run the frontend checks from `frontend`:

```powershell
npm test
npm run build
```

## Full application validation

Run the backend tests from the project root and the frontend checks from
`frontend`:

```powershell
python -m unittest discover -s tests -v
Set-Location frontend
npm ci
npm test
npm run build
```

For a live smoke check, start both servers using the commands above, then
request `http://127.0.0.1:8000/api/v1/health` and open the Vite URL in a
browser. The health endpoint reports model availability; it does not imply
that a model is trained. See
[runtime-validation-report.md](runtime-validation-report.md) for the latest
test evidence and remaining validation gaps.
