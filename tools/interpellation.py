"""Interpellation MCP tools."""

from typing import Optional

from pydantic import Field

from app import mcp
from services import get_lyv2_client
from sources import SourceAPIError


def _format_source_api_error(exc: SourceAPIError) -> dict:
    return {
        "error": True,
        "status_code": exc.status_code,
        "endpoint": exc.endpoint,
        "message": exc.message,
    }


@mcp.tool()
def list_interpellations(
    interpellator: Optional[str] = Field(default=None, description="Filter by interpellator name (質詢委員)"),
    term: Optional[int] = Field(default=None, description="Filter by legislative term (屆)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    output_fields: Optional[list[str]] = Field(default=None, description="Limit returned fields"),
) -> dict:
    """List interpellations from LY API v2 with optional filters."""
    params = {
        "page": page,
        "limit": limit,
    }
    if interpellator:
        params["質詢委員"] = interpellator
    if term is not None:
        params["屆"] = term
    if session is not None:
        params["會期"] = session
    if meeting_code:
        params["會議代碼"] = meeting_code
    if output_fields:
        params["output_fields"] = output_fields

    client = get_lyv2_client()
    try:
        return client.list_interpellations(params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_interpellation(
    interpellation_id: str = Field(description="Interpellation ID (質詢編號)"),
) -> dict:
    """Get a single interpellation by interpellation ID."""
    client = get_lyv2_client()
    try:
        return client.get_interpellation(interpellation_id=interpellation_id)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)
