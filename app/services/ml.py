from __future__ import annotations

import math

import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder


def detect_anomalies(df: pd.DataFrame, contamination: float = 0.06) -> list[dict]:
    if len(df) < 20:
        return []

    work = df.copy()
    work["hour"] = work["created_at"].dt.hour.fillna(0)
    work["failed"] = work["status"].isin(["failed", "failure"]).astype(int)

    encoder = OneHotEncoder(handle_unknown="ignore", sparse_output=False)
    method_encoded = encoder.fit_transform(work[["method"]])
    numeric = work[["amount", "hour", "failed"]].to_numpy(dtype=float)
    features = np.hstack([numeric, method_encoded])

    model = IsolationForest(
        n_estimators=200,
        contamination=min(max(contamination, 0.01), 0.2),
        random_state=42,
    )
    labels = model.fit_predict(features)
    scores = -model.score_samples(features)

    result = work.loc[labels == -1].copy()
    result["anomaly_score"] = scores[labels == -1]
    result = result.sort_values("anomaly_score", ascending=False).head(20)

    cols = ["id", "created_at", "amount", "currency", "status", "method", "customer_id", "anomaly_score"]
    records = result[cols].copy()
    records["created_at"] = records["created_at"].astype(str)
    return records.to_dict(orient="records")


def forecast_daily_success_value(df: pd.DataFrame, days: int = 7) -> list[dict]:
    success = df[df["status"].isin(["captured", "authorized", "paid", "success"])].copy()
    if success.empty:
        return []

    success["date"] = success["created_at"].dt.floor("D")
    daily = success.groupby("date", as_index=False)["amount"].sum().sort_values("date")

    if len(daily) < 3:
        baseline = float(daily["amount"].mean())
        start = daily["date"].max() + pd.Timedelta(days=1)
        return [
            {"date": str((start + pd.Timedelta(days=i)).date()), "predicted_value": round(baseline, 2)}
            for i in range(days)
        ]

    x = np.arange(len(daily)).reshape(-1, 1)
    y = daily["amount"].to_numpy(dtype=float)
    model = LinearRegression().fit(x, y)

    future_x = np.arange(len(daily), len(daily) + days).reshape(-1, 1)
    prediction = np.maximum(model.predict(future_x), 0)
    start = daily["date"].max() + pd.Timedelta(days=1)

    return [
        {
            "date": str((start + pd.Timedelta(days=i)).date()),
            "predicted_value": round(float(value), 2),
        }
        for i, value in enumerate(prediction)
        if math.isfinite(float(value))
    ]
