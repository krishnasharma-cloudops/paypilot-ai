import pandas as pd

from app.services.analytics import payment_summary
from app.services.ml import forecast_daily_success_value


def sample_df():
    return pd.DataFrame(
        {
            "id": ["1", "2", "3", "4"],
            "created_at": pd.to_datetime(
                ["2026-08-01", "2026-08-02", "2026-08-03", "2026-08-04"], utc=True
            ),
            "amount": [100.0, 200.0, 300.0, 400.0],
            "currency": ["INR"] * 4,
            "status": ["captured", "failed", "captured", "captured"],
            "method": ["upi", "card", "upi", "card"],
            "customer_id": ["a", "b", "c", "d"],
            "error_code": ["", "ERR", "", ""],
            "error_description": ["", "Payment declined by bank", "", ""],
        }
    )


def test_summary_counts():
    s = payment_summary(sample_df())
    assert s["transactions"] == 4
    assert s["successful"] == 3
    assert s["failed"] == 1
    assert s["success_rate"] == 75.0


def test_forecast_returns_requested_days():
    result = forecast_daily_success_value(sample_df(), 5)
    assert len(result) == 5
    assert all(item["predicted_value"] >= 0 for item in result)
