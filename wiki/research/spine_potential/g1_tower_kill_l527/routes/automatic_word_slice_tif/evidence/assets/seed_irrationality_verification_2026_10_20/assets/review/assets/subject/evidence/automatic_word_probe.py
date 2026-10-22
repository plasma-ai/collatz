#!/usr/bin/env python3
"""Finite word and pd checks, also included by this folder's main.py.

Run from the repository root with uv run --no-sync python followed by this
file's path. Exact integers; tools.Checker. A few seconds; no output files.
"""

import sys

from main import check_word

from tools import Checker, evidence_parser

if __name__ == '__main__':
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_word(checker)
    sys.exit(checker.finish())
