import requests

from backend.tests.login_wrapper import setup

with setup() as auth:
    
    headers = {"Authorization":f"Bearer {auth.json()["access_token"]}"}
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockin/get_weekly",
        headers=headers
    )
    
    print("Stock In Weekly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockout/get_weekly",
        headers=headers
    )
    
    print("Stock Out Weekly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockpull/get_monthly",
        headers=headers
    )
    
    print("Stock Pull Weekly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    print("\n\n")

    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockin/get_monthly",
        headers=headers
    )
        
    print("Stock In Monthly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockout/get_monthly",
        headers=headers
    )
    
    print("Stock Out Monthly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockpull/get_monthly",
        headers=headers
    )
    
    print("Stock Pull Monthly Count")
    for i in result.json():
        print("\t" + i.get("product_id"), i.get("quantity"))
    
    stockin = requests.post(
        url="http://127.0.0.1:6700/inventory/get_daily",
        json={"inventory_id":"SKU001"},
        headers=headers
    )
    
    print("SKU001: ")
    print(stockin.json())
    
    stockin = requests.post(
        url="http://127.0.0.1:6700/inventory/get_weekly",
        json={"inventory_id":"SKU001"},
        headers=headers
    )
    
    print("SKU001: ")
    print(stockin.json())
    
    stockin = requests.post(
        url="http://127.0.0.1:6700/inventory/get_monthly",
        json={"inventory_id":"SKU001"},
        headers=headers
    )
    
    print("SKU001: ")
    print(stockin.json())
    print("\n\n")

    stockout_read = requests.get(
        url="http://127.0.0.1:6700/inventory/stockpull/read",
        headers=headers
    )
    
    print(stockout_read.json())