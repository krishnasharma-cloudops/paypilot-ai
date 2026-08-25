# AI / ML Design

## Where AI is used meaningfully

### Anomaly detection
An Isolation Forest models unusual combinations of transaction amount, hour, payment method and failure status. Results are presented as investigation candidates rather than fraud labels.

### Forecasting
A linear regression baseline forecasts future daily successful payment value. It is intentionally simple and interpretable for a small demo dataset.

### Natural-language assistant
The assistant first builds a verified analytics context. If an OpenAI-compatible LLM is configured, the model receives only that context plus a safety instruction. If it is unavailable, deterministic intent handling answers the same categories of questions.

## What AI does not do

- It does not move money.
- It does not auto-block customers.
- It does not claim an anomaly is fraud.
- It does not invent payment data.
- It does not hide the evidence used for a recommendation.

## Why this approach

For financial workflows, reliability and explainability matter more than maximizing model complexity. PayPilot uses ML where pattern detection helps and rules where deterministic logic is more appropriate.
