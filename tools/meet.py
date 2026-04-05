"""Meet MCP tools."""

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


def _build_meets_params(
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


def _build_meet_ivods_params(
    term: Optional[int],
    session: Optional[int],
    meet_code: Optional[str],
    legislator_name: Optional[str],
    committee_code: Optional[int],
    meeting_data_code: Optional[str],
    date: Optional[str],
    video_type: Optional[str],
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
    if meet_code:
        params["會議.會議代碼"] = meet_code
    if legislator_name:
        params["委員名稱"] = legislator_name
    if committee_code is not None:
        params["會議資料.委員會代碼"] = committee_code
    if meeting_data_code:
        params["會議資料.會議代碼"] = meeting_data_code
    if date:
        params["日期"] = date
    if video_type:
        params["影片種類"] = video_type
    if output_fields:
        params["output_fields"] = output_fields
    return params


def _build_meet_bills_params(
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


def _build_meet_interpellations_params(
    interpellator: Optional[str],
    term: Optional[int],
    session: Optional[int],
    meeting_code: Optional[str],
    page: int,
    limit: int,
    output_fields: Optional[list[str]],
) -> dict:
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
    return params


@mcp.tool()
def list_meets(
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
    """List meetings from LY API v2 with optional filters."""
    params = _build_meets_params(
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
        return client.list_meets(params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_meet(
    meet_id: str = Field(description="Meeting code (會議代碼)"),
) -> dict:
    """Get a single meeting by meeting code."""
    client = get_lyv2_client()
    try:
        return client.get_meet(meet_id=meet_id)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_meet_ivods(
    meet_id: str = Field(description="Meeting code (會議代碼)"),
    term: Optional[int] = Field(default=None, description="Filter by legislative term (屆)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    meet_code: Optional[str] = Field(default=None, description="Filter by nested meeting code (會議.會議代碼)"),
    legislator_name: Optional[str] = Field(default=None, description="Filter by legislator name (委員名稱)"),
    committee_code: Optional[int] = Field(default=None, description="Filter by committee code (會議資料.委員會代碼)"),
    meeting_data_code: Optional[str] = Field(default=None, description="Filter by meeting data code (會議資料.會議代碼)"),
    date: Optional[str] = Field(default=None, description="Filter by date in YYYY-MM-DD format (日期)"),
    video_type: Optional[str] = Field(default=None, description="Filter by video type Clip or Full (影片種類)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    output_fields: Optional[list[str]] = Field(default=None, description="Limit returned fields"),
) -> dict:
    """Get IVOD entries related to the given meeting."""
    params = _build_meet_ivods_params(
        term=term,
        session=session,
        meet_code=meet_code,
        legislator_name=legislator_name,
        committee_code=committee_code,
        meeting_data_code=meeting_data_code,
        date=date,
        video_type=video_type,
        page=page,
        limit=limit,
        output_fields=output_fields,
    )

    client = get_lyv2_client()
    try:
        return client.get_meet_ivods(meet_id=meet_id, params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_meet_bills(
    meet_id: str = Field(description="Meeting code (會議代碼)"),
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
    """Get bills related to the given meeting."""
    params = _build_meet_bills_params(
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
        return client.get_meet_bills(meet_id=meet_id, params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)


@mcp.tool()
def get_meet_interpellations(
    meet_id: str = Field(description="Meeting code (會議代碼)"),
    interpellator: Optional[str] = Field(default=None, description="Filter by interpellator name (質詢委員)"),
    term: Optional[int] = Field(default=None, description="Filter by legislative term (屆)"),
    session: Optional[int] = Field(default=None, description="Filter by legislative session (會期)"),
    meeting_code: Optional[str] = Field(default=None, description="Filter by meeting code (會議代碼)"),
    page: int = Field(default=1, ge=1, description="Page number"),
    limit: int = Field(default=20, ge=1, le=100, description="Items per page"),
    output_fields: Optional[list[str]] = Field(default=None, description="Limit returned fields"),
) -> dict:
    """Get interpellations related to the given meeting."""
    params = _build_meet_interpellations_params(
        interpellator=interpellator,
        term=term,
        session=session,
        meeting_code=meeting_code,
        page=page,
        limit=limit,
        output_fields=output_fields,
    )

    client = get_lyv2_client()
    try:
        return client.get_meet_interpellations(meet_id=meet_id, params=params)
    except SourceAPIError as exc:
        return _format_source_api_error(exc)