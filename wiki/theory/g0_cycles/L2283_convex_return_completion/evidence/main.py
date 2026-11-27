"""Exact author evidence for L2283's failure of convex completion.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2283_convex_return_completion/evidence/main.py
Checks all positive four-step exponent words starting with 1 and summing to 6,
the two guarded rational return paths, their false integral convex image,
the separate integer-supported moment-balanced false self-loop, and the true
three-step completion test. Exact integers/Fractions; standard library and
tools.Checker; runtime under a second. No files read or written. Does not test
an unbounded family or relax the source-sharing condition of literal cycles.
"""
from __future__ import annotations

import json
from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def require(condition: bool, message: str) -> None:
    """Record an obligation and stop if a prerequisite fails."""
    CHECKER.check(message, condition)
    if not condition:
        raise RuntimeError(message)


def v2(n: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    require(n != 0, 'nonzero valuation argument')
    return (abs(n) & -abs(n)).bit_length() - 1


def affine(word: tuple[int, ...]) -> tuple[int, int, int]:
    """Compose the exact affine row of a positive exponent word."""
    E = carry = 0
    for e in word:
        carry = 3*carry + (1 << E)
        E += e
    return len(word), E, carry


def rational_hole(x: F, H: int) -> bool:
    """Test the rational analogue of the old-hole conditions."""
    b = 1 << H
    return (b <= x < 2*b and 3*x+1 >= 4*b and x.denominator % 2
            and x.numerator*pow(x.denominator, -1, 4) % 4 == 3)


def literal_path(x: F, exponents: tuple[int, ...], H: int) -> list[F]:
    """Check exact valuations and every guard of a rational first return."""
    path = [x]
    for e in exponents:
        nx = 3*x+1
        require(nx.denominator % 2 == 1 and v2(nx.numerator) == e, 'literal valuation')
        x = nx/(1 << e)
        path.append(x)
    require(rational_hole(path[0], H) and rational_hole(path[-1], H), 'hole endpoints')
    require(all(x < 1 << (H+2) for x in path), 'no top exit')
    require(not any(rational_hole(x, H) for x in path[1:-1]), 'first return')
    return path


def main() -> int:
    """Check the finite carry list and both convex-completion failures."""
    evidence_parser(__doc__).parse_args()
    # The three-step carry interval completes exactly after the target mod-3 filter.
    rows3 = {affine(w)[2]: w for w in ((1, 1, 3), (1, 2, 2), (1, 3, 1))}
    require(set(rows3) == {19, 23, 31}, 'three-step carries')
    require({r for r in range(19, 32) if r % 4 == 3 and r % 3} == set(rows3),
            'integer-hole and mod-3 filters complete the interval')
    for r, w in rows3.items():
        residue = ((96-r)*pow(27, -1, 128)) % 128
        x = F(residue)
        for e in w:
            nx = 3*x+1
            require(v2(nx.numerator) == e, 'three-step source residue reconstructs word')
            x = nx/(1 << e)
    ordinary_s = literal_path(F(107), (1, 2, 2), 6)
    require(ordinary_s == [107, 161, 121, 91], 'ordinary S return')

    # Four-step completion fails despite shared K,E and all real/2-adic guards.
    all_rows4 = {affine(w)[2] for w in product(range(1, 5), repeat=4)
                 if w[0] == 1 and sum(w) == 6}
    require(all_rows4 == {65, 73, 85, 89, 101, 125} and 77 not in all_rows4,
            '77 is not a literal four-step carry')
    xa, xb = F(362567, 257), F(362807, 257)
    pa = literal_path(xa, (1, 1, 2, 2), 10)
    pb = literal_path(xb, (1, 1, 3, 1), 10)
    require(3*xa/4+xb/4 == 1411 and 3*pa[-1]/4+pb[-1]/4 == 1787,
            'integer projected endpoints')
    require(F(3, 4)*73+F(89, 4) == 77 and 64*1787 == 81*1411+77,
            'same-slope convex carry')
    require(all((x.numerator % 3) != 0 and x.denominator % 3 != 0
                for x in (xa, xb, pa[-1], pb[-1])), 'rational endpoints prime to three')
    require(1411 % 3 and 1787 % 3 and rational_hole(F(1411), 10)
            and rational_hole(F(1787), 10), 'integer endpoints preserve hole and mod-3 filters')
    require(v2(3*2117+1) == 4, 'actual second exponent from 1411 is four')

    # A convex zero boundary can even be supported on ordinary integer returns.
    paths = [literal_path(F(379), (1, 2), 8),
             literal_path(F(443), (1, 2), 8),
             literal_path(F(467), (1, 3, 1), 8)]
    weights = [F(90, 262), F(63, 262), F(109, 262)]
    require(sum(weights) == 1, 'positive normalized weights')
    require(sum(a*p[0] for a, p in zip(weights, paths)) == 431
            and sum(a*p[-1] for a, p in zip(weights, paths)) == 431,
            'convex endpoint balance at an integer hole')
    require(rational_hole(F(431), 8) and 431 % 3, 'projected integer hole prime to three')
    actual = [431]
    for _ in range(3):
        nx = 3*actual[-1]+1
        actual.append(nx >> v2(nx))
    require(actual == [431, 647, 971, 1457] and actual[-1] >= 1024,
            'the projected self-loop is a literal exit')

    print(json.dumps({'check': 'passed', 'three_step_carries': sorted(rows3),
                         'ordinary_S_return': [int(x) for x in ordinary_s],
                         'all_four_step_carries': sorted(all_rows4),
                         'fake_edge': {'H': 10, 'source': 1411, 'target': 1787, 'K': 4, 'E': 6, 'carry': 77,
                                        'paths': [[str(x) for x in p] for p in (pa, pb)],
                                        'weights': ['3/4', '1/4']},
                         'convex_self_loop': {'H': 8, 'hole': 431,
                                               'paths': [[int(x) for x in p] for p in paths],
                                               'weights': [str(a) for a in weights],
                                               'actual_exit': actual}}, indent=2))

    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
