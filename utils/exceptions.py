class FrameworkError(Exception):
    """Base exception for all framework-specific errors."""


class APIResponseError(FrameworkError):
    """Raised when an API response does not match expected status/shape."""

    def __init__(self, message: str, status_code: int | None = None, response_body: str | None = None):
        self.status_code = status_code
        self.response_body = response_body
        full_message = message
        if status_code is not None:
            full_message += f" | status_code={status_code}"
        if response_body is not None:
            full_message += f" | body={response_body[:500]}"  # truncate huge bodies
        super().__init__(full_message)

