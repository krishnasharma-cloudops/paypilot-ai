# Evaluation Plan

A strong demo should report measurements honestly instead of only showing screenshots.

## Functional checks

- API health endpoint responds successfully.
- Summary transaction count equals source data count.
- Success + failure counts reconcile with transaction statuses.
- Forecast returns the requested number of future days.
- Anomaly endpoint returns scored investigation candidates.
- Assistant includes a response source and evidence context.

## Suggested product metrics to report

When you test the project, fill in real values:

| Metric | Result |
|---|---|
| Dataset size | ___ transactions |
| Payment success rate | ___% |
| Top failure reason | ___ |
| Anomaly candidates | ___ |
| 7-day forecast | INR ___ |
| Pytest result | ___ passed |
| API median response time (optional) | ___ ms |

## Model limitations

- Synthetic/demo data is not representative of all merchants.
- Isolation Forest is unsupervised; precision/recall cannot be claimed without labeled anomaly/fraud ground truth.
- Linear regression is a baseline, not a production cash forecasting model.
- LLM output quality depends on provider/model and should be evaluated separately.
