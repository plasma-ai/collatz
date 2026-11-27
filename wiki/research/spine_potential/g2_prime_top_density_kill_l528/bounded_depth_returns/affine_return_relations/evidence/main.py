"""Exact finite evidence for signed affine return certificates and their limits.

Run from the repository root with uv run --no-sync python followed by this path.
The full deterministic check uses Python integers, fractions, and python-flint,
plus the shared Checker. It checks actual ordered deposits, literal integer
histories on three maps, complete scalar content, row-lattice lifts, image
saturation, and finite full-prefix comparisons. Mathematical checks survive -O.
It writes disposable JSON only to the ignored output directory and normally
finishes within two minutes in one process. Infinite statements depend on the
written proofs; no finite sample supplies a fixed-seed occurrence theorem.
"""

from __future__ import annotations

import contextlib
import io
from pathlib import Path

from util import (
    adaptive,
    completion_examples,
    image_lattice,
    relations,
    saturation,
    window_lattices,
)
from util.arithmetic import orbit_blocks, word
from util.guards import require

from tools import Checker, evidence_parser


def controls_and_repetition():
    for q, sign, seed, depths in (
        (3, -1, 4, (2,)),
        (3, -1, 16, (4, 3, 0, 0)),
        (5, 1, 4, (2, 0, 0)),
        (3, 1, 2, (1,)),
    ):
        states = orbit_blocks(seed, depths, q, sign)
        require(states[-1] == seed, 'literal control cycle returns to its seed')
        odd, length, deposit = word(depths, q, sign)
        require(
            (q**odd - 2**length) * seed + deposit == 0, 'cycle form evaluates to zero'
        )
        require(
            (seed - sign) % (q - 2) == 0, 'control uses the correct shifted lattice'
        )
    # Exposed small-rank witness: equal length-six windows at starts 0 and 3.
    bits = [0, 1, 1] * 10
    require(bits[:6] == bits[3:9], 'the two specified windows are identical')
    from flint import fmpz_mat

    require(
        fmpz_mat([bits[i : i + 6] for i in range(13)]).rank() == 3,
        'window rank is three',
    )
    odd, length, deposit = word([2, 3, 3, 2, 3, 2])
    require(
        (3**odd - 2**length, deposit) == (12251755, 16614796),
        'the repeated-period coefficients are exact',
    )
    require(
        115 * (12251755 + 16614796) <= 287 * 243**3, 'rank-alternative height bound'
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    (Path(__file__).resolve().parent / 'output').mkdir(exist_ok=True)
    checker = Checker()
    groups = (
        ('signed relations on literal and modular histories', relations.history_tests),
        ('deep three-type primitive cancellation', relations.deep_counterexample),
        (
            'deep interiors with shallow formal pd anchors',
            relations.pd_deep_counterexample,
        ),
        ('control cycles and the exact small-rank witness', controls_and_repetition),
        ('integral completion and the monic counterexample', adaptive.run),
        ('rank-aware structured completion', window_lattices.run),
        ('rational-span and nonunit completion exceptions', completion_examples.run),
        ('complete images and integer-root separation', image_lattice.run),
        ('odd saturation with full slow-depth prefixes', saturation.run),
    )
    for name, check in groups:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                check()
            checker.check(name, True)
        except Exception as error:
            checker.check(name, False, f'{type(error).__name__}: {error}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
