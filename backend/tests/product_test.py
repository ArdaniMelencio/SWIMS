

import requests

from backend.tests.login_wrapper import setup

with setup() as auth:
    result = requests.post(
        url="http://127.0.0.1:6700/system/product/create",
        json={
            "id":"SKU002",
            "name":"Product 2",
            "price":100  
        },
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )

    print(result.json())