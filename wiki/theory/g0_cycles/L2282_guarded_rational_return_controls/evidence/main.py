"""Exact author evidence for L2282's two guarded rational controls.

Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L2282_guarded_rational_return_controls/evidence/main.py
Reconstructs both 105-return words from compact recipes, every rational
intermediate state, exact valuations and first-return guards, rank permutations,
common conductors, and the two comparison residues. Also verifies the stated
integer control cycles. Uses exact integers/Fractions, the standard library and
tools.Checker; runtime under a second. No files are read or written. These are
nonintegral controls, not counterexamples to an integer-only exclusion.
"""
from __future__ import annotations

import itertools
import json
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

WORDS = ((1, 2), (1, 1, 3), (1, 3, 1))


def require(condition: bool, message: str) -> None:
    """Record an obligation and stop if a prerequisite fails."""
    CHECKER.check(message, condition)
    if not condition:
        raise RuntimeError(message)


def affine(exponents: tuple[int, ...], q: int = 3, offset: int = 1) -> tuple[int, int, int]:
    """Compose the exact row of an odd-step exponent word."""
    k = e = carry = 0
    for a in exponents:
        carry = q*carry + offset*(1 << e)
        k += 1
        e += a
    return k, e, carry


def v2(n: int) -> int:
    """Return the two-adic valuation of a nonzero integer."""
    require(n != 0, 'nonzero valuation argument')
    return (abs(n) & -abs(n)).bit_length()-1


def rational_hole(x: Fraction, H: int) -> bool:
    """Test all real and congruence conditions defining a rational hole."""
    b = 1 << H
    return (b <= x < 2*b and 3*x+1 >= 4*b
            and x.denominator % 2 == 1
            and (x.numerator*pow(x.denominator, -1, 4)) % 4 == 3)


def expand(w: tuple[int, ...]) -> tuple[int, ...]:
    """Expand the P/Q/R labels to odd-step exponents."""
    return sum((WORDS[t] for t in w), ())


def build(w: tuple[int, ...]) -> tuple[int, int, int, int, list[Fraction], list[list[Fraction]], list[int]]:
    """Reconstruct and check every exact valuation of the rational cycle."""
    k, e, carry = affine(expand(w))
    D = (1 << e)-3**k
    require(D > 0, 'positive conductor')
    x = Fraction(carry, D)
    holes, paths, carries = [], [], []
    for t in w:
        holes.append(x)
        require((x*D).denominator == 1, 'cyclic carry integral')
        carries.append(int(x*D))
        path = [x]
        for a in WORDS[t]:
            nx = 3*x+1
            require(nx.denominator % 2 == 1, 'odd denominator before valuation')
            require(v2(nx.numerator) == a, 'literal exponent')
            x = nx/(1 << a)
            path.append(x)
        paths.append(path)
    require(x == holes[0], 'cycle closes exactly')
    return k, e, D, carry, holes, paths, carries


