import requests, streamlit as st
API=st.sidebar.text_input("API base URL", "http://localhost:8000")
st.title("Analysis runner and reporter profiles")
if st.button("Analyze articles and generate profiles"):
    st.json(requests.post(f"{API}/analysis/run", json={}, timeout=120).json())
st.json(requests.get(f"{API}/analysis/status", timeout=10).json())
reporters=requests.get(f"{API}/reporters", timeout=10).json()
st.dataframe(reporters)
for r in reporters:
    with st.expander(r["name"]):
        resp=requests.get(f"{API}/reporters/{r['id']}/profile", timeout=10)
        if resp.status_code==200: st.json(resp.json())
        else: st.write("No profile yet.")
