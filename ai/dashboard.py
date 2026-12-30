import os
import pandas as pd
import streamlit as st
import snowflake.connector
from dotenv import load_dotenv

load_dotenv("../zomato/.env")

st.set_page_config(
    page_title="Zomato Analytics",
    page_icon="🍔",
    layout="wide"
)

st.title("🍔 Zomato Analytics Dashboard")
st.write("Business Analytics & AI Review Insights")

# Snowflake connection
@st.cache_resource
def get_connection():
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA")
    )

# Fetch AI reviews
@st.cache_data(ttl=60)
def get_reviews():
    conn = get_connection()

    query = """
        SELECT
            REVIEW_ID,
            SENTIMENT_LABEL,
            SENTIMENT_SCORE,
            TOPIC,
            KEY_ISSUE
        FROM ZOMATO.AI.REVIEW_ENRICHED
    """

    cursor = conn.cursor()
    try:
        cursor.execute(query)
        rows = cursor.fetchall()

        columns = [
            "REVIEW_ID",
            "SENTIMENT_LABEL",
            "SENTIMENT_SCORE",
            "TOPIC",
            "KEY_ISSUE"
        ]

        return pd.DataFrame(rows, columns=columns)

    finally:
        cursor.close()


# Dashboard
try:
    df = get_reviews()

    if df.empty:
        st.warning("No enriched reviews available.")
    else:

        # KPI Cards
        total = len(df)
        positive = (df["SENTIMENT_LABEL"] == "positive").sum()
        negative = (df["SENTIMENT_LABEL"] == "negative").sum()
        neutral = (df["SENTIMENT_LABEL"] == "neutral").sum()

        st.subheader("Customer Sentiment Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Reviews", total)
        col2.metric("Positive Reviews", int(positive))
        col3.metric("Negative Reviews", int(negative))
        col4.metric("Neutral Reviews", int(neutral))

        # Sentiment Chart
        st.subheader("Sentiment Distribution")

        sentiment = df["SENTIMENT_LABEL"].value_counts()

        st.bar_chart(sentiment)

        # Topic Analysis
        st.subheader("Customer Complaint Categories")

        topics = df["TOPIC"].value_counts()

        st.bar_chart(topics)

        # Average sentiment score
        st.subheader("Average Sentiment Score")

        avg_score = df["SENTIMENT_SCORE"].mean()

        st.metric("Average Score", round(avg_score, 2))

        # Review Details
        st.subheader("AI Review Insights")

        st.dataframe(df, use_container_width=True)

except Exception as e:
    st.error(f"Dashboard error: {e}")
