#!/usr/bin/env python3
"""Canonical entrypoint for paper-check --full replay (pure NumPy + mpmath, no SciPy)."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from boundary_scan import run_boundary_scan  # noqa: E402
from verify import verify_all  # noqa: E402


def main() -> int:
    verify_all()
    print()
    run_boundary_scan()
    print("\nALL PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
