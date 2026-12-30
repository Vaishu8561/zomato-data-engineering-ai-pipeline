import os
import json
import requests
import snowflake.connector
from dotenv import load_dotenv

load_dotenv("../zomato/.env")

MODEL = "qwen2.5:3b"
OLLAMA_URL = "http://localhost:11434/api/chat"

SAMPLE_N = 5
TOPICS = ["food quality", "delivery", "pricing", "service", "packaging", "other"]

SYSTEM_PROMPT = f"""
You classify customer reviews for a food delivery app.

Return:
- sentiment_label: positive, negative, or neutral
- sentiment_score: a number between -1.0 and 1.0
- topic: one of {TOPICS}
- key_issue: a short phrase of 6 words or less, or null

Return valid JSON in this exact format:
{{
    "sentiment_label": "positive",
    "sentiment_score": 0.8,
    "topic": "food quality",
    "key_issue": null
}}
"""


def get_connection():
    return snowflake.connector.connect(
        user=os.getenv("SNOWFLAKE_USER"),
        password=os.getenv("SNOWFLAKE_PASSWORD"),
        account=os.getenv("SNOWFLAKE_ACCOUNT"),
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
        database=os.getenv("SNOWFLAKE_DATABASE"),
        schema=os.getenv("SNOWFLAKE_SCHEMA"),
    )


def create_output_table(cursor):
    cursor.execute("CREATE SCHEMA IF NOT EXISTS ZOMATO.AI")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ZOMATO.AI.REVIEW_ENRICHED (
            REVIEW_ID STRING,
            SENTIMENT_LABEL STRING,
            SENTIMENT_SCORE FLOAT,
            TOPIC STRING,
            KEY_ISSUE STRING,
            MODEL STRING,
            ENRICHED_AT TIMESTAMP_LTZ DEFAULT CURRENT_TIMESTAMP()
        )
    """)


def get_reviews_to_enrich(cursor):
    cursor.execute(f"""
        SELECT REVIEW_ID, COMMENT
        FROM ZOMATO.RAW.REVIEWS
        WHERE REVIEW_ID NOT IN (
            SELECT REVIEW_ID FROM ZOMATO.AI.REVIEW_ENRICHED
        )
        LIMIT {SAMPLE_N}
    """)
    return cursor.fetchall()


def classify_review(comment):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "stream": False,
            "format": "json",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": str(comment)}
            ],
            "options": {"temperature": 0}
        },
        timeout=180
    )

    response.raise_for_status()
    answer = response.json()["message"]["content"]
    return json.loads(answer)


def save_results(cursor, results):
    print(f"Saving {len(results)} enriched reviews to Snowflake...")

    cursor.executemany(
        """
        INSERT INTO ZOMATO.AI.REVIEW_ENRICHED
            (REVIEW_ID, SENTIMENT_LABEL, SENTIMENT_SCORE,
             TOPIC, KEY_ISSUE, MODEL)
        VALUES (%s, %s, %s, %s, %s, %s)
        """,
        results,
    )


def main():
    conn = get_connection()

    try:
        cursor = conn.cursor()

        create_output_table(cursor)
        reviews = get_reviews_to_enrich(cursor)

        if not reviews:
            print("No new reviews to enrich.")
            return

        print(f"Enriching {len(reviews)} reviews...")

        results = []

        for review_id, comment in reviews:
            print(f"Classifying review {review_id}...")

            try:
                labels = classify_review(comment)

                print(f"Labels: {labels}")

                results.append((
                    review_id,
                    labels["sentiment_label"],
                    labels["sentiment_score"],
                    labels["topic"],
                    labels["key_issue"],
                    MODEL
                ))

            except Exception as e:
                print(f"Error for review {review_id}: {e}")

        if results:
            save_results(cursor, results)
            conn.commit()

        print(f"Saved {len(results)} enriched reviews to Snowflake.")

    finally:
        conn.close()


if __name__ == "__main__":
    main()
