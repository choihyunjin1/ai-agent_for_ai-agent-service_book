from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    openai_api_key: str = ""
    cors_origins: list[str] = ["http://localhost:5173"]
    agent_timeout: int = 60
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
