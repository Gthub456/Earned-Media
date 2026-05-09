import json, requests, streamlit as st
API=st.sidebar.text_input("API base URL", "http://localhost:8000")
st.title("Recommendations")
camps=requests.get(f"{API}/campaigns", timeout=10).json(); cmap={c['name']: c['id'] for c in camps}
sel=st.selectbox("Campaign", list(cmap) or ["Create a campaign first"])
if st.button("Generate recommendations") and cmap.get(sel):
    st.json(requests.post(f"{API}/recommendations/generate", json={"campaign_brief_id": cmap[sel]}, timeout=120).json())
recs=requests.get(f"{API}/recommendations", timeout=10).json(); st.dataframe(recs)
for r in recs:
    card=json.loads(r.get("score_breakdown_json") or "{}").get("pitch_card", {})
    with st.expander(f"{card.get('reporter_name','Reporter')} — score {r['relevance_score']}"):
        st.json(card)
st.download_button("Download CSV", requests.get(f"{API}/recommendations/export.csv", timeout=10).text, "recommendations.csv")
st.download_button("Download Markdown", requests.get(f"{API}/recommendations/export.md", timeout=10).text, "recommendations.md")
