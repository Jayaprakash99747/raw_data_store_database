# app_3/ingestion/sql_handler.py

import re
import pandas as pd
from app_3.ingestion.loader import load_dataframe
from .schema import generate_schema

def handle_sql_raw(file_path: str):

    with open(file_path, "r", encoding="utf-8") as f:
        sql_text = f.read()

    # ----------------------------
    # 1️⃣ Extract table name
    # ----------------------------
    table_match = re.search(r"INSERT INTO\s+`?(\w+)`?", sql_text, re.IGNORECASE)
    if not table_match:
        raise ValueError("Table name not found in SQL file")

    table_name = table_match.group(1)

    # ----------------------------
    # 2️⃣ Extract columns
    # ----------------------------
    columns_match = re.search(r"\((.*?)\)\s+VALUES", sql_text, re.DOTALL)
    if not columns_match:
        raise ValueError("Columns not found")

    columns_raw = columns_match.group(1)
    columns = [col.strip(" `") for col in columns_raw.split(",")]

    # ----------------------------
    # 3️⃣ Extract values block
    # ----------------------------
    values_match = re.search(r"VALUES\s*(.*);", sql_text, re.DOTALL)
    if not values_match:
        raise ValueError("Values block not found")

    values_block = values_match.group(1)

    rows = re.findall(r"\((.*?)\)", values_block, re.DOTALL)

    if not rows:
        raise ValueError("No row data found in SQL")

    # ----------------------------
    # 4️⃣ Parse rows safely
    # ----------------------------
    parsed_rows = []

    for row in rows:
        parts = re.findall(r"(?:'[^']*'|NULL|[^,]+)", row)

        cleaned = []
        for val in parts:
            val = val.strip()

            if val.upper() == "NULL":
                cleaned.append(None)

            elif val.startswith("'") and val.endswith("'"):
                cleaned.append(val[1:-1])

            else:
                try:
                    cleaned.append(int(val))
                except:
                    try:
                        cleaned.append(float(val))
                    except:
                        cleaned.append(val)

        parsed_rows.append(cleaned)

    # ----------------------------
    # 5️⃣ Create DataFrame
    # ----------------------------
    df = pd.DataFrame(parsed_rows, columns=columns)

    # ----------------------------
    # 6️⃣ Generate schema
    # ----------------------------
    schema = generate_schema(df)

    # ----------------------------
    # 7️⃣ Load
    # ----------------------------
    return load_dataframe(table_name, df, schema)
