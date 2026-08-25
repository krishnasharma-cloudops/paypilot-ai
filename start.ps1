$ErrorActionPreference = "Stop"
if (!(Test-Path ".venv")) { python -m venv .venv }
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
if (!(Test-Path "data/sample_transactions.csv")) { python scripts/seed_data.py }
Write-Host "Start API in this terminal: uvicorn app.main:app --reload --port 8000"
Write-Host "Then open a second terminal and run: streamlit run frontend/dashboard.py"
