from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.pipeline import Pipeline

from .features import get_feature_columns

plt.rcParams["font.family"] = ["DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def _save_figure(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=180, bbox_inches="tight")
    plt.close()


def plot_model_comparison(metrics_df: pd.DataFrame, output_dir: Path) -> None:
    ordered = metrics_df.sort_values("rmse", ascending=True)
    x = np.arange(len(ordered))
    width = 0.35

    plt.figure(figsize=(9, 5.2))
    plt.bar(x - width / 2, ordered["mae"], width, label="MAE")
    plt.bar(x + width / 2, ordered["rmse"], width, label="RMSE")
    plt.xticks(x, ordered["model"], rotation=10, ha="right")
    plt.ylabel("Error amount (£)")
    plt.title("Model Comparison for 30-Day Customer Value Prediction")
    plt.grid(axis="y", linestyle="--", alpha=0.35)
    plt.legend(frameon=False)

    for i, row in enumerate(ordered.itertuples(index=False)):
        plt.text(i + width / 2, row.rmse, f"{row.rmse:,.0f}", ha="center", va="bottom", fontsize=9)

    _save_figure(output_dir / "model_comparison.png")


def plot_actual_vs_predicted(predictions_df: pd.DataFrame, metrics_df: pd.DataFrame, output_dir: Path) -> None:
    best_model = metrics_df.iloc[0]["model"]
    data = predictions_df.loc[predictions_df["model"] == best_model].copy()

    data["actual_log"] = np.log1p(data["actual"])
    data["predicted_log"] = np.log1p(data["predicted"])
    upper = np.percentile(np.r_[data["actual_log"], data["predicted_log"]], 99)
    visible = data.loc[(data["actual_log"] <= upper) & (data["predicted_log"] <= upper)]

    plt.figure(figsize=(7.4, 6.4))
    plt.scatter(
        visible["actual_log"],
        visible["predicted_log"],
        alpha=0.55,
        s=28,
        edgecolors="none",
    )
    limit = max(visible["actual_log"].max(), visible["predicted_log"].max())
    plt.plot([0, limit], [0, limit], linestyle="--", linewidth=1.5, label="Perfect prediction")
    plt.xlabel("Actual future amount, log1p(£)")
    plt.ylabel("Predicted future amount, log1p(£)")
    plt.title(f"Actual vs Predicted Future Amount: {best_model}")
    plt.grid(True, linestyle="--", alpha=0.3)
    plt.legend(frameon=False)

    best_metrics = metrics_df.iloc[0]
    note = f"MAE: {best_metrics['mae']:,.0f}\nRMSE: {best_metrics['rmse']:,.0f}\nR²: {best_metrics['r2']:.3f}"
    plt.text(
        0.03,
        0.97,
        note,
        transform=plt.gca().transAxes,
        va="top",
        bbox={"boxstyle": "round", "alpha": 0.12, "linewidth": 0},
    )

    _save_figure(output_dir / "actual_vs_predicted.png")


def plot_residual_distribution(predictions_df: pd.DataFrame, metrics_df: pd.DataFrame, output_dir: Path) -> None:
    best_model = metrics_df.iloc[0]["model"]
    data = predictions_df.loc[predictions_df["model"] == best_model].copy()
    lower, upper = np.percentile(data["error"], [2, 98])
    visible = data.loc[data["error"].between(lower, upper)]

    plt.figure(figsize=(8.5, 5.2))
    plt.hist(visible["error"], bins=35, alpha=0.85)
    plt.axvline(0, linestyle="--", linewidth=1.5, label="Zero error")
    plt.axvline(visible["error"].median(), linestyle=":", linewidth=1.8, label="Median error")
    plt.xlabel("Prediction error = predicted - actual (£)")
    plt.ylabel("Customer count")
    plt.title(f"Prediction Error Distribution: {best_model}")
    plt.grid(axis="y", linestyle="--", alpha=0.3)
    plt.legend(frameon=False)
    _save_figure(output_dir / "residual_distribution.png")


def plot_feature_importance(model_name: str, pipeline: Pipeline, output_dir: Path, top_n: int = 15) -> None:
    model = pipeline.named_steps["model"]
    if not hasattr(model, "feature_importances_"):
        return

    preprocessor = pipeline.named_steps["preprocess"]
    try:
        feature_names = preprocessor.get_feature_names_out()
    except Exception:
        numeric_features, categorical_features, _ = get_feature_columns()
        feature_names = np.array(numeric_features + categorical_features)

    importance_df = pd.DataFrame(
        {
            "feature": feature_names,
            "importance": model.feature_importances_,
        }
    ).sort_values("importance", ascending=True).tail(top_n)

    plt.figure(figsize=(8.5, 6.2))
    plt.barh(importance_df["feature"], importance_df["importance"])
    plt.xlabel("Feature importance")
    plt.title(f"Top Feature Importances: {model_name}")
    plt.grid(axis="x", linestyle="--", alpha=0.3)
    _save_figure(output_dir / "feature_importance.png")


def plot_customer_segments(customer_features: pd.DataFrame, output_dir: Path) -> None:
    plot_data = customer_features.copy()
    plot_data["monetary_log"] = np.log1p(plot_data["monetary"])
    plot_data["frequency_log"] = np.log1p(plot_data["frequency"])

    plt.figure(figsize=(8.2, 6.2))
    scatter = plt.scatter(
        plot_data["frequency_log"],
        plot_data["monetary_log"],
        c=plot_data["customer_cluster"],
        alpha=0.65,
        s=28,
    )
    plt.xlabel("Log purchase frequency")
    plt.ylabel("Log historical monetary value (£)")
    plt.title("Customer Segments by Frequency and Monetary Value")
    plt.grid(True, linestyle="--", alpha=0.3)
    cbar = plt.colorbar(scatter)
    cbar.set_label("Customer cluster")
    _save_figure(output_dir / "customer_segments.png")


def create_visual_reports(
    metrics_df: pd.DataFrame,
    trained_models: dict[str, Pipeline],
    predictions_df: pd.DataFrame,
    customer_features: pd.DataFrame,
    output_dir: Path,
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    plot_model_comparison(metrics_df, output_dir)
    plot_actual_vs_predicted(predictions_df, metrics_df, output_dir)
    plot_residual_distribution(predictions_df, metrics_df, output_dir)
    plot_customer_segments(customer_features, output_dir)

    for model_name, pipeline in trained_models.items():
        if hasattr(pipeline.named_steps["model"], "feature_importances_"):
            plot_feature_importance(model_name, pipeline, output_dir)
            break
