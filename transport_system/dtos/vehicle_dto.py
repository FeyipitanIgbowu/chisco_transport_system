from pydantic import BaseModel

class RegisterVehicleRequest(BaseModel):
    plate_number: str
    chasis_number: str
    capacity: int
    type: str

class RegisterVehicleResponse(BaseModel):
    id: str
    message: str
