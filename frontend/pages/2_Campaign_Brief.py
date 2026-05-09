import requests, streamlit as st
API=st.sidebar.text_input("API base URL", "http://localhost:8000")
st.title("Campaign brief setup")
clients=requests.get(f"{API}/clients", timeout=10).json()
client_map={c['name']: c['id'] for c in clients}
with st.form("campaign"):
    selected=st.selectbox("Client", list(client_map) or ["Create a client first"])
    data={"client_id": client_map.get(selected, 0), "name": st.text_input("Name"), "objective": st.text_area("Objective"), "topic_keywords": st.text_area("Topic keywords"), "competitors": st.text_area("Competitors"), "target_outlets": st.text_area("Target outlets"), "target_geographies": st.text_input("Target geographies")}
    if st.form_submit_button("Create campaign") and data["client_id"]:
        st.json(requests.post(f"{API}/campaigns", json=data, timeout=10).json())
st.dataframe(requests.get(f"{API}/campaigns", timeout=10).json())
