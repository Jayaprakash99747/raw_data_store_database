# app_3/ingestion/dispatcher.py

import os

from .csv_handler import handle_csv
from .excel_handler import handle_excel
from .json_handler import handle_json
from .sql_handler import handle_sql
from .raw_data_handler import handle_sql_raw

def dispatch_file(file_path: str, table_name: str):

    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".csv":
        return handle_csv(file_path, table_name)

    elif ext in [".xlsx", ".xls"]:
        return handle_excel(file_path, table_name)

    elif ext == ".json":
        return handle_json(file_path, table_name)

    elif ext == ".sql":
        # if table_name:
        #     return handle_sql(file_path)
        # else:
        return handle_sql_raw(file_path)

    else:
        raise ValueError(f"Unsupported file type: {ext}")
