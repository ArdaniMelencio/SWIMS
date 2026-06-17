import requests

from backend.tests.login_wrapper import setup

with setup() as auth:
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/audit",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )

    #print(result.json())
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stock_movement",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )

    for i in result.json():
        print(i)