from fastapi import APIRouter

from transport_system.config.database import db
from transport_system.repositories.vehicle_repository import VehicleRepository
from transport_system.services.vehicle_service import VehicleService

router = APIRouter()

vehicle_repository = VehicleRepository(db)

service = VehicleService(vehicle_repository)

@router.post("/vehicles")
def register_vehicle(request):
    data = request.data
    service.register_vehicle(data)

    return {'data': data, 'status': 201}


@router.get("/vehicles")
def get_all_vehicles():
    return service.get_all()
