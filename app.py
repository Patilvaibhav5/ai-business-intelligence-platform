import streamlit as st

from ai_sql import generate_sql
from query_runner import run_query
from charts import create_chart
from insights import generate_summary

st.title("AI Powered Business Intelligence Platform")

question = st.text_input(
    "Ask your business question"
)

if st.button("Generate Insights"):

    try:
        sql_query = generate_sql(question)

        st.subheader("Generated SQL")
        st.code(sql_query)

        df = run_query(sql_query)

        st.subheader("Results")
        st.dataframe(df)

        summary = generate_summary(df)

        st.subheader("Business Insights Summary")
        st.success(summary)

        fig = create_chart(df, question)

        if fig:
            st.pyplot(fig)

    except Exception as e:
        st.error(str(e))