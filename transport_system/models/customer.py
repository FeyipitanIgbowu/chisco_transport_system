class Customer:
    def __init__(
        self,
        customer_id: str,
        customer_name: str,
        customer_email: str,
        customer_username: str,
        customer_password: str,
        customer_address: str,
        customer_phone: str
    ):
        self.customer_id = customer_id
        self.customer_name = customer_name
        self.customer_email = customer_email
        self.customer_username = customer_username
        self.customer_password = customer_password
        self.customer_address = customer_address
        self.customer_phone = customer_phone

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "customer_name": self.customer_name,
            "customer_email": self.customer_email,
            "customer_username": self.customer_username,
            "customer_password": self.customer_password,
            "customer_address": self.customer_address,
            "customer_phone": self.customer_phone
        }
