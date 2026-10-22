#!/usr/bin/env python3
"""Finite four-series identities, also included by this folder's main.py.

Run from the repository root with uv run --no-sync python followed by this
file's path. Exact integers mod 2^16384; tools.Checker. A few seconds;
no output files. This does not check a Mahler lifting theorem.
"""

import sys

from main import check_mahler

from tools import Checker, evidence_parser

if __name__ == '__main__':
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_mahler(checker)
    sys.exit(checker.finish())
