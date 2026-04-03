"""Single client for Legislative Yuan API v2 host."""

from __future__ import annotations

from typing import Any

from .http_source import HttpSource


class LyV2Client(HttpSource):
    """Client for https://v2.ly.govapi.tw, expandable by resource domain."""

    DEFAULT_API_HOST = "https://v2.ly.govapi.tw"
    LEGISLATORS_PATH = "/legislators"

    def __init__(
        self,
        api_host: str = DEFAULT_API_HOST,
        default_headers: dict[str, str] | None = None,
        retries: int = 3,
        timeout: int = 60,
    ):
        super().__init__(
            api_host=api_host,
            default_headers=default_headers,
            retries=retries,
            timeout=timeout,
        )

    def list_legislators(self, params: dict[str, Any] | None = None) -> dict:
        """Fetch legislator list with optional filters."""
        return self.get(self.LEGISLATORS_PATH, params=params)

    def get_legislator(self, term: int, name: str) -> dict:
        """Fetch one legislator by term and name."""
        return self.get(
            f"{self.LEGISLATORS_PATH}/{{term}}/{{name}}",
            path_params={"term": term, "name": name},
        )

    def get_legislator_propose_bills(
        self,
        term: int,
        name: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch bills proposed by the legislator."""
        return self.get(
            f"{self.LEGISLATORS_PATH}/{{term}}/{{name}}/propose_bills",
            params=params,
            path_params={"term": term, "name": name},
        )

    def get_legislator_cosign_bills(
        self,
        term: int,
        name: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch bills co-signed by the legislator."""
        return self.get(
            f"{self.LEGISLATORS_PATH}/{{term}}/{{name}}/cosign_bills",
            params=params,
            path_params={"term": term, "name": name},
        )

    def get_legislator_meets(
        self,
        term: int,
        name: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch meetings attended by the legislator."""
        return self.get(
            f"{self.LEGISLATORS_PATH}/{{term}}/{{name}}/meets",
            params=params,
            path_params={"term": term, "name": name},
        )

    def get_legislator_interpellations(
        self,
        term: int,
        name: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch interpellations where the legislator is the interpellator."""
        return self.get(
            f"{self.LEGISLATORS_PATH}/{{term}}/{{name}}/interpellations",
            params=params,
            path_params={"term": term, "name": name},
        )