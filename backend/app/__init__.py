import os

from flask import Flask, jsonify, request, session

from .dev_context import (
    DevelopmentContextError,
    load_development_context,
)

def create_app():
    app = Flask(__name__)

    if os.getenv("GETBM_ENV", "").strip().lower() == "development":
        secret_key = os.getenv("GETBM_DEV_SESSION_SECRET", "")

        if not secret_key or len(secret_key) < 32:
            raise RuntimeError(
                "Chave de sessão de desenvolvimento não configurada."
            )

        app.config["SECRET_KEY"] = secret_key

    @app.get("/api/health")
    def health():
        return jsonify({
            "status": "ok",
            "application": "GetBM 2.0",
            "service": "backend"
        })

    @app.get("/api/dev/context")
    def development_context():
        try:
            context = load_development_context()

            return jsonify(context), 200

        except DevelopmentContextError:
            return jsonify({
                "error": "Contexto de desenvolvimento indisponível."
            }), 403

    @app.before_request
    def validate_operational_context():
        if not request.path.startswith("/api/"):
            return None

        if request.path in (
            "/api/health",
            "/api/dev/context",
        ):
            return None

        try:
            context = load_development_context()

            active_project_id = session.get("active_project_id")

            allowed_project_ids = {
                project["id"]
                for project in context["projects"]
            }

            if active_project_id not in allowed_project_ids:
                session.pop("active_project_id", None)

                return jsonify({
                    "error": "Projeto ativo indisponível."
                }), 403

        except DevelopmentContextError:
            if app.secret_key:
                session.pop("active_project_id", None)

            return jsonify({
                "error": "Contexto operacional indisponível."
            }), 403

        return None

    @app.before_request
    def initialize_active_project():
        if request.path != "/api/dev/context":
            return None

        try:
            context = load_development_context()

            allowed_project_ids = {
                project["id"]
                for project in context["projects"]
            }

            active_project_id = session.get("active_project_id")

            if active_project_id not in allowed_project_ids:
                session.pop("active_project_id", None)

                if active_project_id is None:
                    session["active_project_id"] = (
                        context["default_project_id"]
                    )

        except DevelopmentContextError:
            if app.secret_key:
                session.pop("active_project_id", None)
        return None
    return app
