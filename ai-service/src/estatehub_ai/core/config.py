from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "EstateHub AI Service"
    DEBUG: bool = False

    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-20b"

    CHROMA_PERSIST_DIRECTORY: str = "data/vector_store"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()