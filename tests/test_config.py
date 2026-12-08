import pytest
from pydantic import ValidationError 

from corpusguard.config import Settings 

def test_defaults_when_only_key_is_set(monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", "nvapi-test")
    s = Settings(_env_file=None)
    assert s.llm_rpm_budget == 36
    assert s.llm_base_url == "https://integrate.api.nvidia.com/v1"
    assert s.clause_max_tokens == 250

def test_missing_api_key_raises(monkeypatch):
    monkeypatch.delenv("NVIDIA_API_KEY", raising=False)
    with pytest.raises(ValidationError):
        Settings(_env_file=None)

def test_env_overrides_defaults(monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", "nvapi-test")
    monkeypatch.setenv("LLM_RPM_BUDGET", "10")
    assert Settings(_env_file=None).llm_rpm_budget == 10

def test_dsn_is_build_from_parts(monkeypatch):
    monkeypatch.setenv("NVIDIA_API_KEY", "nvapi-test")
    monkeypatch.setenv("POSTGRES_PASSWORD","dummy-pw")
    monkeypatch.setenv("POSTGRES_HOST", "db.internal")
    s = Settings(_env_file=None)
    assert s.dsn == "postgresql+psycopg://corpusguard:dummy-pw@db.internal:5432/corpusguard"
