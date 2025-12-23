from typing import List
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Task Management System"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "YOUR_SECRET_KEY_CHANGE_ME"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    BACKEND_CORS_ORIGINS: List[str] = ["http://localhost", "http://localhost:3000", "http://localhost:8000"]

    # Database
    # Default to PostgreSQL
    SQLALCHEMY_DATABASE_URI: str = "postgresql://postgres:postgres@localhost:5432/taskdb"

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
