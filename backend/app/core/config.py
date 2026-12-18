from pathlib import Path
from pydantic_settings import BaseSettings,SettingsConfigDict

PROJECT_ROOT=Path(__file__).resolve().parents[3]

class Settings(BaseSettings):
    APP_NAME:str="Private Search Engine"
    APP_VERSION:str="1.0.0"
    DEBUG:bool=True

    DATABASE_URL:str

    model_config=SettingsConfigDict(
        env_file=PROJECT_ROOT/".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )
settings=Settings()