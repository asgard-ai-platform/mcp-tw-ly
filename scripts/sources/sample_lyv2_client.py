"""Sample script for testing LyV2Client manually.

Usage examples:
  python scripts/sources/sample_lyv2_client.py --list --term 11 --limit 5
  python scripts/sources/sample_lyv2_client.py --term 11 --name 韓國瑜
    python scripts/sources/sample_lyv2_client.py --bill-list --term 11 --limit 5
    python scripts/sources/sample_lyv2_client.py --bill-no 202110200590000
    python scripts/sources/sample_lyv2_client.py --bill-no 202110200590000 --bill-related
    python scripts/sources/sample_lyv2_client.py --meet-list --term 11 --limit 5
    python scripts/sources/sample_lyv2_client.py --meet-id 院會-11-5-5
    python scripts/sources/sample_lyv2_client.py --meet-id 院會-11-5-5 --meet-ivods
"""

from __future__ import annotations

import argparse
import json

from sources import LyV2Client, SourceAPIError


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Test LyV2Client against Legislative Yuan API v2")
    parser.add_argument("--host", default=LyV2Client.DEFAULT_API_HOST, help="API host URL")

    # Shared query options
    parser.add_argument("--term", type=int, default=11, help="Legislative term")
    parser.add_argument("--limit", type=int, default=5, help="Limit for list_legislators")

    # Legislator options (backward compatible)
    parser.add_argument("--name", default=None, help="Legislator name for detail query")
    parser.add_argument("--list", action="store_true", help="Run list_legislators query")

    # Bill options
    parser.add_argument("--bill-list", action="store_true", help="Run list_bills query")
    parser.add_argument("--bill-no", default=None, help="Bill number (議案編號)")
    parser.add_argument("--bill-related", action="store_true", help="Run get_bill_related_bills query")
    parser.add_argument("--bill-doc-html", action="store_true", help="Run get_bill_doc_html query")
    parser.add_argument("--bill-meets", action="store_true", help="Run get_bill_meets query")

    # Meet options
    parser.add_argument("--meet-list", action="store_true", help="Run list_meets query")
    parser.add_argument("--meet-id", default=None, help="Meeting code (會議代碼)")
    parser.add_argument("--meet-ivods", action="store_true", help="Run get_meet_ivods query")
    parser.add_argument("--meet-bills", action="store_true", help="Run get_meet_bills query")
    parser.add_argument("--meet-interpellations", action="store_true", help="Run get_meet_interpellations query")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    client = LyV2Client(api_host=args.host)

    try:
        meet_mode = any([args.meet_list, args.meet_id, args.meet_ivods, args.meet_bills, args.meet_interpellations])
        bill_mode = any([args.bill_list, args.bill_no, args.bill_related, args.bill_doc_html, args.bill_meets])

        if meet_mode and bill_mode:
            raise ValueError("Use either meet options or bill options in a single command")

        if meet_mode:
            if args.meet_list:
                result = client.list_meets(params={"屆": args.term, "limit": args.limit})
            elif args.meet_ivods:
                if not args.meet_id:
                    raise ValueError("--meet-id is required when --meet-ivods is provided")
                result = client.get_meet_ivods(
                    meet_id=args.meet_id,
                    params={"屆": args.term, "limit": args.limit},
                )
            elif args.meet_bills:
                if not args.meet_id:
                    raise ValueError("--meet-id is required when --meet-bills is provided")
                result = client.get_meet_bills(
                    meet_id=args.meet_id,
                    params={"屆": args.term, "limit": args.limit},
                )
            elif args.meet_interpellations:
                if not args.meet_id:
                    raise ValueError("--meet-id is required when --meet-interpellations is provided")
                result = client.get_meet_interpellations(
                    meet_id=args.meet_id,
                    params={"屆": args.term, "limit": args.limit},
                )
            else:
                if not args.meet_id:
                    raise ValueError("--meet-id is required for meet detail query")
                result = client.get_meet(meet_id=args.meet_id)
        elif bill_mode:
            if args.bill_list:
                result = client.list_bills(params={"屆": args.term, "limit": args.limit})
            elif args.bill_related:
                if not args.bill_no:
                    raise ValueError("--bill-no is required when --bill-related is provided")
                result = client.get_bill_related_bills(bill_no=args.bill_no)
            elif args.bill_doc_html:
                if not args.bill_no:
                    raise ValueError("--bill-no is required when --bill-doc-html is provided")
                result = client.get_bill_doc_html(bill_no=args.bill_no)
            elif args.bill_meets:
                if not args.bill_no:
                    raise ValueError("--bill-no is required when --bill-meets is provided")
                result = client.get_bill_meets(
                    bill_no=args.bill_no,
                    params={"屆": args.term, "limit": args.limit},
                )
            else:
                if not args.bill_no:
                    raise ValueError("--bill-no is required for bill detail query")
                result = client.get_bill(bill_no=args.bill_no)
        elif args.list:
            result = client.list_legislators(params={"屆": args.term, "limit": args.limit})
        else:
            if not args.name:
                raise ValueError("--name is required unless --list is provided")
            result = client.get_legislator(term=args.term, name=args.name)

        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    except (SourceAPIError, ValueError) as exc:
        print(str(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
