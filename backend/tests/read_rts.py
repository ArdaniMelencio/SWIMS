
import requests
from backend.tests.login_wrapper import setup


with setup() as auth:
    headers = {"Authorization":f"Bearer {auth.json()["access_token"]}"}
    
    result = requests.get(
        url="http://127.0.0.1:6700/rts/view_record",
        headers=headers
    )
    
    print(result.json())
    
    result = requests.get(
        url="http://127.0.0.1:6700/rts/view_status",
        headers=headers
    )
    
    
    print(result.json())