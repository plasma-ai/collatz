"""Replay positive reflection certificates in every specified mixed-adic neighborhood.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5829_mixed_guard_cover_barrier/evidence/main.py

All inputs are embedded and arithmetic is exact. Runtime is seconds.
Failed guards raise even under python -O. The written proof states the
bridge from finite checks to any claimed infinite conclusion.
"""

from pathlib import Path
import runpy

from tools import Checker, evidence_parser

_core = runpy.run_path(
    str(
        Path(__file__).resolve().parents[2]
        / 'L5824_negative_reserve_minima/evidence/util/core.py'
    )
)
require = _core['require']
step = _core['step']
branch = _core['branch']
forward = _core['forward']
inverse = _core['inverse']
endpoint = _core['endpoint']
shadow_inverse = _core['shadow_inverse']
smaller = _core['smaller']
minimum = _core['minimum']
terminal_charge = _core['terminal_charge']
smaller_union = _core['smaller_union']
native_minimum = _core['native_minimum']


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    for ell in range(1, 9):
        period = 2 * 3 ** (ell - 1)
        for k in (1, 4, 16, 64):
            h = 1 + period * ((max(k, 1) - 1 + period - 1) // period)
            n = 2**h - 1
            check.check(
                f'mixed residues {k},{ell}',
                n % (2**k) == 2**k - 1 and n % (3**ell) == 1,
            )
            x = n
            for _ in range(h):
                require(branch(x) == 'o', 'Reflection odd guard')
                x = step(x)
            require(branch(x) == 'p', 'Reflection exit guard')
            x = step(x)
            m = endpoint(x, 'U' + 'V' * (h - 1))
            check.check(f'smaller endpoint {k},{ell}', m == (n - 1) // 2 < n)
            for _ in range(h):
                m = step(m)
            check.check(f'common future {k},{ell}', m == x)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
