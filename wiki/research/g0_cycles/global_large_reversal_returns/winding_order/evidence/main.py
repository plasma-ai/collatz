"""Exact evidence for L2068--L2072 and the seed-shadow failures.

Run from the repository root:
uv run --no-sync python wiki/research/g0_cycles/global_large_reversal_returns/winding_order/evidence/main.py

No quick subset. Uses exact integers and Fraction, with explicit exceptions
that remain active under Python -O. Regenerates all witnesses from their
specified words or seeds. Expected runtime under one minute.
The infinite winding tails consume L328 with its published-source
qualification; the program checks the exact tail certificates, not Rhin's
proof. The H31 modular control consumes the word classified by L2002 and
does not rerun that exhaustive classification.
"""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    summary = Checker()
    for module, label in [
        (
            'winding',
            'two all-count families and one ordinary integer cycle refuting the extension',
        ),
        (
            'congruence',
            'complete 45-vertex graph, common paired residue lifts and literal controls',
        ),
        (
            'shadow',
            'exact shadow boundary, coupled carry law, seed prefixes and signed cycles',
        ),
    ]:
        try:
            # Helpers print optional exact diagnostics. The entry point reports
            # fresh checks; no cached output is an input or a success condition.
            with redirect_stdout(StringIO()):
                runpy.run_path(str(HERE / 'util' / f'{module}.py'))
            summary.check(label, True)
        except Exception as exc:
            summary.check(label, False, repr(exc))
    return summary.finish()


if __name__ == '__main__':
    raise SystemExit(main())
