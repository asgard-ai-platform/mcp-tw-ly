"""Single client for Legislative Yuan API v2 host."""

from __future__ import annotations

from typing import Any

from .http_source import HttpSource


class LyV2Client(HttpSource):
    """Client for https://v2.ly.govapi.tw, expandable by resource domain."""

    DEFAULT_API_HOST = "https://v2.ly.govapi.tw"
    LEGISLATORS_PATH = "/legislators"
    BILLS_PATH = "/bills"
    MEETS_PATH = "/meets"
    INTERPELLATIONS_PATH = "/interpellations"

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

    def list_bills(self, params: dict[str, Any] | None = None) -> dict:
        """Fetch bill list with optional filters."""
        return self.get(self.BILLS_PATH, params=params)

    def get_bill(self, bill_no: str) -> dict:
        """Fetch one bill by bill number."""
        return self.get(
            f"{self.BILLS_PATH}/{{billNo}}",
            path_params={"billNo": bill_no},
        )

    def get_bill_related_bills(self, bill_no: str) -> dict:
        """Fetch bills related to the given bill."""
        return self.get(
            f"{self.BILLS_PATH}/{{billNo}}/related_bills",
            path_params={"billNo": bill_no},
        )

    def get_bill_doc_html(self, bill_no: str) -> dict:
        """Fetch HTML document entries for the given bill."""
        return self.get(
            f"{self.BILLS_PATH}/{{billNo}}/doc_html",
            path_params={"billNo": bill_no},
        )

    def get_bill_meets(
        self,
        bill_no: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch meetings related to the given bill."""
        return self.get(
            f"{self.BILLS_PATH}/{{billNo}}/meets",
            params=params,
            path_params={"billNo": bill_no},
        )

    def list_meets(self, params: dict[str, Any] | None = None) -> dict:
        """Fetch meeting list with optional filters."""
        return self.get(self.MEETS_PATH, params=params)

    def get_meet(self, meet_id: str) -> dict:
        """Fetch one meeting by meeting code."""
        return self.get(
            f"{self.MEETS_PATH}/{{id}}",
            path_params={"id": meet_id},
        )

    def get_meet_ivods(
        self,
        meet_id: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch IVODs related to the meeting."""
        return self.get(
            f"{self.MEETS_PATH}/{{id}}/ivods",
            params=params,
            path_params={"id": meet_id},
        )

    def get_meet_bills(
        self,
        meet_id: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch bills related to the meeting."""
        return self.get(
            f"{self.MEETS_PATH}/{{id}}/bills",
            params=params,
            path_params={"id": meet_id},
        )

    def get_meet_interpellations(
        self,
        meet_id: str,
        params: dict[str, Any] | None = None,
    ) -> dict:
        """Fetch interpellations related to the meeting."""
        return self.get(
            f"{self.MEETS_PATH}/{{id}}/interpellations",
            params=params,
            path_params={"id": meet_id},
        )

    def list_interpellations(self, params: dict[str, Any] | None = None) -> dict:
        """Fetch interpellation list with optional filters."""
        return self.get(self.INTERPELLATIONS_PATH, params=params)

    def get_interpellation(self, interpellation_id: str) -> dict:
        """Fetch one interpellation by interpellation ID."""
        return self.get(
            f"{self.INTERPELLATIONS_PATH}/{{id}}",
            path_params={"id": interpellation_id},
        )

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