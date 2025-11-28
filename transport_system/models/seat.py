from datetime import date
from enum import Enum

class Status(str, Enum):
    BOOKED = "BOOKED"
    CANCELLED = "CANCELLED"
    CHECKED_IN = "CHECKED_IN"

class Seat:
    def __init__(
        self,
        seat_id: int,
        vehicle_id: str,
        seats_number: int,
        status: Status = Status.BOOKED
    ):
        self.seat_id = seat_id
        self.vehicle_id = vehicle_id
        self.seats_number = seats_number
        self.status = status

    def to_dict(self):
        return {
            "seat_id": self.seat_id,
            "vehicle_id": self.vehicle_id,
            "seats_number": self.seats_number,
            "status": self.status.value
        }
