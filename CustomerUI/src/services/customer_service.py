from typing import List, Optional
from api.customer_api import CustomerAPI
from models.customer import Customer


class CustomerService:
    """
    Business logic layer between UI and API
    """

    # -------------------------
    # GET ALL CUSTOMERS (UI ready)
    # -------------------------
    @staticmethod
    def get_customers() -> List[Customer]:
        customers = CustomerAPI.get_all_customers()
        print(customers)

        # Example business rule: sort by first name
        return sorted(customers, key=lambda c: c.first_name or "")

    # -------------------------
    # GET SINGLE CUSTOMER
    # -------------------------
    @staticmethod
    def get_customer(customer_id: int) -> Optional[Customer]:
        return CustomerAPI.get_customer_by_id(customer_id)

    # -------------------------
    # CREATE CUSTOMER (with validation)
    # -------------------------
    @staticmethod
    def create_customer(customer: Customer) -> Optional[Customer]:
        if not customer.first_name:
            print("[VALIDATION ERROR] First name is required")
            return None

        if customer.email and "@" not in customer.email:
            print("[VALIDATION ERROR] Invalid email format")
            return None

        return CustomerAPI.create_customer(customer)

    # -------------------------
    # UPDATE CUSTOMER
    # -------------------------
    @staticmethod
    def update_customer(customer_id: int, customer: Customer) -> bool:
        if not customer.first_name:
            print("[VALIDATION ERROR] First name is required")
            return False

        return CustomerAPI.update_customer(customer_id, customer)

    # -------------------------
    # DELETE CUSTOMER
    # -------------------------
    @staticmethod
    def delete_customer(customer_id: int) -> bool:
        # Example rule: prevent accidental delete of ID 1
        if customer_id == 1:
            print("[BUSINESS RULE] Cannot delete system user")
            return False

        return CustomerAPI.delete_customer(customer_id)