from datetime import date
from enum import Enum

from pydantic import BaseModel

from transport_system.models.status import Status

class Ticket(BaseModel):

        ticket_id: str
        customer_id: str
        vehicle_id: str
        route_id: str
        price: float
        travel_date: date
        seat_number: int
        status: Status = Status.BOOKED
