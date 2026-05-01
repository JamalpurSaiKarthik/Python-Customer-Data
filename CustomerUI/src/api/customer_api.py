import requests
from typing import List, Optional
from config import API_BASE_URL
from models.customer import Customer


BASE_URL = f"{API_BASE_URL}/customers"


class CustomerAPI:
    """
    Handles all Customer CRUD API operations
    """

    # -------------------------
    # GET ALL CUSTOMERS
    # -------------------------
    @staticmethod
    def get_all_customers() -> List[Customer]:
        try:
            response = requests.get(BASE_URL, verify=False)
            response.raise_for_status()

            data = response.json()
            return [Customer.from_dict(item) for item in data]

        except requests.RequestException as e:
            print(f"[ERROR] Failed to fetch customers: {e}")
            return []

    # -------------------------
    # GET CUSTOMER BY ID
    # -------------------------
    @staticmethod
    def get_customer_by_id(customer_id: int) -> Optional[Customer]:
        try:
            response = requests.get(f"{BASE_URL}/{customer_id}", verify=False)
            response.raise_for_status()

            return Customer.from_dict(response.json())

        except requests.RequestException as e:
            print(f"[ERROR] Failed to fetch customer {customer_id}: {e}")
            return None

    # -------------------------
    # CREATE CUSTOMER
    # -------------------------
    @staticmethod
    def create_customer(customer: Customer) -> Optional[Customer]:
        try:
            payload = customer.to_dict()

            # Optional: remove ID for creation (backend usually generates it)
            payload.pop("customerId", None)

            response = requests.post(BASE_URL, json=payload, verify=False)
            response.raise_for_status()

            return Customer.from_dict(response.json())

        except requests.RequestException as e:
            print(f"[ERROR] Failed to create customer: {e}")
            return None

    # -------------------------
    # UPDATE CUSTOMER
    # -------------------------
    @staticmethod
    def update_customer(customer_id: int, customer: Customer) -> bool:
        try:
            payload = customer.to_dict()

            response = requests.put(f"{BASE_URL}/{customer_id}", json=payload, verify=False)
            response.raise_for_status()

            return True

        except requests.RequestException as e:
            print(f"[ERROR] Failed to update customer {customer_id}: {e}")
            return False

    # -------------------------
    # DELETE CUSTOMER
    # -------------------------
    @staticmethod
    def delete_customer(customer_id: int) -> bool:
        try:
            response = requests.delete(f"{BASE_URL}/{customer_id}", verify=False)
            response.raise_for_status()

            return True

        except requests.RequestException as e:
            print(f"[ERROR] Failed to delete customer {customer_id}: {e}")
            return False