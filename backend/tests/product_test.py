

import requests


result = requests.post(
    url="http://127.0.0.1:6700/system/product/create",
    json={
        "id":"SKU001",
        "name":"Product 1",
        "price":100  
    }
)

print(result.json())