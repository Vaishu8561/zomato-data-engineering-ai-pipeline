
import os
import re
import json
import requests
import pandas as pd
import streamlit as st
import snowflake.connector

from dotenv import load_dotenv


# ---------------------------------------
# 1. ENVIRONMENT CONFIGURATION
# ---------------------------------------

load_dotenv("../zomato/.env")

MODEL = "qwen2.5:3b"

OLLAMA_URL = "http://localhost:11434/api/chat"


# ---------------------------------------
# 2. EXAMPLE QUESTIONS
# ---------------------------------------

EXAMPLE_QUESTIONS = [
    "Top 10 cities by GMV",
    "Which cuisine has the most orders?",
    "Average delivery time by city, worst first",
    "Cancel rate by payment method",
    "Count delivered and cancelled orders in Pune on 30 June 2026"
]


# ---------------------------------------
# 3. DATABASE SCHEMA
# ---------------------------------------

SCHEMA = """
Available Snowflake tables:

FCT_ORDERS(
    ORDER_ID,
    ORDER_TIMESTAMP,
    ORDER_DATE,
    CUSTOMER_ID,
    RESTAURANT_ID,
    CITY,
    CUISINE,
    PAYMENT_METHOD,
    ORDER_STATUS,
    IS_DELIVERED,
    ITEMS_COUNT,
    SALES_QTY,
    SUBTOTAL,
    DISCOUNT,
    DELIVERY_FEE,
    GST,
    SALES_AMOUNT,
    CUSTOMER_RATING,
    DELIVERY_TIME_MIN
)

DIM_RESTAURANT(
    RESTAURANT_ID,
    RESTAURANT_NAME,
    CITY,
    CUISINE,
    RATING,
    COST_FOR_TWO
)

DIM_CUSTOMER(
    CUSTOMER_ID,
    CUSTOMER_NAME,
    AGE,
    AGE_SEGMENT,
    GENDER,
    CITY
)

MART_DAILY_CITY_REVENUNE(
    ORDER_DATE,
    CITY,
    ORDERS,
    CANCEL_RATE,
    GMV,
    AOV
)

MART_RESTAURANT_PERFORMANCE(
    RESTAURANT_ID,
    RESTAURANT_NAME,
    CITY,
    CUISINE,
    ORDERS,
    REVENUE,
    AVG_CUSTOMER_RATING,
    CANCEL_RATE
)

MART_DELIVERY_SLA(
    CITY,
    ORDER_HOUR,
    DELIVERED_ORDERS,
    P50_DELIVERY_MIN,
    LATE_RATE
)

Important:
- ORDER_STATUS contains Delivered and Cancelled.
- IS_DELIVERED is BOOLEAN.
- ORDER_DATE is DATE.
- Use exact column names.
"""


# ---------------------------------------
# 4. SYSTEM PROMPT
# ---------------------------------------

SYSTEM_PROMPT = f"""
You are an expert Snowflake SQL generator.

Convert the user's English question into ONE valid
Snowflake SELECT query.

STRICT RULES:

1. Use only the tables and columns listed in SCHEMA.
2. Never invent column names.
3. Use FCT_ORDERS for order-related questions.
4. Use ORDER_STATUS for Delivered and Cancelled orders.
5. Exact status values are 'Delivered' and 'Cancelled'.
6. Use ORDER_DATE for date filtering.
7. Always use YYYY-MM-DD date format.
8. Use CITY for city filtering.
9. Use COUNT(*) for order counts.
10. Use GROUP BY when counting by status.
11. For individual order details, add LIMIT 100.
12. Use bare table names without database prefix.
13. Generate SELECT queries only.
14. Never modify database records.

For delivered and cancelled order counts, use:

SELECT
    ORDER_STATUS,
    COUNT(*) AS TOTAL_COUNT
FROM FCT_ORDERS
WHERE CITY = 'Pune'
  AND ORDER_DATE = '2026-06-30'
  AND ORDER_STATUS IN ('Delivered', 'Cancelled')
GROUP BY ORDER_STATUS;

Return JSON only:

{{"sql": "SELECT ..."}}

SCHEMA:
{SCHEMA}
"""


# ---------------------------------------
# 5. SNOWFLAKE CONNECTION
# ---------------------------------------

