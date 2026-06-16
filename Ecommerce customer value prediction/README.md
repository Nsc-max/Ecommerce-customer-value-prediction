    # E-Commerce Customer Value Prediction

    This project predicts each customer's **future 30-day spending amount** from historical e-commerce transaction behavior. It was refactored from an exploratory notebook into a GitHub-ready machine learning project with a clear package structure, reproducible entry point, saved evaluation metrics, and polished visual reports.

    > Note: Part of the core implementation is intentionally kept private. The public repository is designed for portfolio presentation. To run the full pipeline locally, copy the private `private_src/` directory and raw data into the project root. See [`docs/private_code_policy.md`](docs/private_code_policy.md).

    ## Project Highlights

    - Clean transaction-level Online Retail II data and construct customer-level features.
    - Predict short-term customer value with baseline, linear, and tree-based regression models.
    - Save model metrics and reusable visual reports under `reports/`.
    - Keep selected core implementation files outside the public GitHub repository.
    - Provide a clean structure suitable for portfolio review and later extension.

    ## Repository Structure

    ```text
    .
    ├── data/
    │   ├── raw/                 # raw data is local-only and ignored by Git
    │   └── processed/           # generated feature and prediction tables
    ├── docs/
    │   └── private_code_policy.md
    ├── notebooks/
    │   └── README.md
    ├── reports/
    │   ├── figures/
    │   └── metrics.json
    ├── src/
    │   └── ecommerce_clv/
    │       ├── config.py
    │       ├── data_loader.py
    │       ├── features.py          # public wrapper; core logic is private
    │       ├── modeling.py          # public wrapper; core logic is private
    │       ├── train.py
    │       └── visualization.py
    ├── run_pipeline.py
    ├── requirements.txt
    ├── pyproject.toml
    └── README.md
    ```

    ## Public / Private Split

    The public GitHub version contains the project structure, explanation, visualization code, and saved results. The following local-only files are intentionally not included:

    ```text
    private_src/ecommerce_clv_private/features_core.py
    private_src/ecommerce_clv_private/modeling_core.py
    data/raw/online_retail_II.csv
    ```

    This design allows the project to be shown publicly while keeping part of the implementation unpublished.

    ## Dataset

    The project uses the Online Retail II transaction dataset. The raw CSV is not included in the public version to keep the repository lightweight and to avoid publishing every local file. The pipeline expects:

    ```text
    data/raw/online_retail_II.csv
    ```

    Expected columns:

    | Column | Meaning |
    |---|---|
    | Invoice | Invoice number; values starting with `C` indicate cancelled orders |
    | StockCode | Product code |
    | Description | Product description |
    | Quantity | Purchased quantity |
    | InvoiceDate | Invoice timestamp |
    | Price | Unit price |
    | Customer ID | Customer identifier |
    | Country | Customer country |

    ## Methodology

    1. **Data cleaning**: remove duplicates, missing customer IDs, cancelled invoices, invalid quantities, and invalid prices.
    2. **Feature engineering**: aggregate transaction records into customer-level RFM-style and behavioral features.
    3. **Target definition**: predict total customer spending in the next 30 days.
    4. **Modeling**: compare Dummy Mean, Ridge Regression, and Random Forest Regression.
    5. **Visualization**: export model comparison, actual-vs-predicted, residual distribution, customer segmentation, and feature importance charts.

    ## Results

    | Model | MAE | RMSE | R² |
    |---|---:|---:|---:|
    | Ridge | 243.25 | 752.02 | 0.824 |
| Random Forest | 280.05 | 1446.50 | 0.349 |
| Dummy Mean | 361.54 | 1793.12 | -0.000 |

    Metrics are saved in [`reports/metrics.json`](reports/metrics.json).

    ## Visual Reports

    ### Model Comparison

    ![Model comparison](reports/figures/model_comparison.png)

    ### Actual vs Predicted

    ![Actual vs predicted](reports/figures/actual_vs_predicted.png)

    ### Residual Distribution

    ![Residual distribution](reports/figures/residual_distribution.png)

    ### Customer Segmentation

    ![Customer segments](reports/figures/customer_segments.png)

    ### Feature Importance

    ![Feature importance](reports/figures/feature_importance.png)

    ## Run Locally With Private Code

    ```bash
    python -m venv .venv
    source .venv/bin/activate  # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python run_pipeline.py
    ```

    Before running, copy the local-only `private_src/` directory and raw CSV into the project root. Without these private files, the training pipeline will intentionally stop with a clear message.

    ## Key Improvements

    - Converted notebook-style analysis into a modular Python package.
    - Added a reproducible `run_pipeline.py` entry point.
    - Fixed common data cleaning and model evaluation issues from the exploratory version.
    - Exported GitHub-ready visual reports instead of display-only plots.
    - Added `.gitignore` rules to prevent private code and raw/generated CSV files from being uploaded accidentally.
