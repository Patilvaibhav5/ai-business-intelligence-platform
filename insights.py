import pandas as pd


def generate_summary(df):

    if df.empty:
        return "No data available."

    summary = []

    numeric_cols = df.select_dtypes(include='number').columns.tolist()

    # Total records
    summary.append(f"Total records analyzed: {len(df)}")

    # Highest values
    if len(numeric_cols) > 0:

        for col in numeric_cols:

            max_value = df[col].max()
            min_value = df[col].min()
            avg_value = round(df[col].mean(), 2)

            summary.append(
                f"{col} highest value is {max_value}"
            )

            summary.append(
                f"{col} lowest value is {min_value}"
            )

            summary.append(
                f"Average {col} is {avg_value}"
            )

    # Region analysis
    if 'region' in df.columns:

        top_region = (
            df.groupby('region')[numeric_cols[0]]
            .sum()
            .idxmax()
        )

        summary.append(
            f"Top performing region is {top_region}"
        )

    # Product analysis
    if 'product_name' in df.columns:

        top_product = (
            df.groupby('product_name')[numeric_cols[0]]
            .sum()
            .idxmax()
        )

        summary.append(
            f"Top performing product is {top_product}"
        )

    return "\n\n".join(summary)