from datetime import date
from transport_system.models.status import Status
from transport_system.models.ticket import Ticket
from transport_system.repositories.ticket_repository import TicketRepository
from transport_system.exceptions.all_execptions import (
    InvalidTravelDateException,
    OccupiedSeatException,
    TicketNotFoundException
)

class TicketService:
    def __init__(self, ticket_repository: TicketRepository):
        self.ticket_repo = ticket_repository

    def create_ticket(self, ticket: Ticket):
        if ticket.travel_date < date.today():
            raise InvalidTravelDateException("Please enter a valid travel date")

        seat = self.ticket_repo.find_seat_by_number(ticket.seat_number, ticket.vehicle_id)
        if seat['status'] == 'occupied':
            raise OccupiedSeatException("Seat is already taken, please select another seat")

        self.ticket_repo.save(ticket)
        return ticket

    def check_in_ticket(self, ticket_id: str):
        ticket_data = self.ticket_repo.find_by_id(ticket_id)
        if not ticket_data:
            raise TicketNotFoundException("Ticket not found. Please enter a valid ticket ID")

        self.ticket_repo.update(ticket_id, {'status': 'checked_in'})
        self.ticket_repo.update(ticket_id, {'updated_at': date.today().isoformat()})
        self.ticket_repo.save(ticket_data)
        return ticket_data

    def cancel_ticket(self, ticket_id: str):
        ticket_data = self.ticket_repo.find_by_id(ticket_id)
        if not ticket_data:
            raise TicketNotFoundException("Ticket not found. Please enter a valid ticket ID")

        self.ticket_repo.update(ticket_id, {'status': 'canceled'})
        ticket_data['status'] = Status.CANCELLED.value
        ticket_data['updated_at'] = date.today().isoformat()

        self.ticket_repo.save(ticket_data)
        return ticket_data