@st.cache_resource
def get_connection():

    return snowflake.connector.connect(

        account=os.getenv("SNOWFLAKE_ACCOUNT"),

        user=os.getenv("SNOWFLAKE_USER"),

        password=os.getenv("SNOWFLAKE_PASSWORD"),

        warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),

        database=os.getenv("SNOWFLAKE_DATABASE"),

        schema="MARTS",

        role="DBT_ROLE"
    )


# ---------------------------------------
# 6. GENERATE SQL USING OLLAMA
# ---------------------------------------

def generate_sql(question):

    payload = {

        "model": MODEL,

        "stream": False,

        "format": "json",

        "messages": [

            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },

            {
                "role": "user",
                "content": question
            }

        ],

        "options": {
            "temperature": 0
        }

    }

    response = requests.post(

        OLLAMA_URL,

        json=payload,

        timeout=180

    )

    response.raise_for_status()

    answer = response.json()["message"]["content"]

    result = json.loads(answer)

    sql = result["sql"].strip()

    sql = sql.replace("ZOMATO.MARTS.", "")
    sql = sql.replace("ZOMATO.", "")

    return sql.rstrip(";")


# ---------------------------------------
# 7. SQL SAFETY CHECK
# ---------------------------------------

FORBIDDEN_WORDS = [

    "DROP",
    "DELETE",
    "TRUNCATE",
    "ALTER",
    "UPDATE",
    "INSERT",
    "CREATE",
    "REPLACE",
    "GRANT",
    "REVOKE",
    "MERGE",
    "CALL",
    "COPY"

]


def is_safe(sql):

    sql = sql.strip()

    if not re.match(r"^(SELECT|WITH)\b", sql, re.IGNORECASE):
        return False

    if ";" in sql:
        return False

    if "--" in sql or "/*" in sql:
        return False

    for word in FORBIDDEN_WORDS:

        if re.search(rf"\b{word}\b", sql, re.IGNORECASE):
            return False

    return True


# ---------------------------------------
# 8. RUN SQL QUERY
# ---------------------------------------

def run_query(sql):

    conn = get_connection()

    cursor = conn.cursor()

    try:

        print("GENERATED SQL:", sql)

        cursor.execute(sql)

        return cursor.fetch_pandas_all()

    finally:

        cursor.close()


# ---------------------------------------
# 9. STREAMLIT PAGE
# ---------------------------------------

st.set_page_config(

    page_title="Zomato Text to SQL",

    page_icon="🍽️",

    layout="wide"

)


st.title("🍽️ Chat with your Zomato Data")

st.caption(
    f"Ask in English | {MODEL} converts questions into SQL | Snowflake executes SQL"
)


# ---------------------------------------
# 10. SIDEBAR
# ---------------------------------------

with st.sidebar:

    st.header("Example Questions")

    for q in EXAMPLE_QUESTIONS:

        st.markdown(f"- {q}")

    st.divider()

    st.write("AI Model:", MODEL)

    st.write("Database: Snowflake")

    st.write("Schema: MARTS")


# ---------------------------------------
# 11. USER INPUT
# ---------------------------------------

question = st.text_input(

    "Enter your question here",

    placeholder="Count delivered and cancelled orders in Pune on 30 June 2026"

)


# ---------------------------------------
# 12. GENERATE AND EXECUTE QUERY
# ---------------------------------------

if st.button("Generate SQL and Run"):

    if not question.strip():

        st.warning("Please enter your question.")

    else:

        try:

            with st.spinner("Ollama is generating SQL..."):

                sql = generate_sql(question)


            st.subheader("Generated SQL")

            st.code(sql, language="sql")


            if not is_safe(sql):

                st.error("Unsafe SQL query. Only SELECT queries are allowed.")

            else:

                with st.spinner("Executing query in Snowflake..."):

                    df = run_query(sql)


                st.success(f"{len(df)} rows returned successfully!")

                st.subheader("Query Results")

                st.dataframe(

                    df,

                    hide_index=True,

                    use_container_width=True

                )


                if (

                    len(df.columns) == 2

                    and pd.api.types.is_numeric_dtype(df.iloc[:, 1])

                ):

                    st.subheader("Data Visualization")

                    st.bar_chart(

                        df,

                        x=df.columns[0],

                        y=df.columns[1]

                    )


        except requests.exceptions.ConnectionError:

            st.error(
                "Ollama is not running. Please start Ollama and try again."
            )


        except requests.exceptions.Timeout:

            st.error("Ollama request timed out.")


        except Exception as e:

            st.error(f"Something went wrong: {e}")
