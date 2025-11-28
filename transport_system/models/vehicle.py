from datetime import date
from transport_system.models.status import Status
from transport_system.models.vehicle_type import VehicleType

class Vehicle:
    def __init__(
        self,
        vehicle_id: str,
        seat_id: str,
        vehicle_platenumber: str,
        vehicle_type: VehicleType,
        status: Status = Status.BOOKED,
        updated_at: date = None
    ):
        self.vehicle_id = vehicle_id
        self.seat_id = seat_id
        self.vehicle_platenumber = vehicle_platenumber
        self.vehicle_type = vehicle_type
        self.status = status
        self.updated_at = updated_at or date.today()

    def to_dict(self):
        return {
            "vehicle_id": self.vehicle_id,
            "seat_id": self.seat_id,
            "vehicle_platenumber": self.vehicle_platenumber,
            "vehicle_type": self.vehicle_type.value,
            "status": self.status.value,
            "updated_at": self.updated_at.isoformat()
        }
