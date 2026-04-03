"""Sample script for testing LyV2Client manually.

Usage examples:
  python scripts/sources/sample_lyv2_client.py --list --term 11 --limit 5
  python scripts/sources/sample_lyv2_client.py --term 11 --name 韓國瑜
"""

from __future__ import annotations

import argparse
import json

from sources import LyV2Client, SourceAPIError


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Test LyV2Client against Legislative Yuan API v2")
    parser.add_argument("--host", default=LyV2Client.DEFAULT_API_HOST, help="API host URL")
    parser.add_argument("--term", type=int, default=11, help="Legislative term")
    parser.add_argument("--name", default=None, help="Legislator name for detail query")
    parser.add_argument("--list", action="store_true", help="Run list_legislators query")
    parser.add_argument("--limit", type=int, default=5, help="Limit for list_legislators")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    client = LyV2Client(api_host=args.host)

    try:
        if args.list:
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
