from flask import Blueprint, jsonify

from app.services.facility_service import FacilityService


facilities_blueprint = Blueprint("facilities", __name__, url_prefix="/api")
service = FacilityService()


@facilities_blueprint.get("/facilities")
def get_facilities():
    return jsonify({"facilities": service.get_all()})


@facilities_blueprint.get("/facilities/<facility_id>")
def get_facility(facility_id):
    facility = service.get_by_id(facility_id)
    if facility is None:
        return jsonify({"error": "Facility not found", "status": 404}), 404
    return jsonify(facility)


@facilities_blueprint.get("/summary")
def get_summary():
    return jsonify(service.get_summary())
