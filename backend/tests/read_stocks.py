import requests

from backend.tests.login_wrapper import setup

with setup() as auth:
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockin/get_weekly",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )
    
    print("Stock In Weekly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockout/get_weekly",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )
    
    print("Stock Out Weekly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockpull/get_weekly",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )
    
    print("Stock Pull Weekly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))