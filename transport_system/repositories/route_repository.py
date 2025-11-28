from transport_system.config.database import db
from transport_system.models.route import Route
from bson import ObjectId

class RouteRepository:
    def save(self, route: Route):
        db.routes.insert_one(route.to_dict())
        return route

    def find_by_id(self, route_id: str):
        route_data = db.routes.find_one({"route_id": route_id})
        if not route_data:
            return None
        return {
            "id": str(route_data["_id"]),
            "route_id": route_data["route_id"],
            "starting_location": route_data["starting_location"],
            "destination": route_data["destination"],
            "travel_time": route_data["travel_time"]
        }

    def find_all(self):
        routes = db.routes.find()
        return [
            {
                "id": str(r["_id"]),
                "route_id": r["route_id"],
                "starting_location": r["starting_location"],
                "destination": r["destination"],
                "travel_time": r["travel_time"]
            }
            for r in routes
        ]

    def delete(self, route_id: str):
        result = db.routes.delete_one({"route_id": route_id})
        return result.deleted_count
