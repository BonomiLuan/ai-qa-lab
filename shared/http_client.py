"""Reusable HTTP wrapper with error handling and timeout support."""

import requests
from typing import Optional


DEFAULT_TIMEOUT = 10


class HTTPResponse:
    def __init__(
        self,
        status_code: int,
        body: Optional[dict],
        raw_text: str,
        error: Optional[str] = None,
    ):
        self.status_code = status_code
        self.body = body
        self.raw_text = raw_text
        self.error = error

    @property
    def ok(self) -> bool:
        return self.error is None


class SimpleHTTPClient:
    def __init__(self, base_url: str, timeout: int = DEFAULT_TIMEOUT):
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.session = requests.Session()

    def get(self, path: str) -> HTTPResponse:
        url = f"{self.base_url}/{path.lstrip('/')}"
        try:
            resp = self.session.get(url, timeout=self.timeout)
            try:
                body = resp.json()
            except ValueError:
                body = None
            return HTTPResponse(
                status_code=resp.status_code,
                body=body,
                raw_text=resp.text,
            )
        except requests.exceptions.Timeout:
            return HTTPResponse(
                status_code=0,
                body=None,
                raw_text="",
                error=f"Request timed out after {self.timeout}s",
            )
        except requests.exceptions.ConnectionError as exc:
            return HTTPResponse(
                status_code=0,
                body=None,
                raw_text="",
                error=f"Connection error: {exc}",
            )
        except requests.exceptions.RequestException as exc:
            return HTTPResponse(
                status_code=0,
                body=None,
                raw_text="",
                error=f"Request failed: {exc}",
            )
