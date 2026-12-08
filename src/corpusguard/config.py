from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    """Application settings. Environment variables override .env; .env overrides defaults."""

    model_config = SettingsConfigDict(
        env_file = ".env",
        env_file_encoding = "utf-8",
        extra = "ignore",
        case_sensitive = False,
    )

    #LLM provider settings
    nvidia_api_key: SecretStr
    llm_base_url: str = "https://integrate.api.nvidia.com/v1"
    llm_rpm_budget: int = 36
    llm_max_retries: int = 5
    llm_timeout_seconds: int = 60
    llm_call_budget: int = 600

    #models 
    model_classify: str = "google/gemma-3-12b-it"
    model_extract: str = "z-ai/glm-5.3-flash"
    model_summarize: str = "z-ai/glm-5.3-flash"
    model_verify: str = "deepseek/deepseek-v4-flash-0731"
    model_answer: str = "deepseek/deepseek-v4-flash-0731"
    

    #local models
    embed_model: str = "BAAI/bge-m3"
    rerank_model: str = "BAAI/bge-reranker-v2-m3"
    embed_device: str = "cpu"

    #database settings
    postgres_host: str = "localhost"
    postgres_port: int = 5432
    postgres_database: str = "corpusguard"
    postgres_user: str = "corpusguard"
    postgres_password: SecretStr = SecretStr("corpusguard")
    redis_url: str = "redis://localhost:6379/0"

    #Pipeline behavior
    clause_min_tokens: int = 60
    clause_max_tokens: int = 250
    extract_batch_size: int = 10
    conflict_max_candidates: int = 500

    @property
    def dsn(self) -> str:
        pw = self.postgres_password.get_secret_value()
        return (
            f"postgresql+psycopg://{self.postgres_user}:{pw}"
            f"@{self.postgres_host}:{self.postgres_port}/{self.postgres_database}"
        )

@lru_cache
def get_settings() -> Settings:
    return Settings()