'''import plotly.express as px

def create_chart(df):

    columns = df.columns

    if len(columns) >= 2:
        y_col = columns[1]

        try:
            chart_df = df.sort_values(by=y_col, ascending=False)
        except Exception:
            chart_df = df

        fig = px.bar(
            chart_df,
            x=columns[0],
            y=y_col,
            title="AI Generated Insights"
        )

        return fig

    return None'''


import matplotlib.pyplot as plt
import pandas as pd


def create_chart(df, question=""):

    if df.empty:
        return None

    columns = df.columns.tolist()

    numeric_cols = df.select_dtypes(include='number').columns.tolist()

    if len(columns) < 2 or len(numeric_cols) == 0:
        return None

    x_col = columns[0]

    fig, ax = plt.subplots(figsize=(10, 5))

    question = question.lower()

    # PIE CHART
    if "pie" in question:

        y_col = numeric_cols[0]

        ax.pie(
            df[y_col],
            labels=df[x_col],
            autopct='%1.1f%%'
        )

        ax.set_title("Pie Chart")

    # LINE CHART
    elif "line" in question:

        for col in numeric_cols:
            ax.plot(df[x_col], df[col], marker='o', label=col)

        ax.legend()

        ax.set_title("Line Chart")

    # COMPARISON CHART
    elif len(numeric_cols) >= 2:

        df.plot(
            x=x_col,
            y=numeric_cols,
            kind='bar',
            ax=ax
        )

        ax.set_title("Comparison Chart")

    # NORMAL BAR CHART
    else:

        y_col = numeric_cols[0]

        ax.bar(df[x_col], df[y_col])

        ax.set_title("Bar Chart")

    plt.xticks(rotation=45)

    return fig