
from contextlib import contextmanager

import requests


@contextmanager
def setup():
    try:
        auth = requests.post(
            url="http://localhost:6700/system/employees/auth/login",
           json={
            "id":"root",
            "pwd_hash":"admin123"
        })
        yield auth
    except Exception:
        raise
    finally:
        requests.get(
            url="http://localhost:6700/system/employees/auth/logout",
            headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}  # pyright: ignore[reportPossiblyUnboundVariable]
        )

        