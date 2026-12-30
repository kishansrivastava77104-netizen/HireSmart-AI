import os

import httpx
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="HireSmart AI", layout="wide")
st.title("HireSmart AI")
st.write("Early setup for resume screening and candidate ranking.")

try:
    res = httpx.get(f"{API_URL}/health", timeout=3)
    res.raise_for_status()
    data = res.json()
    st.success(f"API is up (v{data['version']})")
except httpx.HTTPError:
    st.warning("Can't reach the backend right now. Run `uvicorn backend.main:app --reload` first.")
