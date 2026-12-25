from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_VERSION: str = "1.0.0"
    ENVIRONMENT: str = "dev"  # dev, staging, prod
    APP_NAME: str = "TOC Demo System"
    DEBUG: bool = True    

    DATABASE_URL: str
    postgres_user: str | None = None
    postgres_password: str | None = None
    postgres_db: str | None = None

    FRONTEND_URL: str = "http://localhost:3000"

    class Config:
        env_file = '../.env'


settings = Settings()