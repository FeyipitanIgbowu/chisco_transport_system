from pydantic import BaseModel


class Customer(BaseModel):

        customer_id: str
        customer_name: str
        customer_email: str
        customer_username: str
        customer_password: str
        customer_address: str
        customer_phone: str

