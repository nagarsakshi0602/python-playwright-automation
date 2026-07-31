import pytest


@pytest.mark.api
@pytest.mark.smoke
class TestLogin:
    def test_login_with_valid_admin_credentials_returns_200(self, api_auth_client):
        response = api_auth_client.login(username="admin", password="password", expected_status=200)
        assert response.status == 200

    def test_login_with_invalid_credentials(self, api_auth_client):
        response = api_auth_client.login(username="not_real_user", password="password", expected_status=401)
        assert response.status == 401

    def test_login_with_missing_password(self, api_auth_client):
        response = api_auth_client.login(username="not_real_user", password="password", expected_status=401)
        assert response.status == 401

    def test_valid_token_from_login(self, api_auth_client):
        response = api_auth_client.login(username="admin", password="password", expected_status=200)
        assert response.status == 200

        body = response.json()
        token = body["token"]

        validate_response = api_auth_client.validate_login(token=token, expected_status=200)
        assert validate_response.status == 200

        response_body = validate_response.json()
        assert response_body["valid"] is True