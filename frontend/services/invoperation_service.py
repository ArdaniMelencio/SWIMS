from PySide6.QtWidgets import QMessageBox
from frontend.core.session import session

class InventoryOperationService:

    def get_inventory(self):
        response = session.get(
            f"{session.base_url}/inventory/get_inventory_id",
        )
        if response.status_code != 200:
            return []
        return response.json()

    def get_stock_in(self):
        response = session.get(
            f"{session.base_url}/inventory/stockin/read",
        )
        if response.status_code != 200:
            return []
        return response.json()

    def stock_in(self, data):
        response = session.post(
            f"{session.base_url}/inventory/stockin/create",
            json=data,
        )

        return response.json()
    
    def get_stock_outs(self):
        response = session.get(
            f"{session.base_url}/inventory/stockout/read",
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def stock_out(self, payload):
        print(payload)
        result = session.post(
            f"{session.base_url}/inventory/stockout/create",
            json=payload,
        )

        if result.status_code not in [200, 201]:
            QMessageBox.critical(None, "Inventory Error", "Stock Out is too low!")
            return None
        return result.json()
    
    def get_stock_in(self):
        response = session.get(
            f"{session.base_url}/inventory/stockin/read",
        )

        if response.status_code != 200:
            return []

        return response.json()
    
    def get_stock_pulls(self):
        response = session.get(
            f"{session.base_url}/inventory/stockpull/read",
        )

        if response.status_code != 200:
            return []

        return response.json()


    def stock_pull(self, payload):
        print(payload)

        result = session.post(
            f"{session.base_url}/inventory/stockpull/create",
            json=payload,
        )

        if result.status_code not in [200, 201]:
            QMessageBox.critical(None, "Inventory Error", "Stock in is too low")
            return None
        return result.json()