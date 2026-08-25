#!/usr/bin/env bash
set -e
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_data.py
printf '%s\n' 'Start API: uvicorn app.main:app --reload --port 8000'
printf '%s\n' 'Then in another terminal: streamlit run frontend/dashboard.py'
