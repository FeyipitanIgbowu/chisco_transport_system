from transport_system.config.database import db
from transport_system.models.vehicle import Vehicle
from bson import ObjectId

class VehicleRepository:

    def __init__(self, db):
        self.db = db

    def save(self, vehicle: Vehicle):
        db.vehicles.insert_one(vehicle.to_dict())
        return vehicle

    def find_all(self):
        vehicles = db.vehicles.find()
        return [
            {
                "id": str(vehicle["_id"]),
                "vehicle_id": vehicle["vehicle_id"],
                "vehicle_platenumber": vehicle["vehicle_platenumber"],
                "seat_id": vehicle["seat_id"],
                "vehicle_type": vehicle["vehicle_type"],
                "status": vehicle["status"],
                "updated_at": vehicle.get("updated_at")
            }
            for vehicle in vehicles
        ]

    def find_by_id(self, vehicle_id: str):
        vehicle_data = db.vehicles.find_one({"vehicle_id": vehicle_id})
        if not vehicle_data:
            return None
        return {
            "id": str(vehicle_data["_id"]),
            "vehicle_id": vehicle_data["vehicle_id"],
            "vehicle_platenumber": vehicle_data["vehicle_platenumber"],
            "seat_id": vehicle_data["seat_id"],
            "vehicle_type": vehicle_data["vehicle_type"],
            "status": vehicle_data["status"],
            "updated_at": vehicle_data.get("updated_at")
        }

    def delete(self, vehicle_id: str):
        result = db.vehicles.delete_one({"vehicle_id": vehicle_id})
        return result.deleted_count
