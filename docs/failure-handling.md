# Failure Handling — What Broke and How It Was Fixed

Use this document as a template, then replace examples with the exact failures you observe while building/testing.

## 1. Forecast instability with sparse history

**Observed problem:** A trend model can produce unstable predictions when only one or two historical days exist.

**Fix:** PayPilot checks the amount of history. With fewer than three daily observations it uses the recent mean as a transparent fallback rather than pretending the regression is reliable.

## 2. Large legitimate payments flagged as anomalies

**Observed problem:** Unsupervised anomaly detection can flag unusual but legitimate high-value payments.

**Fix:** The model uses more context than amount alone and the UI labels results as “investigation candidates”. No transaction is blocked automatically.

## 3. External LLM unavailable

**Observed problem:** AI APIs can fail because of missing keys, rate limits or network issues.

**Fix:** Analytics are computed locally first. The assistant automatically falls back to deterministic explanations if the LLM is unavailable.

## 4. Razorpay credentials unavailable or invalid

**Observed problem:** A reviewer cloning the repo will not have the developer's Razorpay keys.

**Fix:** Demo data is bundled. Razorpay integration is optional and errors are returned clearly without breaking the rest of the product.

## 5. Secret leakage risk

**Observed problem:** API secrets must never appear in a public GitHub repository.

**Fix:** Credentials live in `.env`, `.env` is git-ignored, and only `.env.example` is committed.
