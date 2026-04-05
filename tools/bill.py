"""Bill MCP tools."""

from typing import Optional

from pydantic import Field

from app import mcp
from services import get_lyv2_client
from sources import SourceAPIError


def _build_bill_list_params(
    term: Optional[int],
    session: Optional[int],
    bill_flow_status: Optional[str],
    bill_category: Optional[str],
    proposer: Optional[str],
    cosponsor: Optional[str],
    law_id: Optional[str],
    bill_status: Optional[str],
    meeting_code: Optional[str],
    proposal_source: Optional[str],
    bill_no: Optional[str],
    proposal_no: Optional[str],
    serial_no: Optional[str],
    article_id: Optional[str],
    proposal_date: Optional[str],
    proposal_unit_or_proposer: Optional[str],
    page: int,
    limit: int,
    output_fields: Optional[list[str]],
) -> dict:
    params = {
        "page": page,
        "limit": limit,
    }
    if term is not None:
        params["屆"] = term
    if session is not None:
        params["會期"] = session
    if bill_flow_status:
        params["議案流程.狀態"] = bill_flow_status
    if bill_category:
        params["議案類別"] = bill_category
    if proposer:
        params["提案人"] = proposer
    if cosponsor:
        params["連署人"] = cosponsor
    if law_id:
        params["法律編號"] = law_id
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
    if article_id:
        params["法條編號"] = article_id
    if proposal_date:
        params["提案日期"] = proposal_date
    if proposal_unit_or_proposer:
        params["提案單位/提案委員"] = proposal_unit_or_proposer
    if output_fields:
        params["output_fields"] = output_fields

    return params


def _build_bill_meets_params(
    term: Optional[int],
    meeting_code: Optional[str],
    session: Optional[int],
    meeting_kind: Optional[str],
    attendee: Optional[str],
    date: Optional[str],
    committee_code: Optional[int],
    meeting_no: Optional[str],
    related_bill_no: Optional[str],
    related_law_id: Optional[str],
    page: int,
    limit: int,
    output_fields: Optional[list[str]],
) -> dict:
    params = {
        "page": page,
        "limit": limit,
    }
    if term is not None:
        params["屆"] = term
    if meeting_code:
        params["會議代碼"] = meeting_code
    if session is not None:
        params["會期"] = session
    if meeting_kind:
        params["會議種類"] = meeting_kind
    if attendee:
        params["會議資料.出席委員"] = attendee
    if date:
        params["日期"] = date
    if committee_code is not None:
        params["委員會代號"] = committee_code
    if meeting_no:
        params["會議資料.會議編號"] = meeting_no
    if related_bill_no:
        params["議事網資料.關係文書.議案.議案編號"] = related_bill_no
    if related_law_id:
        params["議事網資料.關係文書.議案.法律編號"] = related_law_id
    if output_fields:
        params["output_fields"] = output_fields

    return params


def _format_source_api_error(exc: SourceAPIError) -> dict:
    return {
        "error": True,
        "status_code": exc.status_code,
        "endpoint": exc.endpoint,
        "message": exc.message,
    }


