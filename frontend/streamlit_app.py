import json
import requests
import streamlit as st
API = st.sidebar.text_input("API base URL", "http://localhost:8000")
st.title("Earned Media Intelligence Engine")
st.info("This tool supports human-led media research and pitch strategy. It does not guarantee coverage and should not be used for automated spam outreach.")
st.write("Use the pages in the sidebar to set up clients, import articles, run analysis, and generate pitch cards.")
try:
    st.json(requests.get(f"{API}/health", timeout=3).json())
except Exception:
    st.warning("Start the FastAPI backend with: uvicorn app.main:app --reload --app-dir backend")
