from transport_system.config.database import db
from transport_system.models.customer import Customer
from bson import ObjectId

class CustomerRepository:
    def save(self, customer: Customer):
        db.customers.insert_one(customer.to_dict())
        return customer

    def find_all(self):
        customers = db.customers.find()
        return [
            {
                "id": str(c["_id"]),
                "customer_id": c["customer_id"],
                "customer_name": c["customer_name"],
                "customer_email": c["customer_email"],
                "customer_username": c["customer_username"],
                "customer_password": c["customer_password"],
                "customer_address": c["customer_address"],
                "customer_phone": c["customer_phone"]
            }
            for c in customers
        ]

    def find_by_id(self, customer_id: str):
        customer_data = db.customers.find_one({"customer_id": customer_id})
        if not customer_data:
            return None
        return {
            "id": str(customer_data["_id"]),
            "customer_id": customer_data["customer_id"],
            "customer_name": customer_data["customer_name"],
            "customer_email": customer_data["customer_email"],
            "customer_username": customer_data["customer_username"],
            "customer_password": customer_data["customer_password"],
            "customer_address": customer_data["customer_address"],
            "customer_phone": customer_data["customer_phone"]
        }

    def delete(self, customer_id: str):
        result = db.customers.delete_one({"customer_id": customer_id})
        return result.deleted_count
