from transport_system.exceptions.all_execptions import CustomerAlreadyExistsException
from transport_system.repositories.customer_repository import CustomerRepository


class CustomerService:
    def __init__(self, customer_repository: CustomerRepository):
        self.customer_repo = customer_repository


    def register_customer(self, customer: dict):
        exsisting_customer = self.customer_repo.find_by_id(customer["_id"])
        if exsisting_customer:
            raise CustomerAlreadyExistsException("Customer {customer['_id']} is already registered")

        self.customer_repo.save(customer.to_dict())
        return customer

    def get_customer(self, customer_id: str):
