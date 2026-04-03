"""Lightweight service container for shared clients."""

from __future__ import annotations

import os
from typing import Optional

from sources import LyV2Client

_lyv2_client: Optional[LyV2Client] = None


def _get_env_int(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None:
        return default
    try:
        return int(value)
    except ValueError:
        return default


def get_lyv2_client() -> LyV2Client:
    """Get shared LyV2Client instance (lazy singleton)."""
    global _lyv2_client

    if _lyv2_client is None:
        api_host = os.getenv("LYV2_API_HOST", LyV2Client.DEFAULT_API_HOST)
        retries = _get_env_int("LYV2_RETRIES", 3)
        timeout = _get_env_int("LYV2_TIMEOUT", 60)

        _lyv2_client = LyV2Client(
            api_host=api_host,
            retries=retries,
            timeout=timeout,
        )

    return _lyv2_client


def reset_container() -> None:
    """Reset cached services. Useful for tests."""
    global _lyv2_client
    _lyv2_client = None
