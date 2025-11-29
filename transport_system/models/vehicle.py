from datetime import date

from pydantic import BaseModel

from transport_system.models.status import Status
from transport_system.models.vehicle_type import VehicleType

class Vehicle(BaseModel):

        vehicle_id: str
        seat_id: str
        vehicle_platenumber: str
        vehicle_type: VehicleType
        status: Status = Status.BOOKED
        updated_at: date = None
