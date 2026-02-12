# app_3/ingestion/sql_handler.py

from sqlalchemy import text
from app_3.database import engine


def handle_sql(file_path: str):

    with open(file_path, "r", encoding="utf-8") as f:
        sql_script = f.read()

    # Convert MySQL backticks to Postgres
    sql_script = sql_script.replace("`", '"')

    with engine.begin() as connection:
        connection.execute(text(sql_script))

    return {"message": "SQL executed successfully"}
