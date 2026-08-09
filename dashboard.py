import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=api_key)
# Page configuration
st.set_page_config(
    page_title="Think9 Voice",
    page_icon="🧠",
    layout="wide"
)

# Load AI analysis results
data = pd.read_csv("data/analysis_results.csv")

# Calculate basic metrics
total_feedback = len(data)
brand_count = data["brand"].nunique()
negative_feedback = len(
    data[data["sentiment"].str.lower() == "negative"]
)
high_severity = len(
    data[data["severity"].str.lower() == "high"]
)

# Title
st.title("🧠 Think9 Voice")
st.subheader("Central AI Customer Intelligence & Product Quality Hub")

st.write(
    "A centralized intelligence layer that transforms customer feedback "
    "into actionable cross-brand insights."
)

# ==============================
# AI EXECUTIVE INSIGHTS
# ==============================

st.divider()

st.markdown("## 🧠 AI Executive Insights")

if st.button("Generate Executive Insights"):

    high_priority = data[
        (data["severity"].str.lower() == "high") &
        (data["sentiment"].str.lower() == "negative")
    ]

    insight_data = high_priority[
        ["brand", "category", "issue", "recommended_action"]
    ].to_string(index=False)

    with st.spinner("AI is analyzing cross-brand patterns..."):

        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": """
You are the Executive Intelligence Agent for Think9.

Analyze the high-priority customer feedback.

Identify:
1. The most important recurring problem
2. Whether it appears across multiple brands
3. The likely business impact
4. The most important central action
5. One growth opportunity if visible

Be concise and executive-friendly.

Use these headings:

CRITICAL PATTERN
BUSINESS IMPACT
RECOMMENDED CENTRAL ACTION
GROWTH OPPORTUNITY
"""
                },
                {
                    "role": "user",
                    "content": insight_data
                }
            ]
        )

        insight = response.choices[0].message.content

    st.markdown("### 🚨 Executive Analysis")

    st.info(insight)

else:

    st.caption(
        "Click the button to generate an AI-powered cross-brand executive insight."
    )

# KPI section
st.markdown("### 📊 Portfolio Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Feedback Analyzed", total_feedback)

with col2:
    st.metric("Brands Monitored", brand_count)

with col3:
    st.metric("Negative Feedback", negative_feedback)

with col4:
    st.metric("High Severity", high_severity)

# Divider
st.divider()

# Two columns
left, right = st.columns(2)

with left:

    st.markdown("### 😊 Sentiment Distribution")

    sentiment_counts = data["sentiment"].value_counts()

    st.bar_chart(sentiment_counts)

with right:

    st.markdown("### 📦 Issues by Category")

    category_counts = data["category"].value_counts()

    st.bar_chart(category_counts)

# Divider
st.divider()

# High severity issues
st.markdown("### 🚨 High-Priority Customer Issues")

high_priority = data[
    (data["severity"].str.lower() == "high") &
    (data["sentiment"].str.lower() == "negative")
]

if len(high_priority) > 0:

    display_columns = [
        "brand",
        "category",
        "issue",
        "severity",
        "recommended_action"
    ]

    st.dataframe(
        high_priority[display_columns],
        use_container_width=True
    )

else:

    st.success("No high-priority issues detected.")

# Divider
st.divider()

# Brand comparison
st.markdown("### 🏢 Brand-Level Feedback")

brand_summary = (
    data.groupby("brand")
    .agg(
        total_feedback=("feedback", "count"),
        negative_feedback=(
            "sentiment",
            lambda x: (x.str.lower() == "negative").sum()
        ),
        high_severity=(
            "severity",
            lambda x: (x.str.lower() == "high").sum()
        )
    )
    .reset_index()
)

st.dataframe(
    brand_summary,
    use_container_width=True
)

# Footer
st.divider()

st.caption(
    "Think9 Voice — Prototype | AI-native centralized customer intelligence"
)
# ==============================
# HUMAN-IN-THE-LOOP APPROVAL
# ==============================

st.divider()

st.markdown("## 👤 Human Review & Approval")

st.write(
    "AI recommendations require human review before any business action is taken."
)

action_options = [
    "Launch cross-brand packaging investigation",
    "Review bottle cap and sealing design",
    "Strengthen pre-dispatch quality checks",
    "Monitor the issue for further evidence"
]

selected_action = st.selectbox(
    "AI-recommended action",
    action_options
)

st.write("### Review this recommendation")

st.info(
    f"Recommended action: **{selected_action}**"
)

col1, col2 = st.columns(2)

with col1:

    if st.button("✅ Approve Recommendation"):

        st.success(
            "Recommendation approved for human follow-up."
        )

with col2:

    if st.button("❌ Reject Recommendation"):

        st.warning(
            "Recommendation rejected. No automated action will be taken."
        )