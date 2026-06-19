import datetime
import requests
from backend.tests.login_wrapper import setup
from shared.schemas.rts_schema import UpdateRTS


with setup() as auth:
    headers = {"Authorization":f"Bearer {auth.json()["access_token"]}"}
    
    date_rn = datetime.datetime.now().isoformat()
    result = requests.post(
        url = "http://127.0.0.1:6700/rts/status",
        json=UpdateRTS(
            id=1,
            reason="Denied",
            received_date=date_rn,
            call_date=date_rn   
        ).model_dump(),
        headers=headers
    )
    
    print(result.json())