#!/usr/bin/env python3
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Import tool modules to trigger @mcp.tool() decorator registration.
import tools.bill  # noqa: F401
import tools.interpellation  # noqa: F401
import tools.legislator  # noqa: F401
import tools.meet  # noqa: F401

from app import mcp


def main():
    mcp.run()  # Default stdio transport


if __name__ == "__main__":
    main()
