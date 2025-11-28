from transport_system.config.database import db
from transport_system.models.payment import Payment
from bson import ObjectId

class PaymentRepository:
    def save(self, payment: Payment):
        db.payments.insert_one(payment.to_dict())
        return payment

    def find_by_id(self, payment_id: str):
        payment_data = db.payments.find_one({"payment_id": payment_id})
        if not payment_data:
            return None
        return {
            "id": str(payment_data["_id"]),
            "payment_id": payment_data["payment_id"],
            "ticket_id": payment_data["ticket_id"],
            "amount": payment_data["amount"],
            "payment_status": payment_data["payment_status"],
            "payment_date": payment_data.get("payment_date")
        }

    def find_by_ticket_id(self, ticket_id: str):
        payment_data = db.payments.find_one({"ticket_id": ticket_id})
        if not payment_data:
            return None
        return {
            "id": str(payment_data["_id"]),
            "payment_id": payment_data["payment_id"],
            "ticket_id": payment_data["ticket_id"],
            "amount": payment_data["amount"],
            "payment_status": payment_data["payment_status"],
            "payment_date": payment_data.get("payment_date")
        }

    def delete(self, payment_id: str):
        result = db.payments.delete_one({"payment_id": payment_id})
        return result.deleted_count
