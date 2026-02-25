from pydantic_settings import BaseSettings, SettingsConfigDict
from pathlib import Path


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=str(Path(__file__).resolve().parents[1] / ".env"),
        extra="ignore",
    )

    supabase_url: str
    supabase_service_role_key: str

    llm_provider: str = "openai_compatible"  # openai_compatible | gemini
    llm_base_url: str = "https://api.openai.com/v1"
    llm_api_key: str
    llm_model: str = "gpt-4o-mini"

    # Optional: if using Gemini, you can set GEMINI_MODEL to override llm_model
    gemini_model: str | None = None

    cors_allow_origins: str = "*"


settings = Settings()
