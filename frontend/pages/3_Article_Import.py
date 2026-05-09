import requests, streamlit as st
API=st.sidebar.text_input("API base URL", "http://localhost:8000")
st.title("Article import/search")
file=st.file_uploader("Upload CSV", type="csv")
if file and st.button("Import CSV"):
    st.json(requests.post(f"{API}/articles/import/csv", files={"file": (file.name, file.getvalue(), "text/csv")}, timeout=30).json())
st.subheader("Provider search")
provider=st.selectbox("Provider", ["gdelt","newsapi","rss"])
query=st.text_input("Query")
feeds=st.text_area("RSS feed URLs, one per line")
if st.button("Search/import"):
    payload={"provider":provider,"query":query,"feed_urls":[x.strip() for x in feeds.splitlines() if x.strip()],"limit":25}
    st.json(requests.post(f"{API}/articles/search", json=payload, timeout=60).json())
st.subheader("Imported articles")
st.dataframe(requests.get(f"{API}/articles", timeout=10).json())
