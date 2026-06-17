
import requests

from backend.tests.login_wrapper import setup

with setup() as auth:

    result = requests.post(
        url="http://localhost:6700/inventory/stockin/create",
        json={
            "inventory_id":"SKU001",
            "quantity_received":20
        },
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )

    print(result.json())

    result = requests.post(
        url="http://localhost:6700/inventory/stockpull/create",
        json={
        "inventory_id":"SKU001",
        "quantity_pulled":5
    },
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )
    print(result.json())

    result = requests.post(
        url="http://localhost:6700/inventory/stockout/create",
        json={
            "inventory_id":"SKU001",
            "quantity_out":5
        },
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )
    print(result.json())