@mcp.tool()
def list_bills(
    term: Optional[int] = Field(default=None, description="Filter by legislative term (屆)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    bill_flow_status: Optional[str] = Field(
        default=None,
        description="Filter by historical bill flow status (議案流程.狀態)",
    ),
    bill_category: Optional[str] = Field(default=None, description="Filter by bill category (議案類別)"),
    proposer: Optional[str] = Field(default=None, description="Filter by proposer name (提案人)"),
    cosponsor: Optional[str] = Field(default=None, description="Filter by cosponsor name (連署人)"),
    law_id: Optional[str] = Field(default=None, description="Filter by related law ID (法律編號)"),
    bill_status: Optional[str] = Field(default=None, description="Filter by current bill status (議案狀態)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    proposal_source: Optional[str] = Field(default=None, description="Filter by proposal source (提案來源)"),
    bill_no: Optional[str] = Field(default=None, description="Filter by bill number (議案編號)"),
    proposal_no: Optional[str] = Field(default=None, description="Filter by proposal number (提案編號)"),
    serial_no: Optional[str] = Field(default=None, description="Filter by serial number (字號)"),
    article_id: Optional[str] = Field(default=None, description="Filter by article ID (法條編號)"),
    proposal_date: Optional[str] = Field(
        default=None,
        description="Filter by proposal date in YYYY-MM-DD format (提案日期)",
    ),
    proposal_unit_or_proposer: Optional[str] = Field(
        default=None,
        description="Filter by proposal unit or proposer text (提案單位/提案委員)",
    ),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    output_fields: Optional[list[str]] = Field(default=None, description="Limit returned fields"),
) -> dict:
    """List bills from LY API v2 with optional filters."""
    params = _build_bill_list_params(
        term=term,
        session=session,
        bill_flow_status=bill_flow_status,
        bill_category=bill_category,
        proposer=proposer,
        cosponsor=cosponsor,
        law_id=law_id,
        bill_status=bill_status,
        meeting_code=meeting_code,
        proposal_source=proposal_source,
        bill_no=bill_no,
        proposal_no=proposal_no,
        serial_no=serial_no,
        article_id=article_id,
        proposal_date=proposal_date,
        proposal_unit_or_proposer=proposal_unit_or_proposer,
        page=page,
        limit=limit,
        output_fields=output_fields,
    )

    client = get_lyv2_client()

    try:
        return client.list_bills(params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_bill(
    bill_no: str = Field(description="Bill number (議案編號)"),
) -> dict:
    """Get a single bill by bill number."""
    client = get_lyv2_client()

    try:
        return client.get_bill(bill_no=bill_no)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_bill_related_bills(
    bill_no: str = Field(description="Bill number (議案編號)"),
) -> dict:
    """Get bills related to the given bill."""
    client = get_lyv2_client()

    try:
        return client.get_bill_related_bills(bill_no=bill_no)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_bill_doc_html(
    bill_no: str = Field(description="Bill number (議案編號)"),
) -> dict:
    """Get HTML document entries for the given bill."""
    client = get_lyv2_client()

    try:
        return client.get_bill_doc_html(bill_no=bill_no)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_bill_meets(
    bill_no: str = Field(description="Bill number (議案編號)"),
    term: Optional[int] = Field(default=None, description="Filter by legislative term (屆)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    meeting_kind: Optional[str] = Field(default=None, description="Filter by meeting kind (會議種類)"),
    attendee: Optional[str] = Field(default=None, description="Filter by attendee name (會議資料.出席委員)"),
    date: Optional[str] = Field(default=None, description="Filter by date in YYYY-MM-DD format (日期)"),
    committee_code: Optional[int] = Field(default=None, description="Filter by committee code (委員會代號)"),
    meeting_no: Optional[str] = Field(default=None, description="Filter by meeting number (會議資料.會議編號)"),
    related_bill_no: Optional[str] = Field(
        default=None,
        description="Filter by related bill number in meeting documents (議事網資料.關係文書.議案.議案編號)",
    ),
    related_law_id: Optional[str] = Field(
        default=None,
        description="Filter by related law ID in meeting documents (議事網資料.關係文書.議案.法律編號)",
    ),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    output_fields: Optional[list[str]] = Field(default=None, description="Limit returned fields"),
) -> dict:
    """Get meetings related to the given bill."""
    params = _build_bill_meets_params(
        term=term,
        meeting_code=meeting_code,
        session=session,
        meeting_kind=meeting_kind,
        attendee=attendee,
        date=date,
        committee_code=committee_code,
        meeting_no=meeting_no,
        related_bill_no=related_bill_no,
        related_law_id=related_law_id,
        page=page,
        limit=limit,
        output_fields=output_fields,
    )

    client = get_lyv2_client()

    try:
        return client.get_bill_meets(bill_no=bill_no, params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)