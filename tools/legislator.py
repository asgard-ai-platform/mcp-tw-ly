"""Legislator MCP tools."""

from typing import Optional

from pydantic import Field

from app import mcp
from services import get_lyv2_client
from sources import SourceAPIError


@mcp.tool()
def list_legislators(
    term: Optional[int] = Field(default=None, description="Filter by legislative term (屆)") ,
    party: Optional[str] = Field(default=None, description="Filter by party name (黨籍)"),
    constituency: Optional[str] = Field(default=None, description="Filter by constituency name (選區名稱)"),
    legislator_history_id: Optional[int] = Field(
        default=None,
        description="Filter by historical legislator ID (歷屆立法委員編號)",
    ),
    name: Optional[str] = Field(default=None, description="Filter by legislator name (委員姓名)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
) -> dict:
    """List legislators from LY API v2 with optional filters."""
    params = {
        "page": page,
        "limit": limit,
    }
    if term is not None:
        params["屆"] = term
    if party:
        params["黨籍"] = party
    if constituency:
        params["選區名稱"] = constituency
    if legislator_history_id is not None:
        params["歷屆立法委員編號"] = legislator_history_id
    if name:
        params["委員姓名"] = name

    client = get_lyv2_client()

    try:
        return client.list_legislators(params=params)
    except SourceAPIError as exc:
        return {
            "error": True,
            "status_code": exc.status_code,
            "endpoint": exc.endpoint,
            "message": exc.message,
        }


@mcp.tool()
def get_legislator(
    term: int = Field(description="Legislative term (屆)"),
    name: str = Field(description="Legislator name (委員姓名)"),
) -> dict:
    """Get a single legislator by term and name."""
    client = get_lyv2_client()

    try:
        return client.get_legislator(term=term, name=name)
    except SourceAPIError as exc:
        return {
            "error": True,
            "status_code": exc.status_code,
            "endpoint": exc.endpoint,
            "message": exc.message,
        }


@mcp.tool()
def get_legislator_meets(
    term: int = Field(description="Legislative term (屆)"),
    name: str = Field(description="Legislator name (委員姓名)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    meeting_kind: Optional[str] = Field(default=None, description="Filter by meeting kind (會議種類)"),
    date: Optional[str] = Field(default=None, description="Filter by meeting date in YYYY-MM-DD format (日期)"),
    committee_code: Optional[int] = Field(default=None, description="Filter by committee code (委員會代號)"),
) -> dict:
    """Get meetings attended by a legislator."""
    params = {
        "page": page,
        "limit": limit,
    }
    if meeting_code:
        params["會議代碼"] = meeting_code
    if session is not None:
        params["會期"] = session
    if meeting_kind:
        params["會議種類"] = meeting_kind
    if date:
        params["日期"] = date
    if committee_code is not None:
        params["委員會代號"] = committee_code

    client = get_lyv2_client()

    try:
        return client.get_legislator_meets(term=term, name=name, params=params)
    except SourceAPIError as exc:
        return {
            "error": True,
            "status_code": exc.status_code,
            "endpoint": exc.endpoint,
            "message": exc.message,
        }