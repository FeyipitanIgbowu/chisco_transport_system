from pydantic import BaseModel


class Route(BaseModel):

        route_id: str
        starting_location: str
        destination: str
        travel_time: float
