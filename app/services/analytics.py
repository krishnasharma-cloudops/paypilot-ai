from __future__ import annotations

import pandas as pd


def payment_summary(df: pd.DataFrame) -> dict:
    total = len(df)
    success_mask = df["status"].isin(["captured", "authorized", "paid", "success"])
    failure_mask = df["status"].isin(["failed", "failure"])

    successful = int(success_mask.sum())
    failed = int(failure_mask.sum())
    processed_value = float(df.loc[success_mask, "amount"].sum())
    success_rate = round((successful / total * 100), 2) if total else 0.0
    failure_rate = round((failed / total * 100), 2) if total else 0.0

    by_method = (
        df.assign(success=success_mask.astype(int))
        .groupby("method", dropna=False)
        .agg(transactions=("id", "count"), successes=("success", "sum"), value=("amount", "sum"))
        .reset_index()
    )
    by_method["success_rate"] = (by_method["successes"] / by_method["transactions"] * 100).round(2)

    failures = df.loc[failure_mask].copy()
    failure_reasons = (
        failures.assign(reason=failures["error_description"].fillna("Unknown failure"))
        .groupby("reason")
        .size()
        .sort_values(ascending=False)
        .head(10)
        .to_dict()
    )

    return {
        "transactions": total,
        "successful": successful,
        "failed": failed,
        "success_rate": success_rate,
        "failure_rate": failure_rate,
        "successful_value": round(processed_value, 2),
        "currency": str(df["currency"].mode().iloc[0]) if total else "INR",
        "method_breakdown": by_method.to_dict(orient="records"),
        "top_failure_reasons": failure_reasons,
    }


def recommended_actions(summary: dict) -> list[dict]:
    actions: list[dict] = []
    reasons = summary.get("top_failure_reasons", {})
    if reasons:
        top_reason, count = next(iter(reasons.items()))
        actions.append(
            {
                "priority": "high",
                "action": "Investigate the top payment failure reason",
                "why": f"'{top_reason}' appears in {count} failed payments.",
            }
        )

    methods = summary.get("method_breakdown", [])
    if methods:
        weakest = min(methods, key=lambda item: item.get("success_rate", 100))
        actions.append(
            {
                "priority": "medium",
                "action": f"Review the {weakest['method']} payment flow",
                "why": f"It has the lowest observed success rate at {weakest['success_rate']}%.",
            }
        )

    if summary.get("failure_rate", 0) > 15:
        actions.append(
            {
                "priority": "high",
                "action": "Create a failure-rate alert and merchant review",
                "why": f"Observed failure rate is {summary['failure_rate']}%, above the demo threshold of 15%.",
            }
        )

    if not actions:
        actions.append(
            {
                "priority": "low",
                "action": "Continue monitoring payment health",
                "why": "No major issue was detected in the current dataset.",
            }
        )
    return actions
