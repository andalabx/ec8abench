#!/usr/bin/env bash
# Repo wrapper (T912): the implementation is ec8abench.checks.check_sync,
# also runnable from an installed wheel. Argument handling is unchanged.
set -u
ROOT="$(cd "$(dirname "$0")/.." 2>/dev/null && pwd)"
PYTHONPATH="$ROOT${PYTHONPATH:+:$PYTHONPATH}" exec python3 -m ec8abench.checks.check_sync "$@"
