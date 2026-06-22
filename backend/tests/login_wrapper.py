
from contextlib import contextmanager

import requests


@contextmanager
def setup():
    auth = None
    try:
        auth = requests.post(
            url="http://localhost:6700/system/employees/auth/login",
           json={
            "id":"root",
            "pwd_hash":"admin123"
        })
        auth.raise_for_status()
        headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}
        yield headers
    except Exception:
        raise
    finally:
        if auth is not None:
            requests.get(
                url="http://localhost:6700/system/employees/auth/logout",
                headers={"Authorization":f"Bearer {auth.json()["access_token"]}"}  # pyright: ignore[reportPossiblyUnboundVariable]
            )

        