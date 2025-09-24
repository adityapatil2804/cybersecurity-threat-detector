from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    assert client.get("/").json()["ok"] is True

def test_ingest_endpoints():
    r1 = client.post("/ingest/log", json={"source":"sys","payload":"AAAAABBBBBCCCCCDDDD@@@###"})
    assert r1.status_code == 200

    r2 = client.post("/check/url", json={"url":"http://bad.xyz/very/long/path?x=1"})
    assert r2.status_code == 200

    r3 = client.post("/ingest/packet", json={"src_ip":"1.1.1.1","dst_ip":"2.2.2.2","bytes":1500,"flags":"SYN"})
    assert r3.status_code == 200
