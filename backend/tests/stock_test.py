
import requests

from backend.tests.login_wrapper import setup

with setup() as auth:

    headers = {"Authorization":f"Bearer {auth.json()["access_token"]}"}
    
    result = requests.post(
        url="http://localhost:6700/inventory/stockin/create",
        json={
            "inventory_id":"SKU002",
            "quantity_received":20
        },
        headers=headers
    )

    print(result.json())

    result = requests.post(
        url="http://localhost:6700/inventory/stockpull/create",
        json={
        "inventory_id":"SKU002",
        "quantity_pulled":5
    },
        headers=headers
    )
    print(result.json())

    result = requests.post(
        url="http://localhost:6700/inventory/stockout/create",
        json={
            "inventory_id":"SKU002",
            "quantity_out":5
        },
        headers=headers
    )
    print(result.json())


