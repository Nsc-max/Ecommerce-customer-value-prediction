from __future__ import annotations

from pathlib import Path
import pandas as pd

COLUMN_RENAME_MAP = {
    "Invoice": "invoice_no",
    "StockCode": "stock_code",
    "Description": "description",
    "Quantity": "quantity",
    "InvoiceDate": "invoice_date",
    "Price": "unit_price",
    "Customer ID": "customer_id",
    "Country": "country",
}


def read_online_retail_file(path: Path) -> pd.DataFrame:
    """Read Online Retail II data and standardize column names.

    The GitHub-ready project stores the original first worksheet as CSV because
    reading a 500k+ row Excel worksheet repeatedly is slow. Excel input is still
    supported for users who want to replace the data file.
    """
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {path}")

    if path.suffix.lower() == ".csv":
        retail = pd.read_csv(path)
    elif path.suffix.lower() in {".xlsx", ".xls"}:
        retail = pd.read_excel(path, engine="openpyxl")
    else:
        raise ValueError(f"Unsupported data format: {path.suffix}")

    retail = retail.rename(columns=COLUMN_RENAME_MAP).copy()
    return retail


def clean_transactions(retail: pd.DataFrame) -> pd.DataFrame:
    """Clean transaction-level data for customer value modeling.

    Main cleaning rules:
    - remove duplicated transaction rows;
    - remove rows without Customer ID;
    - mark cancellation invoices correctly from the invoice number;
    - keep only positive quantity and unit price transactions;
    - create amount = quantity * unit_price.
    """
    data = retail.copy()
    data = data.drop_duplicates()
    data = data.dropna(subset=["customer_id"])

    data["invoice_no"] = data["invoice_no"].astype(str)
    data["stock_code"] = data["stock_code"].astype(str)
    data["customer_id"] = data["customer_id"].astype(int).astype(str)
    data["country"] = data["country"].astype(str)
    data["invoice_date"] = pd.to_datetime(data["invoice_date"], errors="coerce")

    data["is_cancelled"] = data["invoice_no"].str.upper().str.startswith("C")
    data = data.loc[
        (~data["is_cancelled"])
        & data["invoice_date"].notna()
        & (data["quantity"] > 0)
        & (data["unit_price"] > 0)
    ].copy()

    data["amount"] = data["quantity"] * data["unit_price"]
    data["invoice_hour"] = data["invoice_date"].dt.hour
    data["invoice_weekday"] = data["invoice_date"].dt.weekday
    data["is_weekend"] = data["invoice_weekday"].isin([5, 6]).astype(int)
    data["is_night_purchase"] = data["invoice_hour"].isin(list(range(0, 7)) + list(range(20, 24))).astype(int)

    return data.sort_values("invoice_date").reset_index(drop=True)
