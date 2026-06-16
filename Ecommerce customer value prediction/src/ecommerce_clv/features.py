"""Public API wrapper for customer feature engineering.

Detailed feature construction logic is kept in a local-only private module.
This file preserves the public function signatures used by the pipeline
while avoiding publication of the core implementation on GitHub.
"""

from __future__ import annotations

import pandas as pd

from ._private_loader import load_private_module


def split_feature_target_period(
    transactions: pd.DataFrame,
    feature_start_date: str,
    feature_end_date: str,
    predict_days: int,
):
    """Split transactions into feature and target windows."""
    impl = load_private_module("features_core")
    return impl.split_feature_target_period(
        transactions=transactions,
        feature_start_date=feature_start_date,
        feature_end_date=feature_end_date,
        predict_days=predict_days,
    )


def build_customer_features(
    feature_data: pd.DataFrame,
    target_data: pd.DataFrame,
    feature_end: pd.Timestamp,
    price_cluster_count: int = 5,
    customer_cluster_count: int = 4,
) -> pd.DataFrame:
    """Build customer-level feature table for 30-day value prediction."""
    impl = load_private_module("features_core")
    return impl.build_customer_features(
        feature_data=feature_data,
        target_data=target_data,
        feature_end=feature_end,
        price_cluster_count=price_cluster_count,
        customer_cluster_count=customer_cluster_count,
    )


def get_feature_columns() -> tuple[list[str], list[str], str]:
    """Return numeric features, categorical features, and target column name."""
    impl = load_private_module("features_core")
    return impl.get_feature_columns()
