# Razorpay AI Builder Application — Suggested Form Content

## Track
Open Track

## Project Name / Title
**PayPilot AI — Intelligent Payment & Finance Assistant**

## One-line Description
An explainable AI copilot that turns payment transaction data into failure diagnosis, anomaly signals, cash-flow forecasts and prioritized next actions for small merchants.

## Problem Statement
Small businesses receive large amounts of payment data but often lack the time and analytical tooling to quickly understand why payments fail, which transactions deserve investigation, how payment methods are performing, and what their near-term cash inflow may look like. Existing dashboards usually expose metrics, but the merchant still has to interpret them manually. PayPilot AI converts raw payment records into explainable insights and bounded recommendations while keeping every financial action read-only and auditable.

## What the Product Does
PayPilot AI ingests Razorpay Test Mode payments or bundled demo data, calculates payment-health metrics, detects unusual transactions using Isolation Forest, forecasts successful payment value, diagnoses failure reasons and provides a natural-language assistant that explains what happened and what to investigate next. All key recommendations expose the analytics context used to produce them.

## Why AI is Meaningful Here
AI is used for pattern detection and decision support rather than as a generic chatbot. The anomaly detector identifies unusual transaction patterns, the forecasting model estimates future successful payment value, and the optional LLM converts verified analytics into an understandable explanation. Deterministic fallbacks make the product usable even if the LLM is unavailable.

## Reliability / Safety
- Read-only: no debit, payout, refund or capture is initiated.
- Anomalies are investigation candidates, never automatic fraud verdicts.
- Missing Razorpay credentials fall back to demo data.
- LLM outages fall back to deterministic analytics.
- Secrets are kept in environment variables.
- Assistant interactions are audit logged.

## GitHub Repository
Use a **public** repository named:

`paypilot-ai`

Suggested URL after upload:

`https://github.com/YOUR_USERNAME/paypilot-ai`

## Architecture Summary
Razorpay Test Mode / Demo CSV → Ingestion → FastAPI → Analytics + ML → Context Builder → Optional LLM / Deterministic Fallback → Streamlit Dashboard + Audit Log.

## What Broke and How I Fixed It
Use your real development experience. A strong version can discuss:

1. Sparse data made forecasting unstable, so I added a minimum-data check and a transparent mean-value fallback.
2. Anomaly detection flagged some legitimate high-value payments, so I added contextual features and changed the output from a fraud label to an investigation score.
3. External AI APIs can be unavailable, so I compute analytics first and use deterministic responses when the LLM fails.
4. Reviewers will not have my Razorpay credentials, so the app includes a demo-data mode and keeps test credentials outside Git.

## 5-Minute Video Flow
- 0:00–0:40: Real merchant problem
- 0:40–1:20: PayPilot solution
- 1:20–2:00: Architecture
- 2:00–3:20: Live product demo
- 3:20–4:10: AI/ML design and explainability
- 4:10–4:40: What broke and fixes
- 4:40–5:00: Impact and next steps

## Before Submitting
- Make the repo public.
- Replace `YOUR_USERNAME` in the README/links.
- Add 6–8 real screenshots to `docs/screenshots/`.
- Run `pytest -q` and capture the passing output.
- If possible, connect Razorpay Test Mode and capture one successful sync.
- Record the 5-minute pitch using the outline in `docs/pitch-script.md`.
- Update `docs/evaluation.md` with your actual measured results.
