from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./coveyly.db"  # Use SQLite instead of PostgreSQL
    REDIS_URL: str = "redis://localhost:6379"
    SECRET_KEY: str = "your-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    STRIPE_SECRET_KEY: str = ""
    STRIPE_WEBHOOK_SECRET: str = ""
    STRIPE_PUBLISHABLE_KEY: str = ""
    
    FRONTEND_URL: str = "http://localhost:3000"
    
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "https://*.coveyly.com"
    ]
    
    class Config:
        env_file = ".env"

settings = Settings()
