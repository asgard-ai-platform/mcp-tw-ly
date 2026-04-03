"""Transport-agnostic source abstraction."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class BaseSource(ABC):
    """Abstract source contract for all transport implementations."""

    @abstractmethod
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
        """Perform a request against the underlying transport."""
