import streamlit as st
from groq_client import evaluate_startup
from tavily_client import get_market_info

st.title("🚀 Startup Idea Validator")

idea = st.text_area("Describe your startup idea")
users = st.text_input("Target users")
market_query = st.text_input("Market research keyword")

if st.button("Validate Idea"):
    with st.spinner("Analyzing..."):
        market_data = get_market_info(market_query)
        result = evaluate_startup(idea, users, market_data)

    st.subheader("Evaluation Result")
    st.write(result)
