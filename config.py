from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    bot_token: str
    backend_url: str
    api_key: str

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()