from __future__ import annotations

import os
from datetime import datetime, timezone

import pandas as pd
import requests

API_URL = "https://api.razorpay.com/v1/payments"


def fetch_payments(count: int = 100) -> pd.DataFrame:
    key_id = os.getenv("RAZORPAY_KEY_ID")
    key_secret = os.getenv("RAZORPAY_KEY_SECRET")
    if not key_id or not key_secret:
        raise RuntimeError("Razorpay test credentials are not configured in .env")

    response = requests.get(
        API_URL,
        params={"count": min(max(count, 1), 100)},
        auth=(key_id, key_secret),
        timeout=20,
    )
    response.raise_for_status()
    items = response.json().get("items", [])

    rows = []
    for item in items:
        rows.append(
            {
                "id": item.get("id"),
                "created_at": datetime.fromtimestamp(item.get("created_at", 0), tz=timezone.utc).isoformat(),
                "amount": float(item.get("amount", 0)) / 100.0,
                "currency": item.get("currency", "INR"),
                "status": item.get("status", "unknown"),
                "method": item.get("method", "unknown"),
                "customer_id": item.get("email") or item.get("contact") or "unknown",
                "error_code": item.get("error_code") or "",
                "error_description": item.get("error_description") or "",
            }
        )
    return pd.DataFrame(rows)
