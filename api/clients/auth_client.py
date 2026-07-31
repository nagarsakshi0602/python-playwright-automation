from playwright.sync_api import APIResponse

from api.clients.base_client import BaseAPIClient
from api.clients.endpoints import AuthEndpoints


class AuthClient(BaseAPIClient):
    def login(self, username: str, password: str, expected_status: int = 200) -> APIResponse:
        payload = {"username": username, "password": password}
        return self.post(AuthEndpoints.LOGIN, data=payload, expected_status=expected_status)

    def validate_login(self, token: str, expected_status: int = 200) -> APIResponse:
        payload = {"token": token}
        return self.post(AuthEndpoints.VALIDATE_LOGIN, data=payload, expected_status=expected_status)