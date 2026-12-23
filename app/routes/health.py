from flask import Blueprint, current_app, jsonify, request


health_blueprint = Blueprint("health", __name__)


@health_blueprint.get("/health")
def health():
    if current_app.config["FAILURE_MODE"]:
        current_app.logger.error("Controlled failure mode is active")
        return jsonify({"status": "unhealthy", "failure_mode": True}), 503

    return jsonify({"status": "healthy", "failure_mode": False})


@health_blueprint.get("/version")
def version():
    return jsonify({
        "name": "GreenGrid Energy Solar Operations Portal",
        "version": current_app.config["APP_VERSION"],
    })


@health_blueprint.route("/api/failure", methods=["GET", "POST"])
def failure_control():
    if not current_app.config["ENABLE_FAILURE_SIMULATION"]:
        current_app.logger.warning("Controlled failure endpoint accessed while disabled")
        return jsonify({"error": "Failure simulation is disabled", "status": 403}), 403

    if request.method == "GET":
        return jsonify({"failure_mode": current_app.config["FAILURE_MODE"]})

    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or not isinstance(payload.get("enabled"), bool):
        return jsonify({"error": "Request JSON must contain a boolean enabled value", "status": 400}), 400

    current_app.config["FAILURE_MODE"] = payload["enabled"]
    current_app.logger.error("Controlled failure mode set to %s", payload["enabled"])
    return jsonify({"failure_mode": payload["enabled"]})
