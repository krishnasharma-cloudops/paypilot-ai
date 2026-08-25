from __future__ import annotations

import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

METHODS = ["upi", "card", "netbanking", "wallet"]
FAILURES = [
    ("BAD_REQUEST_ERROR", "Payment declined by bank"),
    ("GATEWAY_ERROR", "Gateway timeout"),
    ("BAD_REQUEST_ERROR", "Insufficient funds"),
    ("SERVER_ERROR", "Temporary processing error"),
]


def main():
    rows = []
    now = datetime.now(timezone.utc)
    for i in range(420):
        created = now - timedelta(hours=random.randint(0, 24 * 30), minutes=random.randint(0, 59))
        method = random.choices(METHODS, weights=[48, 28, 14, 10], k=1)[0]
        base_failure = {"upi": 0.10, "card": 0.16, "netbanking": 0.13, "wallet": 0.08}[method]
        failed = random.random() < base_failure
        amount = round(float(np.random.lognormal(mean=7.25, sigma=0.72)), 2)

        # Inject a few high-value outliers so anomaly detection has something visible to find.
        if i in {31, 177, 309}:
            amount *= 12

        if failed:
            code, description = random.choice(FAILURES)
            status = "failed"
        else:
            code, description = "", ""
            status = "captured"

        rows.append(
            {
                "id": f"pay_demo_{i:04d}",
                "created_at": created.isoformat(),
                "amount": amount,
                "currency": "INR",
                "status": status,
                "method": method,
                "customer_id": f"cust_{random.randint(1, 90):03d}",
                "error_code": code,
                "error_description": description,
            }
        )

    path = Path("data/sample_transactions.csv")
    path.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).sort_values("created_at").to_csv(path, index=False)
    print(f"Wrote {len(rows)} demo transactions to {path}")


if __name__ == "__main__":
    main()