def sparse_control() -> None:
    """Check the one-Q witness and the full two-cut cancellation."""
    n, c, defect, H = 105, 43, 63, 14
    lumped = tuple((i+1)*c//n-i*c//n for i in range(n))
    w = tuple(0 if not t else (1 if i == defect else 2)
              for i, t in enumerate(lumped))
    require(w[defect] == 1 and w.count(0) == 62 and w.count(2) == 42,
            'compact input word')
    k, e, D, rho, hs, paths, carries = build(w)
    require((k, e) == (253, 401), 'total word lengths')
    require(len(set(hs)) == n, 'primitive hole cycle')
    require(all(rational_hole(x, H) for x in hs), 'all sources are rational holes')
    require(all(max(path) < 1 << (H+2) for path in paths), 'no real top exit')
    require(not any(rational_hole(x, H) for path in paths for x in path[1:-1]),
            'literal first returns')
    ordered = sorted(hs)
    gap = min(y-x for x, y in itertools.pairwise(ordered))
    margin = 4*ordered[0]-3*ordered[-1]
    require(22736 < ordered[0] < 22737 and 30231 < ordered[-1] < 30232,
            'compact extremal bounds')
    require(gap > 62 and margin > 250, 'strong real spacing bounds')
    order = sorted(range(n), key=hs.__getitem__)
    rank = {j: i for i, j in enumerate(order)}
    require(all(rank[(i+1) % n] == (rank[i]+c) % n for i in range(n)),
            'actual rank rotation')
    require(gcd(D, rho) == 53 and D > 53, 'foreign common factor, not integrality')
    require(all(x.denominator == D//53 for x in hs), 'same nontrivial denominator')
    for i, t in enumerate(w):
        ki, ei, ri = affine(WORDS[t])
        require((1 << ei)*carries[(i+1) % n] == 3**ki*carries[i]+ri*D,
                'exact cyclic carry transport')
        require(gcd(D, carries[i]) == 53, 'same gcd at every reading')

    # The putative binary commutator omits displacement of the Q decoration.
    i, j = 82, 104
    wi, wj = w[i:]+w[:i], w[j:]+w[:j]
    ui, uj = lumped[i:]+lumped[:i], lumped[j:]+lumped[:j]
    require(ui[:2] == (0, 1) and uj[:2] == (1, 0) and ui[2:] == uj[2:],
            'adjacent binary intercept readings')
    require((wi.index(1), wj.index(1)) == (86, 64), 'decoration changes suffix position')
    base_i = tuple(2 if t else 0 for t in wi)
    base_j = tuple(2 if t else 0 for t in wj)
    Ci, Cj = affine(expand(wi))[2], affine(expand(wj))[2]
    Bi, Bj = affine(expand(base_i))[2], affine(expand(base_j))[2]
    require((Bj-Bi) % 53 == 48, 'binary commutator survives modulo 53')
    require(((Cj-Bj)-(Ci-Bi)) % 53 == 5, 'displaced decoration cancels it')
    require((Cj-Ci) % 53 == 0, 'full two-cut carry difference vanishes')

    # Ordinary control cycles remain cycles under exact affine transport.
    controls = ((3, -1, (5, 7)), (3, -1, (17, 25, 37, 55, 41, 61, 91)),
                (5, 1, (13, 33, 83)), (5, 1, (17, 43, 27)))
    control_rows = []
    for q, offset, orbit in controls:
        exponents = tuple(v2(q*x+offset) for x in orbit)
        require(all((q*x+offset)//(1 << a) == orbit[(i+1) % len(orbit)]
                    for i, (x, a) in enumerate(zip(orbit, exponents))), 'control orbit')
        ck, ce, cr = affine(exponents, q, offset)
        cd = (1 << ce)-q**ck
        require(cr == cd*orbit[0], 'control full conductor equality')
        control_rows.append({'q': q, 'offset': offset, 'orbit': orbit, 'conductor': cd})
    print(json.dumps({'check': 'passed', 'kind': 'nonintegral rational control',
                         'input': {'n': n, 'c': c, 'Q_position': defect, 'H': H},
                         'K': k, 'E': e, 'conductor': D, 'carry': rho, 'gcd': 53,
                         'minimum_bounds': [22736, 22737], 'maximum_bounds': [30231, 30232],
                         'minimum_gap_greater_than': 62, 'margin_greater_than': 250,
                         'comparison_cuts': [i, j], 'controls': control_rows}, indent=2))


def dense_control() -> None:
    """Check the eight-Q witness and its exact entropy coefficient test."""
    n, c, H = 105, 43, 14
    defects = {4, 21, 26, 43, 48, 65, 87, 104}
    skeleton = tuple((i+1)*c//n-i*c//n for i in range(n))
    require(all(skeleton[i] for i in defects), 'all minority positions are C')
    w = tuple(0 if not t else (1 if i in defects else 2)
              for i, t in enumerate(skeleton))
    K, E, D, rho, hs, paths, _ = build(w)
    require((K, E) == (253, 401) and gcd(D, rho) == 1, 'nonintegral full conductor')
    require(len(set(hs)) == n, 'primitive hole cycle')
    require(all(rational_hole(h, H) for h in hs), 'literal rational holes')
    require(all(max(path) < 1 << (H+2) for path in paths), 'all top guards')
    require(not any(rational_hole(x, H) for path in paths for x in path[1:-1]), 'first returns')
    ordered = sorted(hs)
    require(21894 < ordered[0] < 21895 and 29112 < ordered[-1] < 29113, 'extreme bounds')
    require(min(b-a for a, b in itertools.pairwise(ordered)) > 60, 'integer-sized gaps')
    require(4*ordered[0]-3*ordered[-1] > 240, 'ordering margin')
    order = sorted(range(n), key=hs.__getitem__)
    rank = {j: i for i, j in enumerate(order)}
    require(all(rank[(i+1) % n] == (rank[i]+c) % n for i in range(n)), 'rank rotation')
    # mu*gamma*h2(r/c)/((2+gamma)*log2(3))>1, mu=143/10.
    # This concerns the density entropy UPPER bound, not actual entropy.
    require((43**43)**143 > 3**2530*(8**8*35**35)**143,
            'density bound is above the explicit-measure entropy threshold')
    print(json.dumps({'check': 'passed', 'n': n, 'c': c, 'Q_positions': sorted(defects), 'H': H,
                         'K': K, 'E': E, 'gcd': 1, 'minimum_bounds': [21894, 21895],
                         'maximum_bounds': [29112, 29113], 'minimum_gap_greater_than': 60,
                         'margin_greater_than': 240, 'minority_fraction': '8/43',
                         'density_entropy_coefficient_greater_than': 1}, indent=2))


def main() -> int:
    """Run both compact witnesses and report all checked obligations."""
    evidence_parser(__doc__).parse_args()
    sparse_control()
    dense_control()
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
