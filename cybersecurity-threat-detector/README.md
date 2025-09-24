# Cybersecurity Threat Detector

Production‑style **FastAPI** service for **hybrid threat detection**:
- **Network intrusions** (packet anomaly scoring)
- **Phishing/Malware** (URL heuristics)
- **General anomalies** (log entropy score)
- **Persistence** with SQLAlchemy (SQLite by default; **PostgreSQL ready**)
- **Dashboard** via Streamlit to ingest and view alerts
- **Dockerfile + GitHub Actions CI + Pytests**

## Quickstart (Local)
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env

# Run API
uvicorn app.main:app --reload
# Open docs: http://127.0.0.1:8000/docs

# Dashboard (in new terminal)
streamlit run dashboard/streamlit_app.py
```

## Use PostgreSQL (Prod)
Set `DATABASE_URL` in `.env`:
```
DATABASE_URL=postgresql+psycopg2://USER:PASS@HOST:5432/DBNAME
```
On first run, tables auto‑create. (You can add Alembic later for migrations.)

## Endpoints
- `GET /` – health
- `GET /alerts` – list recent alerts
- `POST /ingest/log` – `{source, payload}` → anomaly alert if suspicious
- `POST /check/url` – `{url}` → phishing alert if suspicious
- `POST /ingest/packet` – `{src_ip, dst_ip, bytes, flags}` → intrusion alert if anomalous

## Tests
```bash
pytest -q
```

## Docker
```bash
docker build -t cybersecurity-threat-detector .
docker run -p 8000:8000 --env-file .env cybersecurity-threat-detector
```
