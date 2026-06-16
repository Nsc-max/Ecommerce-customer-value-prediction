from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "online_retail_II.csv"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
REPORT_DIR = PROJECT_ROOT / "reports"
FIGURE_DIR = REPORT_DIR / "figures"

RANDOM_STATE = 42
FEATURE_START_DATE = "2009-12-01"
FEATURE_END_DATE = "2010-11-08"
PREDICT_DAYS = 30
TEST_SIZE = 0.2

PRICE_LEVEL_BINS = [0, 1, 3, 10, 50, 100, float("inf")]
PRICE_LEVEL_LABELS = ["very_low", "low", "medium", "high", "very_high", "special"]
