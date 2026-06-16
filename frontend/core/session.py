from dataclasses import dataclass

@dataclass
class Session:
    access_token: str | None = None
    refresh_token: str | None = None
    employee_id: str | None = None

    @property
    def is_authenticated(self) -> bool:
        return self.access_token is not None

    def get_headers(self) -> dict:
        if not self.access_token:
            return {}

        return {
            "Authorization": f"Bearer {self.access_token}"
        }

    def clear(self):
        self.access_token = None
        self.refresh_token = None
        self.employee_id = None

@dataclass
class Session:
    base_url: str | None = None
    access_token: str | None = None
    refresh_token: str | None = None

session = Session()