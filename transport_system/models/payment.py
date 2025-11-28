from datetime import date
from enum import Enum

class PaymentStatus(str, Enum):
    PAID = "PAID"
    UNPAID = "UNPAID"
    PENDING = "PENDING"


class Payment:
    def __init__(
        self,
        payment_id: str,
        ticket_id: str,
        amount: float,
        payment_status: PaymentStatus = PaymentStatus.UNPAID,
        payment_date: date = date.today(),
    ):
        self.payment_id = payment_id
        self.ticket_id = ticket_id
        self.amount = amount
        self.payment_status = payment_status
        self.payment_date = payment_date

    def to_dict(self):
        return {
            "payment_id": self.payment_id,
            "ticket_id": self.ticket_id,
            "amount": self.amount,
            "payment_status": self.payment_status.value,
            "payment_date": self.payment_date.isoformat(),
        }
