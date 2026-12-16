import pytest

from app import create_app
from app.dev_context import (
    DevelopmentContextError,
    ensure_project_access,
)


def test_development_context_success(monkeypatch):
    monkeypatch.setenv("GETBM_ENV", "development")
    monkeypatch.setenv("GETBM_DEV_USER_ID", "dev001")
    monkeypatch.setenv("GETBM_DEV_USER_NAME", "Igor")

    monkeypatch.setenv(
        "GETBM_DEV_PROJECTS",
        '[{"id":"projeto_a","role":"PO"},'
        '{"id":"projeto_b","role":"BA"}]'
    )

    monkeypatch.setenv(
        "GETBM_DEV_DEFAULT_PROJECT_ID",
        "projeto_a"
    )

    app = create_app()
    response = app.test_client().get("/api/dev/context")

    assert response.status_code == 200

    data = response.get_json()

    assert data["user"]["id"] == "dev001"
    assert data["user"]["name"] == "Igor"

    assert data["default_project_id"] == "projeto_a"

    assert data["projects"] == [
        {"id": "projeto_a", "role": "PO"},
        {"id": "projeto_b", "role": "BA"},
    ]

def test_development_context_blocked_in_production(monkeypatch):
    monkeypatch.setenv("GETBM_ENV", "production")

    app = create_app()
    response = app.test_client().get("/api/dev/context")

    assert response.status_code == 403

    assert response.get_json() == {
        "error": "Contexto de desenvolvimento indisponível."
    }

def test_development_context_missing_user_name(monkeypatch):
    monkeypatch.setenv("GETBM_ENV", "development")
    monkeypatch.setenv("GETBM_DEV_USER_ID", "dev001")
    monkeypatch.setenv("GETBM_DEV_USER_NAME", "")

    app = create_app()
    response = app.test_client().get("/api/dev/context")

    assert response.status_code == 403

    assert response.get_json() == {
        "error": "Contexto de desenvolvimento indisponível."
    }

def test_project_access_denied(monkeypatch):
    monkeypatch.setenv("GETBM_ENV", "development")
    monkeypatch.setenv("GETBM_DEV_USER_ID", "dev001")
    monkeypatch.setenv("GETBM_DEV_USER_NAME", "Igor")

    monkeypatch.setenv(
        "GETBM_DEV_PROJECTS",
        '[{"id":"projeto_a","role":"PO"},'
        '{"id":"projeto_b","role":"BA"}]'
    )

    monkeypatch.setenv(
        "GETBM_DEV_DEFAULT_PROJECT_ID",
        "projeto_a"
    )

    with pytest.raises(
        DevelopmentContextError,
        match="Acesso ao Projeto não permitido."
    ):
        ensure_project_access("projeto_c")

def test_operational_context_blocked(monkeypatch):
    monkeypatch.setenv("GETBM_ENV", "production")

    app = create_app()

    app.add_url_rule(
        "/api/test-operational",
        "test_operational",
        lambda: {"status": "ok"}
    )

    response = app.test_client().get("/api/test-operational")

    assert response.status_code == 403

    assert response.get_json() == {
        "error": "Contexto operacional indisponível."
    }