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


@mcp.tool()
def get_legislator_propose_bills(
    term: int = Field(description="Legislative term (屆)"),
    name: str = Field(description="Legislator name (委員姓名)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    bill_term: Optional[int] = Field(default=None, description="Filter by bill term (屆)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    bill_category: Optional[str] = Field(default=None, description="Filter by bill category (議案類別)"),
    bill_status: Optional[str] = Field(default=None, description="Filter by bill status (議案狀態)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    proposal_source: Optional[str] = Field(default=None, description="Filter by proposal source (提案來源)"),
    bill_no: Optional[str] = Field(default=None, description="Filter by bill number (議案編號)"),
    proposal_no: Optional[str] = Field(default=None, description="Filter by proposal number (提案編號)"),
    serial_no: Optional[str] = Field(default=None, description="Filter by serial number (字號)"),
    law_id: Optional[str] = Field(default=None, description="Filter by related law ID (法律編號)"),
    proposal_date: Optional[str] = Field(
        default=None,
        description="Filter by proposal date in YYYY-MM-DD format (提案日期)",
    ),
) -> dict:
    """Get bills proposed by a legislator."""
    params = {
        "page": page,
        "limit": limit,
    }
    if bill_term is not None:
        params["屆"] = bill_term
    if session is not None:
        params["會期"] = session
    if bill_category:
        params["議案類別"] = bill_category
    if bill_status:
        params["議案狀態"] = bill_status
    if meeting_code:
        params["會議代碼"] = meeting_code
    if proposal_source:
        params["提案來源"] = proposal_source
    if bill_no:
        params["議案編號"] = bill_no
    if proposal_no:
        params["提案編號"] = proposal_no
    if serial_no:
        params["字號"] = serial_no
    if law_id:
        params["法律編號"] = law_id
    if proposal_date:
        params["提案日期"] = proposal_date

    client = get_lyv2_client()

    try:
        return client.get_legislator_propose_bills(term=term, name=name, params=params)
    except SourceAPIError as exc:
        return {
            "error": True,
            "status_code": exc.status_code,
            "endpoint": exc.endpoint,
            "message": exc.message,
        }


@mcp.tool()
def get_legislator_cosign_bills(
    term: int = Field(description="Legislative term (屆)"),
    name: str = Field(description="Legislator name (委員姓名)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    bill_term: Optional[int] = Field(default=None, description="Filter by bill term (屆)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    bill_category: Optional[str] = Field(default=None, description="Filter by bill category (議案類別)"),
    bill_status: Optional[str] = Field(default=None, description="Filter by bill status (議案狀態)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    proposal_source: Optional[str] = Field(default=None, description="Filter by proposal source (提案來源)"),
    bill_no: Optional[str] = Field(default=None, description="Filter by bill number (議案編號)"),
    proposal_no: Optional[str] = Field(default=None, description="Filter by proposal number (提案編號)"),
    serial_no: Optional[str] = Field(default=None, description="Filter by serial number (字號)"),
    law_id: Optional[str] = Field(default=None, description="Filter by related law ID (法律編號)"),
    proposal_date: Optional[str] = Field(
        default=None,
        description="Filter by proposal date in YYYY-MM-DD format (提案日期)",
    ),
) -> dict:
    """Get bills co-signed by a legislator."""
    params = {
        "page": page,
        "limit": limit,
    }
    if bill_term is not None:
        params["屆"] = bill_term
    if session is not None:
        params["會期"] = session
    if bill_category:
        params["議案類別"] = bill_category
    if bill_status:
        params["議案狀態"] = bill_status
    if meeting_code:
        params["會議代碼"] = meeting_code
    if proposal_source:
        params["提案來源"] = proposal_source
    if bill_no:
        params["議案編號"] = bill_no
    if proposal_no:
        params["提案編號"] = proposal_no
    if serial_no:
        params["字號"] = serial_no
    if law_id:
        params["法律編號"] = law_id
    if proposal_date:
        params["提案日期"] = proposal_date

    client = get_lyv2_client()

    try:
        return client.get_legislator_cosign_bills(term=term, name=name, params=params)
    except SourceAPIError as exc:
        return {
            "error": True,
            "status_code": exc.status_code,
            "endpoint": exc.endpoint,
            "message": exc.message,
        }


@mcp.tool()
def get_legislator_interpellations(
    term: int = Field(description="Legislative term (屆)"),
    name: str = Field(description="Legislator name (委員姓名)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    interpellator: Optional[str] = Field(default=None, description="Filter by interpellator name (質詢委員)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
) -> dict:
    """Get interpellations where the legislator is the interpellator."""
    params = {
        "page": page,
        "limit": limit,
    }
    if interpellator:
        params["質詢委員"] = interpellator
    if session is not None:
        params["會期"] = session
    if meeting_code:
        params["會議代碼"] = meeting_code

    client = get_lyv2_client()

    try:
        return client.get_legislator_interpellations(term=term, name=name, params=params)
    except SourceAPIError as exc:
        return {
            "error": True,
            "status_code": exc.status_code,
            "endpoint": exc.endpoint,
            "message": exc.message,
        }