from flask import Blueprint, Response
from prometheus_client import CollectorRegistry, CONTENT_TYPE_LATEST, generate_latest


metrics_blueprint = Blueprint("metrics", __name__)


@metrics_blueprint.get("/metrics")
def metrics():
    registry = CollectorRegistry()
    from prometheus_client import Gauge

    summary = Gauge(
        "greengrid_facility_summary",
        "GreenGrid facility summary metrics",
        ["metric"],
        registry=registry,
    )

    from app.services.facility_service import FacilityService

    values = FacilityService().get_summary()
    summary.labels(metric="total_facilities").set(values["total_facilities"])
    summary.labels(metric="total_generation_kw").set(values["total_generation_kw"])
    summary.labels(metric="offline_count").set(values["offline_count"])

    return Response(generate_latest(registry), mimetype=CONTENT_TYPE_LATEST)
