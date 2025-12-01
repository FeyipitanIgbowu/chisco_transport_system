from transport_system.config.database import db
from transport_system.models.ticket import Ticket
from bson import ObjectId

class TicketRepository:
    def __init__(self, db):
        self.collection = db["tickets"]


    def save(self, ticket: Ticket):
        db.tickets.insert_one(ticket.to_dict())
        return ticket

    def find_all(self):
        tickets = db.tickets.find()
        return [
            {
                "id": str(t["_id"]),
                "ticket_id": t["ticket_id"],
                "customer_id": t["customer_id"],
                "vehicle_id": t["vehicle_id"],
                "route_id": t["route_id"],
                "price": t["price"],
                "travel_date": t["travel_date"],
                "seat_number": t["seat_number"],
                "ticket_status": t["status"]
            }
            for t in tickets
        ]

    def find_by_id(self, ticket_id: str):
        ticket_data = db.tickets.find_one({"ticket_id": ticket_id})
        if not ticket_data:
            return None
        return {
            "id": str(ticket_data["_id"]),
            "ticket_id": ticket_data["ticket_id"],
            "customer_id": ticket_data["customer_id"],
            "vehicle_id": ticket_data["vehicle_id"],
            "route_id": ticket_data["route_id"],
            "price": ticket_data["price"],
            "travel_date": ticket_data["travel_date"],
            "seat_number": ticket_data["seat_number"],
            "ticket_status": ticket_data["status"]
        }

    def find_by_customer(self, customer_id: str):
        tickets = db.tickets.find({"customer_id": customer_id})
        return [
            {
                "id": str(t["_id"]),
                "ticket_id": t["ticket_id"],
                "customer_id": t["customer_id"],
                "vehicle_id": t["vehicle_id"],
                "route_id": t["route_id"],
                "price": t["price"],
                "travel_date": t["travel_date"],
                "seat_number": t["seat_number"],
                "status": t["status"]
            }
            for t in tickets
        ]

    def delete(self, ticket_id: str):
        result = db.tickets.delete_one({"ticket_id": ticket_id})
        return result.deleted_count
