from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "loyabonus"
    mongodb_uri: str = "mongodb://localhost:27017"
    mongodb_db_name: str = "loyabonus"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
