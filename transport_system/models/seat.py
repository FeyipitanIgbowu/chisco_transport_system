from datetime import date
from enum import Enum

from pydantic import BaseModel


class Status(str, Enum):
    BOOKED = "BOOKED"
    CANCELLED = "CANCELLED"
    CHECKED_IN = "CHECKED_IN"

class Seat(BaseModel):

        seat_id: int
        vehicle_id: str
        seats_number: int
        status: Status = Status.BOOKED

