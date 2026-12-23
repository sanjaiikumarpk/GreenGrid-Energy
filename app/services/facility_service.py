import json
from pathlib import Path


DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "facilities.json"


class FacilityService:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file

    def get_all(self):
        with self.data_file.open("r", encoding="utf-8") as file:
            facilities = json.load(file)

        return [self._with_utilization(facility) for facility in facilities]

    def get_by_id(self, facility_id):
        return next(
            (facility for facility in self.get_all() if facility["id"] == facility_id),
            None,
        )

    def get_summary(self):
        facilities = self.get_all()
        return {
            "total_facilities": len(facilities),
            "total_installed_capacity_kw": sum(item["capacity_kw"] for item in facilities),
            "total_generation_kw": sum(item["current_output_kw"] for item in facilities),
            "operational_count": sum(item["status"] == "Operational" for item in facilities),
            "warning_count": sum(item["status"] == "Warning" for item in facilities),
            "offline_count": sum(item["status"] == "Offline" for item in facilities),
        }

    @staticmethod
    def _with_utilization(facility):
        result = dict(facility)
        capacity = result["capacity_kw"]
        result["utilization_percent"] = round(
            (result["current_output_kw"] / capacity * 100) if capacity else 0,
            1,
        )
        return result
