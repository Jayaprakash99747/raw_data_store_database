from fastapi import FastAPI
from app_3.api.upload import router


app = FastAPI(title="Dynamic Data Ingestion Platform")


app.include_router(router)