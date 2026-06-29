import streamlit as st
import pandas as pd
import os
from agent import run_quality_agent
from rules import generate_rules

st.set_page_config(
    page_title="AI Data Quality Agent",
    page_icon="🔍",
    layout="wide"
)

st.title("AI Data Quality Agent")
st.caption("Upload a CSV file — AI will analyze it and generate validation rules.")

# File uploader
uploaded = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded:
    # Save the uploaded file temporarily
    filepath = f"data/{uploaded.name}"
    os.makedirs("data", exist_ok=True)
    with open(filepath, "wb") as f:
        f.write(uploaded.getbuffer())

    # Show the raw data
    df = pd.read_csv(filepath)
    st.subheader("Your data")
    st.dataframe(df, use_container_width=True)

    # Show basic stats
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Rows", len(df))
    col2.metric("Total Columns", len(df.columns))
    col3.metric("Missing Values", int(df.isnull().sum().sum()))

    st.divider()

    # Two action buttons
    col_a, col_b = st.columns(2)

    with col_a:
        if st.button("Run Quality Analysis", use_container_width=True):
            with st.spinner("AI is analyzing your data..."):
                try:
                    analysis = run_quality_agent(filepath)
                    st.subheader("Quality Analysis")
                    st.markdown(analysis)
                except Exception as e:
                    st.error(f"Error: {e}")

    with col_b:
        if st.button("Generate Validation Rules", use_container_width=True):
            with st.spinner("Generating rules..."):
                try:
                    rules = generate_rules(filepath)
                    st.subheader("Validation Rules")
                    for exp in rules["expectations"]:
                        with st.expander(f"📋 {exp['column']} — {exp['rule']}"):
                            st.write(f"**Reason:** {exp['reason']}")
                            if "kwargs" in exp:
                                st.write(f"**Parameters:** {exp['kwargs']}")
                except Exception as e:
                    st.error(f"Error: {e}")

else:
    # Show instructions when no file is uploaded
    st.info("Upload a CSV file above to get started.")
    st.markdown("""
    **What this app does:**
    - Scans your CSV for data quality issues
    - Rates each issue as CRITICAL, WARNING, or INFO
    - Explains problems in plain English
    - Auto-generates validation rules for your data
    """)