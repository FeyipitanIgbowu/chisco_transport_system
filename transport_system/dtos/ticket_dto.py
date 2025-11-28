from pydantic import BaseModel

from transport_system.models.vehicle_type import VehicleType


class RegisterTicketRequest(BaseModel):
    customer_number: str
    customer_name: str
    customer_address: str
    customer_email: str
    booking_date: str
    travel_date: str
    vehicle_type: VehicleType

class RegisterTicketResponse(BaseModel):
    ticket_id: int
    ticket_number: str
    seat_number: str
    is_available: str