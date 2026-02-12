# # app_3/ingestion/loader.py

# from sqlalchemy import Table, Column, Integer
# from app_3.database import engine, metadata


# def load_dataframe(table_name: str, df, schema):

#     # ----------------------------
#     # Create table dynamically
#     # ----------------------------
#     if table_name not in metadata.tables:

#         columns = [
#             Column("id", Integer, primary_key=True, autoincrement=True)
#         ]

#         for col, dtype in schema.items():
#             columns.append(Column(col, dtype))

#         Table(
#             table_name,
#             metadata,
#             *columns,
#             extend_existing=True
#         )

#         metadata.create_all(bind=engine)

#     # ----------------------------
#     # 🔥 IMPORTANT: Pass ENGINE directly
#     # ----------------------------
#     df.to_sql(
#         name=table_name,
#         con=engine,          # ← THIS IS THE FIX
#         if_exists="append",
#         index=False,
#         method="multi",
#         chunksize=1000
#     )
# app_3/ingestion/loader.py

from sqlalchemy import Table, Column, Integer
from app_3.database import engine, metadata


def load_dataframe(table_name: str, df, schema):

    if table_name not in metadata.tables:

        columns = []

        # If 'id' NOT in incoming schema → create auto PK
        if "id" not in schema:
            columns.append(
                Column("id", Integer, primary_key=True, autoincrement=True)
            )

        # Add dynamic columns
        for col, dtype in schema.items():
            columns.append(Column(col, dtype))

        Table(
            table_name,
            metadata,
            *columns,
            extend_existing=True
        )

        metadata.create_all(bind=engine)

    # Insert data
    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="append",
        index=False,
        method="multi",
        chunksize=1000
    )

    return {
        "status": "success",
        "rows_inserted": len(df)
    }
