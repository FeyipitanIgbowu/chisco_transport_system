class Route:
    def __init__(
        self,
        route_id: str,
        starting_location: str,
        destination: str,
        travel_time: float,
    ):
        self.route_id = route_id
        self.starting_location = starting_location
        self.destination = destination
        self.travel_time = travel_time

    def to_dict(self):
        return {
            "route_id": self.route_id,
            "starting_location": self.starting_location,
            "destination": self.destination,
            "travel_time": self.travel_time,
        }
