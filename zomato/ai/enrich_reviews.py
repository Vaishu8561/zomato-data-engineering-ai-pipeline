import os
import json
import urllib.request
import snowflake.connector
from dotenv import load_dotenv

load_dotenv()

MODEL = "qwen2.5:3b"
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://host.docker.internal:11434")
SAMPLE_N = int(os.getenv("SAMPLE_N", "5"))

TOPICS = ["food quality", "delivery", "pricing", "service", "packaging", "other"]

SYSTEM_PROMPT = f"""
You classify customer reviews for a food delivery app.

Return only valid JSON with these fields:
- sentiment_label: positive, negative, or neutral
- sentiment_score: a number between -1.0 and 1.0
- topic: exactly one of {TOPICS}
- key_issue: a short phrase of 6 words or less describing the main issue.
  If there is no issue, return null.

Example:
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
        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE", "ZOMATO_WH"),
        database=os.getenv("SNOWFLAKE_DATABASE", "ZOMATO"),
        schema=os.getenv("SNOWFLAKE_SCHEMA", "RAW"),
        role=os.getenv("SNOWFLAKE_ROLE", "DBT_ROLE"),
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
    payload = {
        "model": MODEL,
        "stream": False,
        "format": "json",
        "options": {"temperature": 0},
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": str(comment or "")}
        ]
    }

    request = urllib.request.Request(
        f"{OLLAMA_URL}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    labels = json.loads(result["message"]["content"])

    sentiment = str(labels["sentiment_label"]).lower()
    topic = str(labels["topic"]).lower()
    score = float(labels["sentiment_score"])
    key_issue = labels.get("key_issue")

    if sentiment not in ["positive", "negative", "neutral"]:
        raise ValueError(f"Invalid sentiment: {sentiment}")

    if topic not in TOPICS:
        raise ValueError(f"Invalid topic: {topic}")

    if not -1.0 <= score <= 1.0:
        raise ValueError(f"Invalid sentiment score: {score}")

    if key_issue is not None:
        key_issue = " ".join(str(key_issue).split()[:6])

    return {
        "sentiment_label": sentiment,
        "sentiment_score": score,
        "topic": topic,
        "key_issue": key_issue
    }

def save_results(cursor, results):
    if not results:
        print("No results to save.")
        return

    print(f"Saving {len(results)} enriched reviews to Snowflake...")

    cursor.executemany("""
        INSERT INTO ZOMATO.AI.REVIEW_ENRICHED
            (REVIEW_ID, SENTIMENT_LABEL, SENTIMENT_SCORE, TOPIC, KEY_ISSUE, MODEL)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, results)

def main():
    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        create_output_table(cursor)
        reviews = get_reviews_to_enrich(cursor)

        if not reviews:
            print("No new reviews to enrich.")
            return

        print(f"Enriching {len(reviews)} reviews using Ollama ({MODEL})...")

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

            except Exception as error:
                print(f"Error for review {review_id}: {error}")

        save_results(cursor, results)
        conn.commit()

        print(f"Successfully saved {len(results)} enriched reviews.")

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()

if __name__ == "__main__":
    main()
