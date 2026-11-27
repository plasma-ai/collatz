"""Check finite size-window identities and full-future merger diagnostics.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/late_source_green/window_mergers/evidence/main.py

The default runs every retained exact and floating test. Exact inputs include
204775 source/horizon pairs, 2590 boundary inventories, complete collision
bands through K=16, moving families through K=101, weak moments through
selected t=1024, native plus/minus/five witnesses and aligned block counts.
Floating tests use the explicitly listed source bands and calendar cutoffs.
Full-future tests pay the analytic {1,2} tail; generation and integer-overflow
guards fail rather than omit a remainder. Irrational numerical weights are
diagnostics, not interval certificates or infinite estimates. Required checks
remain active under python -O. Dependencies: NumPy, standard library and tools.
Use single-threaded numerical libraries and a memory ceiling. Products are
written only to ignored output/. Cached output grants no verification tier.
"""

from contextlib import redirect_stdout
from pathlib import Path
import runpy
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
UTIL = HERE / 'util'

# Every numeric argument below is a mathematical input, not a cached result.
PROBES = (
    ('exact_windows', []),
    ('window_core', ['20']),
    ('walsh_laws', ['18', '18']),
    ('fractional_norms', ['12,14,16,18,20']),
    ('pair_energy', ['12,16,20']),
    ('collision_budget', ['12,16,20']),
    ('collision_geometry', []),
    ('critical_moments', []),
    ('lorentz_laws', ['18', '18']),
    ('merger_renewal', ['12,16,20']),
)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    old_argv = sys.argv
    sys.path.insert(0, str(UTIL))
    try:
        for name, arguments in PROBES:
            path = UTIL / (name + '.py')
            sys.argv = [str(path), *arguments]
            try:
                with (output / (name + '.jsonl')).open('w') as stream:
                    with redirect_stdout(stream):
                        runpy.run_path(str(path), run_name='__main__')
            except Exception as exc:
                checker.check(name, False, f'{type(exc).__name__}: {exc}')
            else:
                checker.check(name, True)
    finally:
        sys.argv = old_argv
        sys.path.pop(0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
