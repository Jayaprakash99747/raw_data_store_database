from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import MetaData
from .config import settings

# Sync (for Pandas / ETL)
engine = create_engine(
    settings.DATABASE_URL_SYNC,
    pool_pre_ping=True
)

# Async (for FastAPI)
async_engine = create_async_engine(
    settings.DATABASE_URL_ASYNC,
    pool_pre_ping=True
)

metadata = MetaData()

