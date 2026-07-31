import json
from typing import Any

from playwright.sync_api import APIRequestContext, APIResponse

from utils.exceptions import APIResponseError
from utils.logger import get_logger

SENSITIVE_KEYS = {"password", "token", "authorization", "cookie"}


def _redact(data: dict) -> dict:
    """Returns a copy of data with sensitive values masked, for safe logging."""
    if not isinstance(data, dict):
        return data
    return {k: ("***REDACTED***" if k.lower() in SENSITIVE_KEYS else v) for k, v in data.items()}


class BaseAPIClient:
    def __init__(self, request_context: APIRequestContext, default_headers: dict[str, str] | None = None):
        self.request_context = request_context
        self.default_headers = default_headers or {}
        self.logger = get_logger(self.__class__.__name__)

    def _request(
            self,
            method: str,
            endpoint: str,
            expected_status: int | None = None,
            **kwargs: Any,
    ) -> APIResponse:
        # Merge instance-level default headers with any per-call headers —
        # per-call headers win if the same key is set in both.
        merged_headers = {**self.default_headers, **(kwargs.get("headers") or {})}
        if merged_headers:
            kwargs["headers"] = merged_headers

        self.logger.info("=" * 80)
        self.logger.info(f"{method} {endpoint}")

        if kwargs.get("params"):
            self.logger.info(f"Query Params: {_redact(kwargs['params'])}")
        if kwargs.get("data"):
            self.logger.info("Request Body:\n%s", json.dumps(_redact(kwargs["data"]), indent=4))
        if kwargs.get("headers"):
            self.logger.info(f"Headers: {_redact(kwargs['headers'])}")

        response = self.request_context.fetch(endpoint, method=method, **kwargs)

        self.logger.info(f"Status Code: {response.status}")
        try:
            body = response.json()
            self.logger.info("Response Body:\n%s", json.dumps(body, indent=4))
        except json.JSONDecodeError:
            self.logger.info(f"Response Body (non-JSON): {response.text()}")
        self.logger.info("=" * 80)

        if expected_status is not None and response.status != expected_status:
            raise APIResponseError(
                f"{method} {endpoint} - expected status {expected_status}, got {response.status}",
                status_code=response.status,
                response_body=response.text(),
            )
        return response

    def get(
            self,
            endpoint: str,
            params: dict | None = None,
            headers: dict | None = None,
            expected_status: int | None = None,
    ) -> APIResponse:
        return self._request(
            method="GET", endpoint=endpoint, params=params, headers=headers, expected_status=expected_status
        )

    def post(
            self,
            endpoint: str,
            data: dict | None = None,
            headers: dict | None = None,
            expected_status: int | None = None,
    ) -> APIResponse:
        return self._request(
            method="POST", endpoint=endpoint, data=data, headers=headers, expected_status=expected_status
        )

    def put(
            self,
            endpoint: str,
            data: dict | None = None,
            headers: dict | None = None,
            expected_status: int | None = None,
    ) -> APIResponse:
        return self._request(
            method="PUT", endpoint=endpoint, data=data, headers=headers, expected_status=expected_status
        )

    def patch(
            self,
            endpoint: str,
            data: dict | None = None,
            headers: dict | None = None,
            expected_status: int | None = None,
    ) -> APIResponse:
        return self._request(
            method="PATCH", endpoint=endpoint, data=data, headers=headers, expected_status=expected_status
        )

    def delete(
            self,
            endpoint: str,
            headers: dict | None = None,
            expected_status: int | None = None,
    ) -> APIResponse:
        return self._request(method="DELETE", endpoint=endpoint, headers=headers, expected_status=expected_status)
