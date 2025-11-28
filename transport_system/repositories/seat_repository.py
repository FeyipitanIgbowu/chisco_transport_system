from transport_system.config.database import db
from transport_system.models.seat import Seat
from bson import ObjectId

class SeatRepository:
    def save(self, seat: Seat):
        db.seats.insert_one(seat.to_dict())
        return seat

    def find_all(self):
        seats = db.seats.find()
        return [
            {
                "id": str(s["_id"]),
                "seat_id": s["seat_id"],
                "seats_number": s["seats_number"],
                "status": s["status"],
                "vehicle_id": s["vehicle_id"]
            }
            for s in seats
        ]

    def find_by_id(self, seat_id: str):
        seat_data = db.seats.find_one({"seat_id": seat_id})
        if not seat_data:
            return None
        return {
            "id": str(seat_data["_id"]),
            "seat_id": seat_data["seat_id"],
            "seats_number": seat_data["seats_number"],
            "status": seat_data["status"],
            "vehicle_id": seat_data["vehicle_id"]
        }

    def find_by_vehicle(self, vehicle_id: str):
        seats = db.seats.find({"vehicle_id": vehicle_id})
        return [
            {
                "id": str(s["_id"]),
                "seat_id": s["seat_id"],
                "seats_number": s["seats_number"],
                "status": s["status"],
                "vehicle_id": s["vehicle_id"]
            }
            for s in seats
        ]

    def delete(self, seat_id: str):
        result = db.seats.delete_one({"seat_id": seat_id})
        return result.deleted_count
