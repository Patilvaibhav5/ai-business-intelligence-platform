import pandas as pd
from db import engine
from sqlalchemy.exc import SQLAlchemyError

def run_query(query):
    try:
        df = pd.read_sql(query, engine)
        return df
    except SQLAlchemyError as e:
        raise RuntimeError(f"Database query failed: {e}") from e
    except Exception as e:
        raise RuntimeError(f"Query failed: {e}") from e