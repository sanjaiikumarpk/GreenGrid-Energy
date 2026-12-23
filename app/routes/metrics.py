import time

from flask import Blueprint, Response, current_app, request
from prometheus_client import Counter, Gauge, Histogram, generate_latest

from app.services.facility_service import FacilityService


metrics_blueprint = Blueprint("metrics", __name__)

HTTP_REQUESTS = Counter(
    "greengrid_http_requests_total",
    "GreenGrid HTTP requests",
    ("method", "endpoint", "status"),
)
HTTP_REQUEST_DURATION = Histogram(
    "greengrid_http_request_duration_seconds",
    "GreenGrid HTTP request duration",
    ("method", "endpoint"),
)
APPLICATION_AVAILABILITY = Gauge(
    "greengrid_application_available",
    "GreenGrid application availability; 1 means healthy",
)
TOTAL_FACILITIES = Gauge("greengrid_total_facilities", "Total synthetic solar facilities")
INSTALLED_CAPACITY = Gauge("greengrid_installed_capacity_kw", "Total installed solar capacity in kilowatts")
TOTAL_GENERATION = Gauge("greengrid_total_generation_kw", "Total synthetic solar generation in kilowatts")
FACILITY_STATUS = Gauge(
    "greengrid_facility_status",
    "Facility status; 1 indicates the named status",
    ("facility_id", "status"),
)
FACILITY_GENERATION = Gauge(
    "greengrid_facility_generation_kw",
    "Current synthetic facility generation in kilowatts",
    ("facility_id",),
)


def setup_http_metrics(app):
    @app.before_request
    def start_request_timer():
        request._greengrid_start_time = time.perf_counter()

    @app.after_request
    def record_request(response):
        started = getattr(request, "_greengrid_start_time", None)
        endpoint = request.endpoint or "unknown"
        if started is not None:
            duration = time.perf_counter() - started
            HTTP_REQUEST_DURATION.labels(request.method, endpoint).observe(duration)
        HTTP_REQUESTS.labels(request.method, endpoint, str(response.status_code)).inc()
        return response


@metrics_blueprint.get("/metrics")
def metrics():
    service = FacilityService()
    summary = service.get_summary()
    facilities = service.get_all()

    APPLICATION_AVAILABILITY.set(0 if current_app.config["FAILURE_MODE"] else 1)
    TOTAL_FACILITIES.set(summary["total_facilities"])
    INSTALLED_CAPACITY.set(summary["total_installed_capacity_kw"])
    TOTAL_GENERATION.set(summary["total_generation_kw"])

    for facility in facilities:
        FACILITY_GENERATION.labels(facility["id"]).set(facility["current_output_kw"])
        for status in ("Operational", "Warning", "Offline"):
            FACILITY_STATUS.labels(facility["id"], status).set(
                1 if facility["status"] == status else 0
            )

    return Response(generate_latest(), mimetype="text/plain; version=0.0.4; charset=utf-8")
