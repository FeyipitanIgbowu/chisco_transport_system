from transport_system.config.database import db
from transport_system.exceptions.all_execptions import VehicleAlreadyExistsException, VehicleUnavailableException
from transport_system.models.vehicle import Vehicle
from bson import ObjectId

class VehicleService:
    def __init__(self, VehicleRepository):
        self.vehicle_repository = VehicleRepository

    def register_vehicle(self, vehicle: dict):
        exsisting_vehicle = self.VehicleRepository.find_by_id(vehicle["_id"])
        if exsisting_vehicle:
            raise VehicleAlreadyExistsException(f"Vehicle {vehicle['_id']} is already registered")
        self.mark_available(vehicle)
        self.vehicle_repository.save(vehicle)
        return vehicle

    def get_all(self):
        vehicles = self.vehicle_repository.find_all()
        return vehicles

    def mark_on_trip(self, vehicle_id):
        self.repo.update(vehicle_id, {"status": "on_trip"})

    def mark_available(self, vehicle_id):
        self.repo.update(vehicle_id, {"status": "available"})


