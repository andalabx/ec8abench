#!/usr/bin/env python3
"""Repo wrapper for the shipped check (T912).

The implementation lives in ec8abench.checks.gen_scores so an installed
wheel can run it as python3 -m ec8abench.checks.gen_scores. This path form
keeps the existing Makefile targets and tests working unchanged.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ec8abench.checks.gen_scores import main

if __name__ == "__main__":
    raise SystemExit(main())
