import requests

from backend.tests.login_wrapper import setup

with setup() as auth:
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/audit",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )

    print("Audit Log Notifications")
    print("Employee ID |  event type | target table")
    for i in result.json():
        print(f"{i["employee_id"]:^12}|{i["event_type"]:^13}|{i["target_table"]:^13}")
    print("\n")
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stock_movement",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )

    print("Stock Movement")
    print(" Product Name |   SKU   |    Type    | Quantity | Employee ID |    Date  ")
    for i in result.json():
        print(f"{i["product_name"]:^14}|{i["sku"]:^9}|{i["type"]:^12}|{i["quantity"]:^10}|{i["emp_id"]:^13}|{i["created_at"]}")
        
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/product_inventory",
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
    )
    
    print("\n\nProduct Inventory")
    print(" Product Name |   SKU   |  Stock In  |  Stock Out  |  Stock Pull  |  Stock Count  ")
    for i in result.json():
        print(f'{i['product_name']:^14}|{i['inventory_id']:^9}|{i['stock_in']:^12}|{i['stock_out']:^13}|{i['stock_pull']:^14}|{i['stock_in']-i['stock_out']:^15}')