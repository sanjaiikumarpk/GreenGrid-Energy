import logging
import sys

from flask import Flask, jsonify

from app.config import Config


def create_app(config=None):
    app = Flask(__name__)
    app.config.from_object(Config)

    if config:
        app.config.update(config)

    configure_logging(app)
    configure_security_headers(app)
    register_blueprints(app)
    register_error_handlers(app)

    from app.routes.metrics import setup_http_metrics

    setup_http_metrics(app)
    app.logger.info("%s started", app.config["APP_NAME"])
    return app


def configure_logging(app):
    level = getattr(logging, app.config["LOG_LEVEL"], logging.INFO)
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))

    app.logger.handlers.clear()
    app.logger.addHandler(handler)
    app.logger.setLevel(level)
    app.logger.propagate = False


def configure_security_headers(app):
    @app.after_request
    def add_security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "no-referrer"
        response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self' https://cdn.jsdelivr.net; style-src 'self' 'unsafe-inline'; img-src 'self' data:"
        response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        if not app.config["DEBUG"]:
            response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
            response.headers["Cross-Origin-Resource-Policy"] = "same-origin"
        return response


def register_blueprints(app):
    from app.routes.dashboard import dashboard_blueprint
    from app.routes.facilities import facilities_blueprint
    from app.routes.health import health_blueprint
    from app.routes.metrics import metrics_blueprint

    app.register_blueprint(dashboard_blueprint)
    app.register_blueprint(facilities_blueprint)
    app.register_blueprint(health_blueprint)
    app.register_blueprint(metrics_blueprint)


def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found(error):
        app.logger.warning("Resource not found: %s", error)
        return jsonify({"error": "Not found", "status": 404}), 404

    @app.errorhandler(413)
    def request_too_large(error):
        app.logger.warning("Request rejected because the payload is too large")
        return jsonify({"error": "Request payload too large", "status": 413}), 413

    @app.errorhandler(400)
    def bad_request(error):
        app.logger.warning("Bad request: %s", error)
        return jsonify({"error": "Bad request", "status": 400}), 400

    @app.errorhandler(500)
    def internal_error(error):
        app.logger.exception("Unexpected server error")
        return jsonify({"error": "Internal server error", "status": 500}), 500
