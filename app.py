# data/app.py

import streamlit as st
from data.brands import BRAND_DATA
from kiro.agents import ComparisonAgent

# Initialize the agent
agent = ComparisonAgent()

st.title("🔍 Tech Comparison Tool")

# Dropdowns for selecting brands
brands = list(BRAND_DATA.keys())
brand1 = st.selectbox("Select first brand", brands)
brand2 = st.selectbox("Select second brand", brands, index=1)

if st.button("Compare"):
    if brand1 == brand2:
        st.warning("Please select two different brands!")
    else:
        comparison = agent.compare(brand1, brand2)

        # Show each brand's info and generated analysis
        for brand in (brand1, brand2):
            info = comparison[brand]
            st.subheader(brand)
            st.write("**Popular Models:**", ", ".join(info.get("popular_models", [])))
            st.write("**Price Range:**", info.get("price_range", "N/A"))
            st.write("**Strengths & Focus Areas:**", info.get("strengths", "N/A"))

            pros = info.get("pros", [])
            cons = info.get("cons", [])
            trade_hints = info.get("tradeoff_hints", [])

            if pros:
                st.write("**Pros:**", "; ".join(pros))
            if cons:
                st.write("**Cons:**", "; ".join(cons))
            if trade_hints:
                st.write("**Tradeoff Hints:**", "; ".join(trade_hints))

        # Overall tradeoff explanation
        overall = comparison.get("tradeoff_explanation")
        if overall:
            st.markdown("---")
            st.header("Tradeoff Summary")
            st.write(overall)
