from app.services.facility_service import FacilityService


def test_service_calculates_summary_from_data():
    summary = FacilityService().get_summary()

    assert summary["total_facilities"] == 3
    assert summary["total_generation_kw"] == 690
    assert summary["offline_count"] == 1
