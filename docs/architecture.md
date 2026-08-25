# Architecture

## Design goal

PayPilot AI is designed as a read-only intelligence layer for payment data. It separates ingestion, deterministic analytics, ML and natural-language narration so a failure in one component does not take down the whole product.

```mermaid
flowchart TB
    R[Razorpay Test Mode API] --> I[Ingestion]
    C[Demo CSV] --> I
    I --> API[FastAPI]
    API --> A[Analytics]
    API --> M[ML Models]
    A --> X[Context Builder]
    M --> X
    X --> L{LLM configured?}
    L -- Yes --> O[LLM Narration]
    L -- No / Failure --> D[Deterministic Explanation]
    O --> UI[Streamlit UI]
    D --> UI
    O --> AU[(Audit JSONL)]
    D --> AU
```

## Key decisions

### 1. Read-only by design
The assistant analyzes and recommends. It does not capture, refund, transfer or pay out money. This keeps the demo bounded and reduces financial risk.

### 2. Deterministic analytics before generative AI
KPIs, failure counts, anomaly scores and forecasts are computed in code. An optional LLM only explains supplied results. This reduces hallucination risk and makes answers auditable.

### 3. Graceful degradation
- No Razorpay key → bundled demo dataset works.
- Razorpay API failure → existing local data remains available.
- No LLM key or provider outage → deterministic assistant still answers.
- Too little history → forecast falls back to a baseline estimate.

### 4. Explainability
The assistant returns a `source` and `context`. The dashboard exposes the evidence behind a recommendation.
