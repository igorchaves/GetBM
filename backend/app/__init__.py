from flask import Flask, jsonify, request

from .dev_context import (
    DevelopmentContextError,
    load_development_context,
)


def create_app():
    app = Flask(__name__)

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
            load_development_context()

        except DevelopmentContextError:
            return jsonify({
                "error": "Contexto operacional indisponível."
            }), 403

        return None
    return app
