
import requests
from backend.tests.login_wrapper import setup
from shared.schemas.rts_schema import CreateRTS, CustomerSchema, OrderSchema, RTSSchema


with setup() as auth:
    headers = {"Authorization":f"Bearer {auth.json()["access_token"]}"}
    
    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockin/get_weekly",
        headers=headers
    )
    
    print(result.json())

    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockpull/get_weekly",
        headers=headers
    )
    
    print(result.json())

    result = requests.get(
        url="http://127.0.0.1:6700/inventory/stockout/get_weekly",
        headers=headers
    )
    
    print(result.json())