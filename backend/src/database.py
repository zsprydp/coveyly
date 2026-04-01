from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from contextvars import ContextVar
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./coveyly.db")

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

current_tenant = ContextVar('current_tenant', default='public')

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()