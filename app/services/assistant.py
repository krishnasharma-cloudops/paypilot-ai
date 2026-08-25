from __future__ import annotations

import os
from typing import Any

import requests

from .analytics import payment_summary, recommended_actions
from .audit import record
from .ml import detect_anomalies, forecast_daily_success_value


def _deterministic_answer(question: str, df) -> tuple[str, dict[str, Any]]:
    q = question.lower().strip()
    summary = payment_summary(df)
    context: dict[str, Any] = {"summary": summary}

    if any(word in q for word in ["fail", "decline", "error"]):
        reasons = summary["top_failure_reasons"]
        if reasons:
            text = "The main failure reasons are: " + ", ".join(f"{k} ({v})" for k, v in reasons.items()) + "."
            text += " Recommended next actions: " + "; ".join(a["action"] for a in recommended_actions(summary)) + "."
        else:
            text = "No failed payments are present in the current dataset."
        return text, context

    if any(word in q for word in ["suspicious", "anomaly", "unusual", "risk"]):
        anomalies = detect_anomalies(df)
        context["anomalies"] = anomalies
        if anomalies:
            first = anomalies[0]
            return (
                f"I found {len(anomalies)} unusual transactions in the current analysis window. "
                f"The highest-scoring example is {first['id']} for {first['currency']} {first['amount']:.2f}. "
                "These are investigation candidates, not automatic fraud decisions.",
                context,
            )
        return "No anomaly candidates were detected with the current model settings.", context

    if any(word in q for word in ["forecast", "future", "next 7", "cash"]):
        forecast = forecast_daily_success_value(df, 7)
        context["forecast"] = forecast
        total = sum(item["predicted_value"] for item in forecast)
        return f"The 7-day forecast estimates approximately {summary['currency']} {total:,.2f} in successful payment value.", context

    if any(word in q for word in ["method", "upi", "card", "netbanking", "wallet"]):
        methods = sorted(summary["method_breakdown"], key=lambda x: x["success_rate"])
        if methods:
            low = methods[0]
            return (
                f"{low['method']} has the lowest observed success rate at {low['success_rate']}% "
                f"across {low['transactions']} transactions. Review its failure reasons before changing routing or UX.",
                context,
            )

    actions = recommended_actions(summary)
    return (
        f"Current success rate is {summary['success_rate']}% across {summary['transactions']} transactions. "
        f"My first recommendation is: {actions[0]['action']} because {actions[0]['why']}",
        context,
    )


def _llm_answer(question: str, context: dict[str, Any]) -> str | None:
    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    model = os.getenv("LLM_MODEL")
    if not all([api_key, base_url, model]):
        return None

    payload = {
        "model": model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are PayPilot AI, a read-only payment analytics assistant. "
                    "Use only the supplied analytics context. Do not claim certainty about fraud. "
                    "Do not initiate, suggest executing, or simulate money movement. "
                    "Give concise, explainable recommendations and mention the evidence used."
                ),
            },
            {"role": "user", "content": f"Question: {question}\nAnalytics context: {context}"},
        ],
        "temperature": 0.2,
    }
    try:
        response = requests.post(
            base_url.rstrip("/") + "/chat/completions",
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        return response.json()["choices"][0]["message"]["content"]
    except Exception:
        return None


def answer(question: str, df) -> dict:
    fallback, context = _deterministic_answer(question, df)
    llm = _llm_answer(question, context)
    response = llm or fallback
    source = "llm+analytics" if llm else "deterministic-analytics"
    record({"type": "assistant_query", "question": question, "response": response, "source": source})
    return {"answer": response, "source": source, "context": context}
