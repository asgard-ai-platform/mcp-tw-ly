"""HTTP implementation of BaseSource with retry and timeout behavior."""

from __future__ import annotations

import time
from typing import Any
from urllib.parse import quote

import requests

from .base_source import BaseSource


class SourceAPIError(Exception):
    """Raised when an HTTP source request fails."""

    def __init__(self, status_code: int, message: str, endpoint: str = ""):
        self.status_code = status_code
        self.message = message
        self.endpoint = endpoint
        super().__init__(f"[{status_code}] {endpoint}: {message}")


class HttpSource(BaseSource):
    """Reusable HTTP source client with injected API host."""

    def __init__(
        self,
        api_host: str,
        default_headers: dict[str, str] | None = None,
        retries: int = 3,
        timeout: int = 60,
    ):
        self.api_host = api_host.rstrip("/")
        self.default_headers = default_headers or {
            "Content-Type": "application/json",
            "Accept": "application/json",
        }
        self.retries = retries
        self.timeout = timeout

    def _build_url(self, path: str) -> str:
        if not path.startswith("/"):
            path = f"/{path}"
        return f"{self.api_host}{path}"

    def _format_path(self, path: str, path_params: dict[str, Any] | None = None) -> str:
        if not path_params:
            return path

        encoded_params = {
            key: quote(str(value), safe="") if value is not None else ""
            for key, value in path_params.items()
        }
        return path.format(**encoded_params)

    def request(
        self,
        method: str,
        path: str,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
        path_params: dict[str, Any] | None = None,
        retries: int | None = None,
        timeout: int | None = None,
    ) -> dict:
        final_path = self._format_path(path, path_params=path_params)
        url = self._build_url(final_path)
        request_retries = self.retries if retries is None else retries
        request_timeout = self.timeout if timeout is None else timeout

        for attempt in range(request_retries):
            try:
                response = requests.request(
                    method=method.upper(),
                    url=url,
                    headers=self.default_headers,
                    params=params,
                    json=json_body,
                    timeout=request_timeout,
                )

                if response.status_code >= 400:
                    raise SourceAPIError(
                        status_code=response.status_code,
                        message=response.text[:500],
                        endpoint=final_path,
                    )

                if not response.content:
                    return {
                        "content": "",
                        "content_type": response.headers.get("Content-Type", ""),
                    }

                try:
                    return response.json()
                except requests.exceptions.JSONDecodeError:
                    return {
                        "content": response.text,
                        "content_type": response.headers.get("Content-Type", ""),
                    }

            except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
                if attempt < request_retries - 1:
                    time.sleep(2**attempt)
                    continue

                raise SourceAPIError(
                    status_code=0,
                    message="Request failed after all retries (timeout/connection error)",
                    endpoint=final_path,
                )

    def get(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        path_params: dict[str, Any] | None = None,
    ) -> dict:
        return self.request("GET", path, params=params, path_params=path_params)

    def post(
        self,
        path: str,
        json_body: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        path_params: dict[str, Any] | None = None,
    ) -> dict:
        return self.request("POST", path, params=params, json_body=json_body, path_params=path_params)

    def put(
        self,
        path: str,
        json_body: dict[str, Any] | None = None,
        params: dict[str, Any] | None = None,
        path_params: dict[str, Any] | None = None,
    ) -> dict:
        return self.request("PUT", path, params=params, json_body=json_body, path_params=path_params)

    def delete(
        self,
        path: str,
        params: dict[str, Any] | None = None,
        path_params: dict[str, Any] | None = None,
    ) -> dict:
        return self.request("DELETE", path, params=params, path_params=path_params)
