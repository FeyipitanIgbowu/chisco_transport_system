from transport_system.exceptions.all_execptions import CustomerAlreadyExistsException, CustomerDoesNotExistException
from transport_system.repositories.customer_repository import CustomerRepository


class CustomerService:
    def __init__(self, customer_repository: CustomerRepository):
        self.customer_repo = customer_repository


    def register_customer(self, customer: dict):
        exsisting_customer = self.customer_repo.find_by_id(customer["_id"])
        if exsisting_customer:
            raise CustomerAlreadyExistsException("Customer {customer['_id']} is already registered")

        self.customer_repo.save(customer)
        return customer

    def get_customer(self, customer_id: str):
        customer = self.customer_repo.find_by_id(customer_id)
        if not customer:
            raise CustomerDoesNotExistException("Customer {customer_id} not found")
        return customer

    def get_all_customers(self):
        customers = self.customer_repo.find_all()
        return customers


