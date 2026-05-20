from langchain_community.llms import Ollama

llm = Ollama(model="phi3")


def clean_sql(sql_query):

    # Remove markdown
    sql_query = sql_query.replace("```sql", "")
    sql_query = sql_query.replace("```", "")

    # Remove bad phrases
    bad_phrases = [
        "end with",
        "highest sum of",
        "the highest",
        "calculate",
        "this query",
        "returns"
    ]

    for phrase in bad_phrases:
        sql_query = sql_query.replace(phrase, "")

    # Keep only first SQL statement
    if ";" in sql_query:
        sql_query = sql_query.split(";")[0] + ";"

    # Remove line breaks
    sql_query = sql_query.replace("\n", " ")

    return sql_query.strip()


def generate_sql(question):

    prompt = f"""
You are an expert MySQL query generator.

Generate ONLY valid MySQL query.

STRICT RULES:
1. Return ONLY SQL
2. No explanation
3. No comments
4. No markdown
5. Use ONLY valid MySQL syntax

Table name: sales

Columns:
id
product_name
category
sales
profit
order_date
region

Example:
Question: show total sales by category
SQL:
SELECT category, SUM(sales) AS total_sales
FROM sales
GROUP BY category;

Question:
{question}

SQL:
"""

    response = llm.invoke(prompt)

    sql_query = str(response)

    sql_query = clean_sql(sql_query)

    return sql_query