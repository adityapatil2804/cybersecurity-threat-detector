from __future__ import annotations
from pydantic import BaseModel
from typing import Dict, Any
from datetime import datetime

class AlertOut(BaseModel):
    id: int
    kind: str
    severity: str
    message: str
    meta: Dict[str, Any]
    created_at: datetime
    class Config:
        from_attributes = True

class LogIn(BaseModel):
    source: str
    payload: str

class UrlIn(BaseModel):
    url: str

class NetPacket(BaseModel):
    src_ip: str
    dst_ip: str
    bytes: int
    flags: str = ""
