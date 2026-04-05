#!/usr/bin/env python3
"""E2E test runner for all MCP tools.

Runs each tool with test parameters against the live API.

Usage:
    python tests/test_all_tools.py
"""

import sys
import os
import asyncio
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import tool modules to trigger @mcp.tool() registration
import tools.bill as bill  # noqa: F401
import tools.interpellation as interpellation  # noqa: F401
import tools.legislator as legislator  # noqa: F401
import tools.meet as meet  # noqa: F401

from app import mcp


results = []


def run_test(label: str, fn, **kwargs):
    """Run a single tool test and record the result."""
    print(f"\n{'='*60}")
    print(f"TEST: {label}")
    print(f"{'='*60}")
    try:
        result = fn(**kwargs)
        print("  PASS")
        if isinstance(result, dict):
            for key, value in result.items():
                preview = str(value)
                if len(preview) > 100:
                    preview = preview[:100] + "..."
                print(f"    {key}: {preview}")
        results.append(("PASS", label))
    except Exception as e:
        print(f"  FAIL: {e}")
        traceback.print_exc()
        results.append(("FAIL", label))


def main():
    sample_bill_no = "202110200590000"
    sample_interpellation_id = "11-1-1-1"
    sample_meet_id = "院會-11-5-5"

    # Verify tool count
    tools_list = asyncio.run(mcp.list_tools())
    print(f"Registered tools: {len(tools_list)}")
    for tool in tools_list:
        print(f"  - {tool.name}: {tool.description[:80] if tool.description else 'no description'}")

    print(f"\n{'#'*60}")
    print("RUNNING E2E TESTS")
    print(f"{'#'*60}")

    run_test("list_legislators", legislator.list_legislators, term=11, limit=5)
    run_test("get_legislator", legislator.get_legislator, term=11, name="韓國瑜")
    run_test("get_legislator_meets", legislator.get_legislator_meets, term=11, name="韓國瑜", limit=5)
    run_test("get_legislator_propose_bills", legislator.get_legislator_propose_bills, term=11, name="韓國瑜", limit=5)
    run_test("get_legislator_cosign_bills", legislator.get_legislator_cosign_bills, term=11, name="韓國瑜", limit=5)
    run_test("get_legislator_interpellations", legislator.get_legislator_interpellations, term=11, name="韓國瑜", limit=5)
    run_test("list_bills", bill.list_bills, term=11, limit=5)
    run_test("get_bill", bill.get_bill, bill_no=sample_bill_no)
    run_test("get_bill_related_bills", bill.get_bill_related_bills, bill_no=sample_bill_no)
    run_test("get_bill_doc_html", bill.get_bill_doc_html, bill_no=sample_bill_no)
    run_test("get_bill_meets", bill.get_bill_meets, bill_no=sample_bill_no, limit=5)
    run_test("list_meets", meet.list_meets, term=11, limit=5)
    run_test("get_meet", meet.get_meet, meet_id=sample_meet_id)
    run_test("get_meet_ivods", meet.get_meet_ivods, meet_id=sample_meet_id, limit=5)
    run_test("get_meet_bills", meet.get_meet_bills, meet_id=sample_meet_id, limit=5)
    run_test("get_meet_interpellations", meet.get_meet_interpellations, meet_id=sample_meet_id, limit=5)
    run_test("list_interpellations", interpellation.list_interpellations, term=11, limit=5)
    run_test("get_interpellation", interpellation.get_interpellation, interpellation_id=sample_interpellation_id)

    print(f"\n{'#'*60}")
    print("TEST SUMMARY")
    print(f"{'#'*60}")

    passed = sum(1 for status, _ in results if status == "PASS")
    failed = sum(1 for status, _ in results if status == "FAIL")

    for status, name in results:
        icon = "+" if status == "PASS" else "X"
        print(f"  [{icon}] {name}")

    print(f"\nTotal: {len(results)} | Passed: {passed} | Failed: {failed}")

    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
