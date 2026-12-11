
from app.config import (
    APP_NAME,
    APP_ENV,
    LOG_LEVEL,
    LLM_PROVIDER,
    BASE_DIR,
    get_project_info,
)


def test_configuration_values_are_available():
    assert APP_NAME
    assert APP_ENV
    assert LOG_LEVEL
    assert LLM_PROVIDER


def test_project_directory_exists():
    assert BASE_DIR.exists()
    assert BASE_DIR.is_dir()


def test_get_project_info():
    info = get_project_info()

    assert isinstance(info, dict)
    assert info["app_name"] == APP_NAME
    assert info["environment"] == APP_ENV
    assert info["llm_provider"] == LLM_PROVIDER
