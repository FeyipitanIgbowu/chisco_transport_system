from transport_system.config.database import db
from transport_system.exceptions.all_execptions import VehicleAlreadyExistsException
from transport_system.models.vehicle import Vehicle
from bson import ObjectId

class VehicleService:
    def __init__(self, VehicleRepository):
        self.VehicleRepository = VehicleRepository

    def register_vehicle(self, vehicle: dict):
        exsisting_vehicle = self.VehicleRepository.find_by_id(vehicle["_id"])
        if exsisting_vehicle:
            raise VehicleAlreadyExistsException(f"Vehicle {vehicle['_id']} is already registered")
        db.vehicles.insert_one(vehicle)


    def get_all(self):
        vehicles = db.vehicles.find()
        return vehicles