
import streamlit as st
import json
from core.pipeline import run_pipeline

st.set_page_config(page_title="Pulse – Page Module Extraction Agent", layout="wide")
st.title("Pulse – Page Module Extraction Agent")

url = st.text_input("Enter documentation page URL")

if st.button("Extract Modules"):
    if not url.strip():
        st.warning("Please enter a URL")
    else:
        with st.spinner("Analyzing page structure..."):
            result = run_pipeline(url.strip())

        st.subheader("Extracted Modules & Submodules")
        st.json(result)

        st.download_button(
            "Download JSON",
            data=json.dumps(result, indent=2),
            file_name="modules.json",
            mime="application/json"
        )
