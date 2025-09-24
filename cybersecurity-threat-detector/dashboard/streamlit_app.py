import streamlit as st, requests, pandas as pd

st.set_page_config(page_title="Cybersecurity Threat Detector", layout="wide")
st.title("🔐 Cybersecurity Threat Detector")

api = st.text_input("API URL", value="http://127.0.0.1:8000")

col1,col2,col3 = st.columns(3)
with col1:
    st.subheader("Ingest Log")
    src = st.text_input("Source", "syslog")
    payload = st.text_area("Log text")
    if st.button("Send Log"):
        r = requests.post(f"{api}/ingest/log", json={"source": src, "payload": payload})
        st.write(r.json())

with col2:
    st.subheader("Check URL (Phishing)")
    url = st.text_input("URL", "http://example.xyz/login")
    if st.button("Check URL"):
        r = requests.post(f"{api}/check/url", json={"url": url})
        st.write(r.json())

with col3:
    st.subheader("Ingest Packet")
    src_ip = st.text_input("Src IP", "10.0.0.1")
    dst_ip = st.text_input("Dst IP", "10.0.0.2")
    bytes_ = st.number_input("Bytes", 0, 10_000_000, 1500)
    flags = st.text_input("Flags", "SYN")
    if st.button("Send Packet"):
        r = requests.post(f"{api}/ingest/packet", json={"src_ip":src_ip,"dst_ip":dst_ip,"bytes":bytes_,"flags":flags})
        st.write(r.json())

st.subheader("Recent Alerts")
try:
    ra = requests.get(f"{api}/alerts").json()
    st.dataframe(pd.DataFrame(ra))
except Exception as e:
    st.info("Start the API first (uvicorn app.main:app --reload)")
