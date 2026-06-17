
import requests



auth = requests.post(
    url="http://localhost:6700/system/employees/auth/login",
    json={
        "id":"root",
        "pwd_hash":"admin123"
    }
)

result = requests.post(
    url="http://localhost:6700/inventory/stockin/create",
    json={
        "inventory_id":"SKU001",
        "quantity_received":100
    },
    headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
)

result = requests.post(
    url="http://localhost:6700/inventory/stockout/create",
    json={
        "inventory_id":"SKU001",
        "quantity_out":50
    },
    headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
)


print(result.json())

requests.get(
    url="http://localhost:6700/system/employees/auth/logout",
    headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
)