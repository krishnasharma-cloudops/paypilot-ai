from __future__ import annotations

import os

import pandas as pd
import requests
import streamlit as st
from dotenv import load_dotenv

load_dotenv()
API = os.getenv("API_BASE_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(page_title="PayPilot AI", page_icon="💳", layout="wide")
st.title("💳 PayPilot AI")
st.caption("Intelligent Payment & Finance Assistant — explainable insights, anomaly detection and forecasting")


def get(path: str):
    r = requests.get(API + path, timeout=20)
    r.raise_for_status()
    return r.json()


def post(path: str, json=None):
    r = requests.post(API + path, json=json, timeout=30)
    r.raise_for_status()
    return r.json()


try:
    get("/health")
except Exception:
    st.error("API is not reachable. Start it with: uvicorn app.main:app --reload --port 8000")
    st.stop()

page = st.sidebar.radio("Navigate", ["Overview", "Transactions", "Anomalies", "Forecast", "AI Assistant", "Audit"])

if page == "Overview":
    s = get("/api/analytics/summary")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Transactions", s["transactions"])
    c2.metric("Success Rate", f"{s['success_rate']}%")
    c3.metric("Failure Rate", f"{s['failure_rate']}%")
    c4.metric("Successful Value", f"{s['currency']} {s['successful_value']:,.0f}")

    methods = pd.DataFrame(s["method_breakdown"])
    if not methods.empty:
        st.subheader("Payment Method Performance")
        st.dataframe(methods, use_container_width=True)
        st.bar_chart(methods.set_index("method")["success_rate"])

    st.subheader("Recommended Actions")
    for action in s["recommended_actions"]:
        st.info(f"[{action['priority'].upper()}] {action['action']} — {action['why']}")

elif page == "Transactions":
    rows = get("/api/transactions?limit=500")
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

elif page == "Anomalies":
    st.warning("Anomalies are investigation candidates, not automatic fraud decisions.")
    rows = get("/api/analytics/anomalies")["items"]
    if rows:
        st.dataframe(pd.DataFrame(rows), use_container_width=True, hide_index=True)
    else:
        st.success("No anomaly candidates detected.")

elif page == "Forecast":
    days = st.slider("Forecast days", 1, 30, 7)
    rows = get(f"/api/analytics/forecast?days={days}")["items"]
    df = pd.DataFrame(rows)
    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])
        st.line_chart(df.set_index("date")["predicted_value"])
        st.dataframe(df, use_container_width=True, hide_index=True)

elif page == "AI Assistant":
    st.caption("Read-only assistant. It explains and prioritizes; it never moves money.")
    question = st.text_input("Ask a payment or finance question", "Why are payments failing?")
    if st.button("Ask PayPilot", type="primary"):
        response = post("/api/assistant/query", {"question": question})
        st.success(response["answer"])
        st.caption(f"Response source: {response['source']}")
        with st.expander("Evidence used"):
            st.json(response["context"])

elif page == "Audit":
    items = get("/api/audit?limit=100")["items"]
    if items:
        st.dataframe(pd.DataFrame(items), use_container_width=True, hide_index=True)
    else:
        st.info("No assistant queries recorded yet.")
