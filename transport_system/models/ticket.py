from datetime import date
from enum import Enum
from transport_system.models.status import Status

class Ticket:
    def __init__(
        self,
        ticket_id: str,
        customer_id: str,
        vehicle_id: str,
        route_id: str,
        price: float,
        travel_date: date,
        seat_number: int,
        status: Status = Status.BOOKED
    ):
        self.ticket_id = ticket_id
        self.customer_id = customer_id
        self.vehicle_id = vehicle_id
        self.route_id = route_id
        self.price = price
        self.travel_date = travel_date
        self.seat_number = seat_number
        self.status = status

    def to_dict(self):
        return {
            "ticket_id": self.ticket_id,
            "customer_id": self.customer_id,
            "vehicle_id": self.vehicle_id,
            "route_id": self.route_id,
            "price": self.price,
            "travel_date": self.travel_date.isoformat(),
            "seat_number": self.seat_number,
            "status": self.status.value
        }
