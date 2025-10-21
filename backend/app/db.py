import os
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

DB_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")

# Use synchronous engine for simplicity; aiosqlite is for async but SQLAlchemy async requires more setup.
# Here we keep it simple with a sync engine and run blocking calls in threadpool only when needed.
DB_URL_SYNC = os.getenv("DATABASE_URL_SYNC", "sqlite:///./app.db")
engine = create_engine(DB_URL_SYNC, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
