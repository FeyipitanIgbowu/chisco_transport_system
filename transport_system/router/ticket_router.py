from fastapi import APIRouter

from transport_system.config.database import db
from transport_system.repositories.ticket_repository import TicketRepository
from transport_system.services.ticket_service import TicketService

router = APIRouter()

ticket_repository = TicketRepository(db)
service = TicketService(ticket_repository)

@router.post("/create")
def create_ticket(ticket_data: dict):
    return service.create_ticket(ticket_data)

@router.get("/")
def get_tickets():
    return service.get_all_tickets()
