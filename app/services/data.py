from __future__ import annotations

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv

load_dotenv()

REQUIRED_COLUMNS = {
    "id",
    "created_at",
    "amount",
    "currency",
    "status",
    "method",
    "customer_id",
    "error_code",
    "error_description",
}


def data_path() -> Path:
    return Path(os.getenv("PAYPILOT_DATA_PATH", "data/sample_transactions.csv"))


def load_transactions() -> pd.DataFrame:
    path = data_path()
    if not path.exists():
        raise FileNotFoundError(
            f"Transaction data not found at {path}. Run: python scripts/seed_data.py"
        )
    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    df["created_at"] = pd.to_datetime(df["created_at"], utc=True, errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
    df["status"] = df["status"].fillna("unknown").astype(str)
    df["method"] = df["method"].fillna("unknown").astype(str)
    return df.sort_values("created_at").reset_index(drop=True)


def save_transactions(df: pd.DataFrame) -> None:
    path = data_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    out = df.copy()
    out["created_at"] = pd.to_datetime(out["created_at"], utc=True).astype(str)
    out.to_csv(path, index=False)
