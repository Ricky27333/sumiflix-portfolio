# SUMIFLIX — Konduri Sumiyonu (Netflix-Themed Python Full-Stack Portfolio)

A Netflix-inspired ("SUMIFLIX") portfolio built with **Python (FastAPI + SQLite)** and **Vanilla JS / CSS / HTML5**, featuring a "Who's Watching?" profile gate, Top Projects carousel with interactive hardware/AIoT simulators, byteXL-verified skills, live search, persistent SQLite **My List** bookmarks & **Endorsements**, and a **Recruiter Inquiry** feed.

## Run Locally
```powershell
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000`.

## Run Tests
```powershell
python -m pytest -v
```

## Deploy on Railway
Configured via `railway.json` and `Procfile` (`uvicorn app.main:app --host 0.0.0.0 --port $PORT`, healthcheck `/api/health`).
