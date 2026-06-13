from frontend.core.session import session
import requests

class AuthAPI:
    access_token = None
    refresh_token = None

    @classmethod
    def login(employee_id, password):
        response = requests.post(
            f"{session.base_url}/auth/login",
            json={
                "id": employee_id,
                "pwd_hash": password
            }
        )

        return response.json()