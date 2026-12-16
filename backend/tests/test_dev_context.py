import pytest

from app import create_app
from app.dev_context import (
    DevelopmentContextError,
    ensure_project_access,
)


@pytest.fixture(autouse=True)
def configure_test_session_secret(monkeypatch):
    monkeypatch.setenv(
        "GETBM_DEV_SESSION_SECRET",
        "getbm-test-session-secret-not-for-production"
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

def test_initial_active_project(monkeypatch):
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
    client = app.test_client()

    response = client.get("/api/dev/context")

    assert response.status_code == 200

    with client.session_transaction() as session:
        assert session["active_project_id"] == "projeto_a"

def test_active_project_persists_between_requests(monkeypatch):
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
    client = app.test_client()

    first = client.get("/api/dev/context")
    second = client.get("/api/dev/context")

    assert first.status_code == 200
    assert second.status_code == 200

    with client.session_transaction() as session:
        assert session["active_project_id"] == "projeto_a"

def test_active_project_revoked(monkeypatch):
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

    app.add_url_rule(
        "/api/test-operational",
        "test_operational_revoked",
        lambda: {"status": "ok"}
    )

    client = app.test_client()

    initial_response = client.get("/api/dev/context")
    assert initial_response.status_code == 200

    # Simula a revogação do acesso ao Projeto A.
    monkeypatch.setenv(
        "GETBM_DEV_PROJECTS",
        '[{"id":"projeto_b","role":"BA"}]'
    )

    monkeypatch.setenv(
        "GETBM_DEV_DEFAULT_PROJECT_ID",
        "projeto_b"
    )

    response = client.get("/api/test-operational")

    assert response.status_code == 403

    assert response.get_json() == {
        "error": "Projeto ativo indisponível."
    }

    with client.session_transaction() as session:
        assert "active_project_id" not in session