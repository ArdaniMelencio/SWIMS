
import requests
from backend.tests.login_wrapper import setup
from shared.schemas.rts_schema import CreateRTS, CustomerSchema, OrderSchema, RTSSchema


with setup() as auth:
    headers = {"Authorization":f"Bearer {auth.json()["access_token"]}"}
    
    result = requests.post(
        url = "http://127.0.0.1:6700/rts/record",
        json=CreateRTS(
            customer=CustomerSchema(
                name="Test Customer",
                contact="06700"
            ),
            order=OrderSchema(
                waybill="waybillnumber",
                courier="courierdata",
                platform="Lazada",
                sku="SKU002",
                quantity=1
            ),
            rts=RTSSchema(
                reason="Found a better sale"
            )
        ).model_dump(),
        headers=headers
    )
    
    print(result.json())