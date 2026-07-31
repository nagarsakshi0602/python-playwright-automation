import pytest
from playwright.sync_api import Playwright

from api.clients.auth_client import AuthClient


@pytest.fixture(scope="session")
def api_base_url(config) -> str:

    return  config.get_api_base_url() # e.g. "https://automationintesting.online"

@pytest.fixture(scope="function")
def api_request_context(playwright: Playwright, api_base_url: str):
    context = playwright.request.new_context(
        base_url=api_base_url,
        extra_http_headers={"Content-Type": "application/json"},
    )
    yield context
    context.dispose()

@pytest.fixture(scope="function")
def api_auth_client(api_request_context) -> AuthClient:
    return AuthClient(api_request_context)


@pytest.fixture(scope="function")
def api_auth_headers(config, api_auth_client) -> dict[str, str]:
    """
    Logs in as admin and returns the Cookie header dict needed for
    authenticated booking calls. Use this directly as the `auth_headers`
    argument on BookingClient methods.
    """
    creds = config["api_admin_user"]  # e.g. {"username": "admin", "password": "password"}

    token = api_auth_client.get_auth_token(creds["username"], creds["password"])
    return AuthClient.as_cookie_header(token)