# app_3/ingestion/excel_handler.py

import pandas as pd
from .schema import generate_schema
from .loader import load_dataframe


def handle_excel(file_path: str, table_name: str):

    df = pd.read_excel(file_path)

    df = df.drop_duplicates()
    df.columns = df.columns.str.strip()

    schema = generate_schema(df)

    load_dataframe(table_name, df, schema)

    return {"rows_inserted": len(df)}
