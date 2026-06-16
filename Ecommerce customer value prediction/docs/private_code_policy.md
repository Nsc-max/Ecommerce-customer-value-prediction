# Private Code Policy

This repository is designed as a public portfolio project. To avoid publishing
all implementation details, part of the core logic is kept outside the public
GitHub repository.

## Public files

The public repository includes:

- project README and methodology description;
- data cleaning utilities;
- visualization utilities;
- reproducible entry point structure;
- saved metrics and figures from a completed run.

## Private files

The following files are intentionally excluded from GitHub:

- `private_src/ecommerce_clv_private/features_core.py`
- `private_src/ecommerce_clv_private/modeling_core.py`
- raw CSV data under `data/raw/`

These files are listed in `.gitignore` and should be kept locally.

## How to run locally with private code

1. Copy the local-only `private_src/` directory into the project root.
2. Place `online_retail_II.csv` under `data/raw/`.
3. Install dependencies and run:

```bash
pip install -r requirements.txt
python run_pipeline.py
```

Without the private files, the public repository still works as a portfolio
artifact, but the full training pipeline will intentionally not execute.
