# app_3/ingestion/schema.py

from sqlalchemy import String, Integer, Float, DateTime, Boolean
import pandas as pd


def generate_schema(df: pd.DataFrame):

    schema = {}

    for col, dtype in df.dtypes.items():

        if pd.api.types.is_integer_dtype(dtype):
            schema[col] = Integer

        elif pd.api.types.is_float_dtype(dtype):
            schema[col] = Float

        elif pd.api.types.is_bool_dtype(dtype):
            schema[col] = Boolean

        elif pd.api.types.is_datetime64_any_dtype(dtype):
            schema[col] = DateTime

        else:
            schema[col] = String(255)

    return schema
