"""Public API wrapper for model training and evaluation.

The project README and visual reports are public, but the detailed model
construction / evaluation implementation is kept in a local-only private
module. Copy `private_src/` into the repository root to run the full
pipeline locally.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from ._private_loader import load_private_module


def make_preprocessor(numeric_features: list[str], categorical_features: list[str], scale_numeric: bool):
    """Create preprocessing pipeline for numeric and categorical variables."""
    impl = load_private_module("modeling_core")
    return impl.make_preprocessor(numeric_features, categorical_features, scale_numeric)


def make_models(numeric_features: list[str], categorical_features: list[str]):
    """Create regression models used by the pipeline."""
    impl = load_private_module("modeling_core")
    return impl.make_models(numeric_features, categorical_features)


def evaluate_regression(y_true, y_pred) -> dict[str, float]:
    """Evaluate regression predictions with MAE, RMSE, and R²."""
    impl = load_private_module("modeling_core")
    return impl.evaluate_regression(y_true, y_pred)


def train_and_evaluate(customer_features: pd.DataFrame):
    """Train models and return metrics, trained models, and predictions."""
    impl = load_private_module("modeling_core")
    return impl.train_and_evaluate(customer_features)


def save_metrics(metrics_df: pd.DataFrame, output_path: Path) -> None:
    """Save model metrics to JSON."""
    impl = load_private_module("modeling_core")
    return impl.save_metrics(metrics_df, output_path)
