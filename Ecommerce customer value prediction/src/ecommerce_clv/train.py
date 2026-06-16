from __future__ import annotations

from .config import (
    DATA_PATH,
    FEATURE_END_DATE,
    FEATURE_START_DATE,
    FIGURE_DIR,
    PREDICT_DAYS,
    PROCESSED_DIR,
    REPORT_DIR,
)
from .data_loader import clean_transactions, read_online_retail_file
from .features import build_customer_features, split_feature_target_period
from .modeling import save_metrics, train_and_evaluate
from .visualization import create_visual_reports


def run_pipeline() -> None:
    print("Reading raw data...")
    raw_data = read_online_retail_file(DATA_PATH)
    print(f"Raw transactions: {raw_data.shape[0]:,} rows")

    print("Cleaning transactions...")
    transactions = clean_transactions(raw_data)
    print(f"Clean transactions: {transactions.shape[0]:,} rows")

    print("Building customer-level features...")
    feature_data, target_data, feature_end, target_end = split_feature_target_period(
        transactions,
        feature_start_date=FEATURE_START_DATE,
        feature_end_date=FEATURE_END_DATE,
        predict_days=PREDICT_DAYS,
    )
    customer_features = build_customer_features(feature_data, target_data, feature_end)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    customer_features.to_csv(PROCESSED_DIR / "customer_features.csv", index=False)
    print(f"Customer feature table: {customer_features.shape[0]:,} customers")
    print(f"Target period: {feature_end.date()} to {target_end.date()}")

    print("Training models...")
    metrics_df, trained_models, predictions_df, _ = train_and_evaluate(customer_features)
    save_metrics(metrics_df, REPORT_DIR / "metrics.json")
    predictions_df.to_csv(PROCESSED_DIR / "model_predictions.csv", index=False)

    print("Creating visual reports...")
    create_visual_reports(metrics_df, trained_models, predictions_df, customer_features, FIGURE_DIR)

    print("\nModel metrics:")
    print(metrics_df.to_string(index=False, float_format=lambda x: f"{x:,.3f}"))
    print(f"\nFigures saved to: {FIGURE_DIR}")


if __name__ == "__main__":
    run_pipeline()
