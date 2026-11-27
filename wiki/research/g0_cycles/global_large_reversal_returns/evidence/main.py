"""Exact finite evidence for the constant-height arithmetic criteria.

Run from the repository root with uv run --no-sync python followed by this
path. Full declared suite, no quick subset. Python integers and Fraction only;
no external files, numerical tolerance, or stored success results. See the
owning evidence page for scopes, domains, and limitations.
"""
from pathlib import Path
import runpy
import sys
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
SUITES = (
    ('shadows', 'digital clocks, one-run and mixed motifs, seven control cycles'),
    ('rotation', 'actual-root identity, repeated defects, size-bound failure'),
    ('lattice', 'equal-prefix residue trap and actual-prefix bound'),
    ('two_runs', 'two-run anchor bounds and residue-trap consequence'),
    ('weighted', 'weighted cancellation and denominator-cost failure'),
    ('digits', 'equal-denominator compensation and unequal-denominator failure'),
    ('unequal', 'unequal-length common-residue alphabets'),
    ('rational_family', 'full paired rational words and all clock magnitudes'),
    ('terminal', 'terminal-shadow residues and unique positive entries'),
)

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for module, scope in SUITES:
        try:
            runpy.run_path(str(HERE / 'util' / (module + '.py')), run_name='__main__')
        except Exception as exc:
            checker.check(scope, False, repr(exc))
            return checker.finish()
        checker.check(scope, True)
    return checker.finish()

if __name__ == '__main__':
    raise SystemExit(main())
