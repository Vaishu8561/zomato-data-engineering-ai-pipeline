import os
import requests
import numpy as np
import pandas as pd
import streamlit as st
import snowflake.connector
from dotenv import load_dotenv

load_dotenv("../zomato/.env")

EMBEDDING_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen2.5:3b"

OLLAMA_URL = "http://localhost:11434"

NEW_REVIEWS = 500
TOP_K = 5

# Separate cache for Nomic embeddings
CACHE_FILE = "review_embeddings_nomic.parquet"


def read_reviews_from_snowflake():

    conn = snowflake.connector.connect(
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA"),
    )

    try:
        query = f"""
            SELECT REVIEW_ID, CITY, RATING, COMMENT
FROM ZOMATO.STAGING.STG_REVIEWS
SAMPLE (500 ROWS)
        """

        df = conn.cursor().execute(query).fetch_pandas_all()

    finally:
        conn.close()

    df.columns = [col.lower() for col in df.columns]

    return df


def embed(texts):

    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBEDDING_MODEL,
            "input": texts
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embeddings"]


@st.cache_data
def load_reviews():

    if os.path.exists(CACHE_FILE):
        return pd.read_parquet(CACHE_FILE)

    with st.spinner("Loading reviews from Snowflake..."):

        df = read_reviews_from_snowflake()

        df["embedding"] = embed(
            df["comment"].astype(str).tolist()
        )

        df.to_parquet(CACHE_FILE)

    return df


def cosine_similarity(vec_a, vec_b):

    denominator = (
        np.linalg.norm(vec_a) *
        np.linalg.norm(vec_b)
    )

    if denominator == 0:
        return 0

    return np.dot(vec_a, vec_b) / denominator


def find_similar_reviews(question, df):

    question_vector = embed([question])[0]

    scores = []

    for review_vector in df["embedding"]:

        scores.append(
            cosine_similarity(
                question_vector,
                review_vector
            )
        )

    result = df.copy()

    result["score"] = scores

    return result.nlargest(TOP_K, "score")


def ask_llm(question, top_reviews):

    context = ""

    for _, row in top_reviews.iterrows():

        context += (
            f"City: {row['city']}, "
            f"Rating: {row['rating']} stars, "
            f"Review: {row['comment']}\n"
        )

    system_prompt = (
        "You are a Zomato review analysis assistant. "
        "Answer ONLY using the customer reviews provided. "
        "Be concise and clear. "
        "If the reviews do not contain the answer, "
        "say that the available reviews do not provide enough information."
    )

    user_prompt = (
        f"Question: {question}\n\n"
        f"Customer Reviews:\n{context}"
    )

    response = requests.post(
        f"{OLLAMA_URL}/api/chat",
        json={
            "model": CHAT_MODEL,
            "stream": False,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            "options": {
                "temperature": 0.2
            }
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


# Streamlit UI

st.set_page_config(
    page_title="Zomato Review Chatbot",
    page_icon="🍔",
    layout="wide"
)

st.title("🍔 Chat with your Zomato Reviews")

st.caption(
    f"Searching {NEW_REVIEWS} reviews | "
    f"Chat model: {CHAT_MODEL} | "
    f"Embedding model: {EMBEDDING_MODEL}"
)

if st.button("Refresh review cache"):

    if os.path.exists(CACHE_FILE):
        os.remove(CACHE_FILE)

    load_reviews.clear()

    st.rerun()


try:

    review_df = load_reviews()

    st.success(
        f"Successfully loaded {len(review_df)} reviews."
    )

    question = st.text_input(
        "Ask a question about your reviews:",
        placeholder="e.g. What are the most common complaints about delivery?"
    )

    if question:

        with st.spinner("Searching reviews and generating answer..."):

            top_reviews = find_similar_reviews(
                question,
                review_df
            )

            answer = ask_llm(
                question,
                top_reviews
            )

        st.markdown("### Answer")

        st.write(answer)

        with st.expander("Reviews used to build this answer"):

            st.dataframe(
                top_reviews[
                    ["city", "rating", "comment", "score"]
                ],
                hide_index=True
            )

except Exception as e:

    st.error(f"Something went wrong: {e}")
