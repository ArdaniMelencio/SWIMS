from PySide6.QtWidgets import QMessageBox
from frontend.core.session import session 

class AdminService:

    def get_audit_logs(self):
        response = session.get(
            f"{session.base_url}/inventory/audit",
            headers=session.get_headers()
        )
        response.raise_for_status()
        return response.json()

    def add_employee(self, payload : dict):
        response = session.post(
            f"{session.base_url}/system/employees/create",
            json = payload
        )

        response.raise_for_status()
        return response.json()

    def edit_employee(self, payload : dict):

        response = session.post(
            f"{session.base_url}/system/employees/update",
            json = payload
        )

        response.raise_for_status()
        return response.json()
    
    def delete_employee(self, payload):
        response = session.post(
            f"{session.base_url}/system/employees/delete",
            json = payload
        )

        response.raise_for_status()
        return response.json()

    def get_all_employees(self):
        response = session.get(
            f"{session.base_url}/system/employees/read"
        )

        response.raise_for_status()
        if response.status_code != 200:
            QMessageBox.critical(None, "ERROR", "Cannot be processed")
        return response.json()

    def add_warehouse(self, payload : dict):
        response = session.post(
            f"{session.base_url}/system/warehouse/create",
            json=payload
        )
        response.raise_for_status()
        return response.json()
    
    def edit_warehouse(self, payload : dict):
        response = session.post(
            f"{session.base_url}/system/warehouse/update",
            json=payload
        )

        response.raise_for_status()
        return response.json()

    def delete_warehouse(self, payload):
        response = session.post(
            f"{session.base_url}/system/warehouse/delete",
            json = payload
        )

        response.raise_for_status()
        return response.json()
    
    def get_all_warehouses(self):
        response = session.get(
            f"{session.base_url}/system/warehouse/read"
        )

        response.raise_for_status()
        return response.json()
    
    def add_product(self, payload : dict):
        response = session.post(
            f"{session.base_url}/system/product/create",
            json=payload
        )
        response.raise_for_status()
        return response.json()
    
    def edit_product(self, payload : dict):
        response = session.post(
            f"{session.base_url}/system/product/update",
            json=payload
        )

        response.raise_for_status()
        return response.json()

    def delete_product(self, payload):
        response = session.post(
            f"{session.base_url}/system/product/delete",
            json = payload
        )

        response.raise_for_status()
        return response.json()
    
    def get_all_products(self):
        response = session.get(
            f"{session.base_url}/system/product/read"
        )

        if response.status_code not in [200, 201]:
            return None
        return response.json()