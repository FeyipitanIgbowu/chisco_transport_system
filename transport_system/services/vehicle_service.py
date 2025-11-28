from transport_system.config.database import db
from transport_system.models.vehicle import Vehicle
from bson import ObjectId

class VehicleService:
    def __init__(self, VehicleRepository):
        self.VehicleRepository = VehicleRepository

    def register_vehicle(self, vehicle: dict):
        # vehicle = Vehicle(
        #     vehicle_id=str(ObjectId()),
        #     chasis_number=data.get("chasis_number"),
        #     capacity=data.get("capacity", 14),
        #     type=data.get("type", "bus")
        # )

        db.vehicles.insert_one(vehicle)
        # return {
        #     "id": str(result.inserted_id),
        #     "message": "Vehicle registered successfully"
        # }

    def get_all(self):
        vehicles = db.vehicles.find()
        return [
            {
                "id": str(vehicle["_id"]),
                "plate_number": vehicle["plate_number"],
                "chasis_number": vehicle["chasis_number"],
                "capacity": vehicle["capacity"],
                "type": vehicle["type"]
            }
            for vehicle in vehicles
        ]
