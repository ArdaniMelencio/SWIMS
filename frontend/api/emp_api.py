from frontend.core.session import session
import requests

def get_employees():
    response = requests.get(
        f"{session.base_url}/employees",
        headers=session.get_headers()
    )

    response.raise_for_status()
    return response.json()