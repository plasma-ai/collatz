"""Exact evidence for guarded returns, paid source ranks and word cancellation.

The default runs every check declared on the accompanying evidence page.
It uses integer, Fraction and exact SymPy polynomial arithmetic; expected
runtime is under a few minutes. It does not certify universal cycle exclusion,
an arbitrary-radius lifetime bound, or independent verification.
"""

import sys
from pathlib import Path

# Reuse the owning argument's retained arithmetic and context helpers.
OWNER = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(OWNER/'evidence'))

from tools import evidence_parser
from util import (
    full_return_payment,
    paid_return_lattice,
    paid_source_rank,
    periodic_coincidence,
    source_contexts,
    word_content,
)
from util.checks import CHECKER


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    actual_c = source_contexts.K//5
    try:
        for module in (
            full_return_payment,
            paid_return_lattice,
            word_content,
            periodic_coincidence,
            paid_source_rank,
        ):
            source_contexts.C = actual_c
            module.check_all()
    finally:
        source_contexts.C = actual_c
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
