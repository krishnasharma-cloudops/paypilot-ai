from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path


def audit_path() -> Path:
    return Path(os.getenv("PAYPILOT_AUDIT_PATH", "data/audit.jsonl"))


def record(event: dict) -> None:
    path = audit_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = {"timestamp": datetime.now(timezone.utc).isoformat(), **event}
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, ensure_ascii=False) + "\n")


def read(limit: int = 100) -> list[dict]:
    path = audit_path()
    if not path.exists():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()[-limit:]
    return [json.loads(line) for line in reversed(lines) if line.strip()]
