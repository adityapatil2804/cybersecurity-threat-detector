from __future__ import annotations
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from . import models, schemas
from .ml_intrusion import NetAnomalyDetector
from .ml_phishing import phishing_score
from .ml_anomaly import log_anomaly_score

router = APIRouter()
net_detector = NetAnomalyDetector()  # call .fit(df) when dataset available

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/alerts", response_model=list[schemas.AlertOut])
def list_alerts(db: Session = Depends(get_db)):
    return db.query(models.Alert).order_by(models.Alert.created_at.desc()).limit(200).all()

@router.post("/ingest/log", response_model=schemas.AlertOut | None)
def ingest_log(item: schemas.LogIn, db: Session = Depends(get_db)):
    s = log_anomaly_score(item.payload)
    if s > 0.7:
        alert = models.Alert(kind="anomaly", severity="high", message=f"Log anomaly score={s:.2f}", meta={"source": item.source})
        db.add(alert); db.commit(); db.refresh(alert); return alert
    return None

@router.post("/check/url", response_model=schemas.AlertOut | None)
def check_url(item: schemas.UrlIn, db: Session = Depends(get_db)):
    s = phishing_score(item.url)
    if s >= 0.7:
        alert = models.Alert(kind="phishing", severity="critical", message=f"Suspicious URL score={s:.2f}", meta={"url": item.url})
        db.add(alert); db.commit(); db.refresh(alert); return alert
    return None

@router.post("/ingest/packet", response_model=schemas.AlertOut | None)
def ingest_packet(pkt: schemas.NetPacket, db: Session = Depends(get_db)):
    s = net_detector.score(pkt.__dict__)
    if s > 0.8:
        alert = models.Alert(kind="intrusion", severity="high", message=f"Network anomaly score={s:.2f}", meta=pkt.__dict__)
        db.add(alert); db.commit(); db.refresh(alert); return alert
    return None
