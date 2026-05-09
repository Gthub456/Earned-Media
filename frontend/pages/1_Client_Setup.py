import requests, streamlit as st
API=st.sidebar.text_input("API base URL", "http://localhost:8000")
st.title("Client setup")
with st.form("client"):
    data={k: st.text_area(k.replace("_"," ").title()) if k in ["description","target_audience","key_messages","competitors","excluded_topics"] else st.text_input(k.replace("_"," ").title()) for k in ["name","description","website","industry","target_audience","key_messages","competitors","excluded_topics"]}
    if st.form_submit_button("Create client"):
        st.json(requests.post(f"{API}/clients", json=data, timeout=10).json())
st.subheader("Clients")
st.dataframe(requests.get(f"{API}/clients", timeout=10).json())
