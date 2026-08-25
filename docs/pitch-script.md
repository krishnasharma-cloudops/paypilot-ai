# 5-Minute Pitch Script

## 0:00–0:40 — Problem
“Small merchants see payment dashboards, but turning transaction data into an answer is still manual. When success rate drops, they need to know why, what changed, and what to investigate first.”

## 0:40–1:20 — Product
“PayPilot AI is a read-only payment and finance assistant. It combines payment KPIs, failure analysis, anomaly detection, cash-flow forecasting and an explainable assistant in one workspace.”

## 1:20–2:00 — Architecture
Show the Mermaid diagram in the README. Explain that transaction data comes from Razorpay Test Mode or demo CSV, FastAPI computes analytics/ML, and the optional LLM only narrates verified context.

## 2:00–3:20 — Live demo
1. Open Overview and show success/failure KPIs.
2. Show method performance and top failure reason.
3. Open Anomalies; explain that the system suggests investigation, not automatic fraud classification.
4. Open Forecast.
5. Ask: “Why are payments failing?” and expand the evidence used.

## 3:20–4:10 — AI judgment
Explain why deterministic analytics are separated from the LLM. Emphasize explainability, fallback behavior, audit logging and no money movement.

## 4:10–4:40 — What broke
Use the real issues you encountered. Good examples: sparse forecasting data, anomaly false positives, provider outages, missing Razorpay keys.

## 4:40–5:00 — Impact and next step
“Next I would add webhooks, merchant-specific baselines and a human-approved revenue recovery workflow. The goal is not another chatbot; it is a reliable decision layer for payment operations.”
