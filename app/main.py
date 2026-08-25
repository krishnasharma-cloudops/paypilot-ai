from __future__ import annotations

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from app.services.analytics import payment_summary, recommended_actions
from app.services.assistant import answer
from app.services.audit import read as read_audit
from app.services.data import load_transactions, save_transactions
from app.services.ml import detect_anomalies, forecast_daily_success_value
from app.services.razorpay import fetch_payments

app = FastAPI(
    title="PayPilot AI API",
    version="1.0.0",
    description="Explainable AI payment and finance intelligence API.",
)


class AssistantQuery(BaseModel):
    question: str = Field(min_length=3, max_length=500)


@app.get("/health")
def health():
    return {"status": "ok", "service": "paypilot-ai"}


@app.get("/api/transactions")
def transactions(limit: int = Query(default=100, ge=1, le=1000)):
    df = load_transactions().tail(limit).copy()
    df["created_at"] = df["created_at"].astype(str)
    return df.to_dict(orient="records")


@app.get("/api/analytics/summary")
def summary():
    df = load_transactions()
    result = payment_summary(df)
    result["recommended_actions"] = recommended_actions(result)
    return result


@app.get("/api/analytics/anomalies")
def anomalies():
    return {"items": detect_anomalies(load_transactions())}


@app.get("/api/analytics/forecast")
def forecast(days: int = Query(default=7, ge=1, le=30)):
    return {"days": days, "items": forecast_daily_success_value(load_transactions(), days)}


@app.post("/api/assistant/query")
def assistant_query(body: AssistantQuery):
    return answer(body.question, load_transactions())


@app.post("/api/razorpay/sync")
def razorpay_sync():
    try:
        live_df = fetch_payments(100)
        if live_df.empty:
            return {"status": "ok", "message": "No payments returned; existing local dataset was kept.", "count": 0}
        save_transactions(live_df)
        return {"status": "ok", "message": "Razorpay test-mode payments synced.", "count": len(live_df)}
    except Exception as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get("/api/audit")
def audit(limit: int = Query(default=50, ge=1, le=500)):
    return {"items": read_audit(limit)}
