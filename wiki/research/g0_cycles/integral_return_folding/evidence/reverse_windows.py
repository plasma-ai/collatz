# evidence: entry
"""Replay six complete backward layers of the fixed-H Q O P Q state test.

From the repository root:
uv run --no-sync python -O \
    wiki/research/g0_cycles/integral_return_folding/evidence/reverse_windows.py

Default and --quick check the same six layers, using exact rational arithmetic
and every target bit word of lengths three and five. Allow a few minutes and
1 GiB. No external inputs are needed. This preserves a finite first test of a
proposed backward boundary, not a proof of an unbounded invariant or of L526.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

State = tuple[int, F]
BITS = {'P': (1, 1, 0), 'Q': (1, 1, 0, 1, 0)}
SOURCE = {'P': (3, 2, 5), 'Q': (5, 3, 23)}
COUNTS = (4, 27, 167, 983, 6029, 37205, 232117)


def numeral(bits: tuple[int, ...]) -> int:
    """Compose the chronological shortcut numerator."""
    n = 0
    for i, e in enumerate(bits):
        n = 3**e * n + e * 2**i
    return n


TARGETS = {
    a: tuple((sum(v), numeral(v)) for v in product((0, 1), repeat=a)) for a in (3, 5)
}


def allowed(state: State) -> bool:
    """Impose only the proved normalized-integrality condition."""
    d, c = state
    return (c / F(3) ** min(d, 0)).denominator == 1


def forward(state: State, name: str) -> State:
    """Recheck every admitted predecessor by forced shortcut parities."""
    d, c = state
    for e in BITS[name]:
        f = (e + c.numerator) % 2
        d += e - f
        c = (3**e * c + F(3) ** d * f - e) / 2
        if c.denominator % 2 == 0:
            raise RuntimeError('even carry denominator')
    return d, c


def previous(state: State, name: str) -> Iterator[State]:
    """Enumerate every target bit word and check the inverse identity."""
    d, c = state
    a, k, ns = SOURCE[name]
    for h, nt in TARGETS[a]:
        old = d - k + h, (2**a * c + ns - F(3) ** d * nt) / 3**k
        if allowed(old):
            if forward(old, name) != state:
                raise RuntimeError('reverse identity mismatch')
            yield old


def main() -> int:
    """Recompute the complete finite predecessor sets, with no state cap."""
    evidence_parser(__doc__).parse_args()
    check = Checker(quiet=True)
    seen = {(sum(v) - 2, F(-11 - numeral(v), 9)) for v in product((0, 1), repeat=3)}
    seen = {state for state in seen if allowed(state)}
    check.check(
        'four admissible terminal states',
        seen == {(-2, F(-11, 9)), (-1, F(-4, 3)), (-1, F(-5, 3)), (0, F(-2))},
    )
    frontier = set(seen)
    for depth in range(1, 7):
        new = {
            old
            for state in frontier
            for name in 'PQ'
            for old in previous(state, name)
            if old not in seen
        }
        seen.update(new)
        frontier = new
        check.check(
            f'complete layer {depth} cumulative count', len(seen) == COUNTS[depth]
        )
        check.check(f'layer {depth} boundary', all(d <= 0 for d, _ in seen))
        check.check(
            f'layer {depth} zero boundary',
            {state for state in seen if state[0] == 0} == {(0, F(-2))},
        )
        print(f'depth={depth} cumulative={len(seen)} new={len(new)}', flush=True)
    check.check(
        'initial defect state absent through six layers', (2, F(-1)) not in seen
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
