from datetime import date
from enum import Enum

from pydantic import BaseModel


class PaymentStatus(str, Enum):
    PAID = "PAID"
    UNPAID = "UNPAID"
    PENDING = "PENDING"


class Payment(BaseModel):

        payment_id: str
        ticket_id: str
        amount: float
        payment_status: PaymentStatus = PaymentStatus.UNPAID
        payment_date: date = date.today()
