"""Exact author checks for affine rational-cycle reconstruction.

From the repository root:
uv run --no-sync python -O wiki/research/g0_cycles/affine_reconstruction/evidence/main.py
Default and --quick perform the same full check. Coverage: the displayed affine
loops and controls, the complete (9,15) cell, all one/two-block slope-5/3 targets
after the proved t<=92 bound, and every odd numerator below 21209 at denominator
2617. All exact inputs are embedded below; no files are read or written.
Uses Python integer/Fraction arithmetic and the repository tools package.
Typical runtime: a few seconds; well below 2 GiB. Optimized Python retains all
checks. The infinite reductions are proved in the owning page. No check claims
to settle L526, prove the small-block source premise or verify an integer-only
uniform supplier.
"""

from collections import deque
from fractions import Fraction as F
from itertools import combinations
from math import gcd

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)


def check(ok, label):
    """Keep every mathematical obligation active under optimized Python."""
    if not CHECKER.check(label, bool(ok)):
        raise ArithmeticError(label)


def rho(e, p=3):
    out, shift = 0, 0
    for i, a in enumerate(e):
        out += p ** (len(e) - 1 - i) * 2**shift
        shift += a
    return out


def states(e, p=3, b=1):
    d = 2 ** sum(e) - p ** len(e)
    x = F(b * rho(e, p), d)
    out = []
    for a in e:
        out.append(x)
        x = (p * x + b) / 2**a
    check(x == out[0], 'literal closure')
    return out


def pow2(a):
    return F(2**a) if a >= 0 else F(1, 2**-a)


def primitive(e):
    return all(e != e[d:] + e[:d] for d in range(1, len(e)))


def primitive_blocks(e):
    for d in range(1, len(e) + 1):
        if len(e) % d == 0 and e == e[:d] * (len(e) // d):
            return sum(a > 1 for a in e[:d])
    raise ArithmeticError('period')


def affine(e, v, p=3, b=1):
    check(len(e) == len(v) and sum(e) == sum(v), 'same cell')
    d = 2 ** sum(e) - p ** len(e)
    pe, pv = b * rho(e, p), b * rho(v, p)
    g = gcd(abs(d), pe)
    check(pv % g == 0, 'affine divisibility condition')
    modulus = abs(d) // g
    a = 0 if modulus == 1 else (pv // g) * pow(pe // g, -1, modulus) % modulus
    x, z = states(e, p, b), states(v, p, b)
    weights, shifts = [], []
    ee, vv = 0, 0
    for i in range(len(e)):
        w = a * pow2(ee - vv)
        shift = z[i] - w * x[i]
        check(shift.denominator & (shift.denominator - 1) == 0, 'dyadic shift')
        check(gcd(shift.denominator, d) == 1, 'admissible shift')
        weights.append(w)
        shifts.append(shift)
        ee += e[i]
        vv += v[i]
    for i in range(len(e)):
        j = (i + 1) % len(e)
        check(weights[j] == weights[i] * pow2(e[i] - v[i]), 'weight transport')
        check(
            2 ** v[i] * shifts[j] - p * shifts[i] == b * (1 - weights[i]),
            'literal correction',
        )
        check(weights[i] * x[i] + shifts[i] == z[i], 'actual target')
    return {
        'source': e,
        'target': v,
        'a': a,
        'G': g,
        'weights': list(map(str, weights)),
        'translations': list(map(str, shifts)),
        'target_states': list(map(str, z)),
    }


def main():
    evidence_parser(__doc__).parse_args()
    repairs = [
        affine((1, 2, 2), (1, 1, 3)),
        affine((1, 1, 1, 1, 2, 3, 1, 3), (1, 1, 1, 1, 1, 1, 1, 6)),
        affine((1, 1, 5), (1, 3, 3), 5, 1),
        affine((1, 3, 3), (1, 1, 5), 5, 1),
    ]
    e = (3, 2, 1, 1, 1, 1, 4, 1, 1)
    q, d = 2617, 13085
    check(primitive(e) and primitive_blocks(e) == 3, 'primitive obstruction')
    check(2 ** sum(e) - 3 ** len(e) == d, 'obstruction conductor')
    check(rho(e) == 125785 and gcd(rho(e), d) == 5, 'obstruction cancellation')
    x = states(e)
    check(
        all(v.denominator == q for v in x) and min(x) > 3,
        'common denominator and height',
    )
    check(
        x
        == [
            F(n, q)
            for n in (25157, 9761, 7975, 13271, 21215, 33131, 51005, 9727, 15899)
        ],
        'exact states',
    )

    # Complete 3003-word cell, including repeated targets with fewer primitive blocks.
    cell_count = 0
    lower_count = 0
    full_lower = 0
    repeated_lower = []
    for cuts in combinations(range(1, 15), 8):
        points = (0,) + cuts + (15,)
        v = tuple(points[i + 1] - points[i] for i in range(9))
        cell_count += 1
        if primitive_blocks(v) >= 3:
            continue
        lower_count += 1
        check(rho(v) % 5 != 0, 'every lower primitive block target obstructed')
        if sum(a > 1 for a in v) <= 2:
            full_lower += 1
        else:
            repeated_lower.append(v)
    check(
        cell_count == 3003 and full_lower == 189 and lower_count == 195,
        'complete cell counts',
    )
    check(len(repeated_lower) == 6, 'repeated target count')

    # One/two-block targets after arbitrary repeated presentations preserve slope 5/3.
    # With denominator dividing q, every positive state is >= 1/q. The run-product
    # bound gives (32/27)^t < (q+1)^m <= (q+1)^2. Exact powers exclude t >= 93.
    bound = 93
    check(32**bound > (q + 1) ** 2 * 27**bound, 'rigorous tail bound')
    check(32 ** (bound - 1) < (q + 1) ** 2 * 27 ** (bound - 1), 'tail threshold scope')
    one_count, two_count = 0, 0
    matches = []
    for t in range(1, bound):
        k, extra = 3 * t, 2 * t
        p2 = [2**i for i in range(5 * t + 1)]
        p3 = [3**i for i in range(k + 1)]
        dt = p2[5 * t] - p3[k]
        one = p3[k] - p2[k]
        one_count += 1
        if q * one % dt == 0:
            matches.append({'t': t, 'm': 1})
        for r in range(1, k):
            first = p3[k - r] * (p3[r] - p2[r])
            tail = p3[k - r] - p2[k - r]
            for s in range(1, extra):
                numerator = first + p2[r + s] * tail
                two_count += 1
                if q * numerator % dt == 0:
                    matches.append(
                        {'t': t, 'm': 2, 'r': r, 's': s, 'rho': numerator, 'D': dt}
                    )
                if t <= 4:
                    word = (
                        (1,) * (r - 1)
                        + (s + 1,)
                        + (1,) * (k - r - 1)
                        + (extra - s + 1,)
                    )
                    check(rho(word) == numerator, 'block closed form versus direct sum')
    check(one_count == 92 and two_count == 1561562, 'complete one/two-block counts')
    check(not matches, 'no same-slope target with denominator dividing 2617')

    # Changing rank repairs the three-block example, but terminates at a different
    # word. This complete graph excludes every smaller nontrivial maximum at every
    # period and slope, using a checkable distance-to-exit ranking.
    terminal = (1, 2, 1, 2, 2, 1, 2, 2, 2)
    terminal_n = (10339, 16817, 13267, 21209, 16561, 13075, 20921, 16345, 12913)
    tx = states(terminal)
    check(tx == [F(n, q) for n in terminal_n], 'terminal rational cycle')
    check(
        primitive(terminal) and min(tx) > 3 and max(tx) < max(x), 'maximum-rank repair'
    )
    repairs.append(affine(e, terminal))
    top = max(terminal_n)
    vertices = range(1, top, 2)
    successor, reverse = {}, {}
    rank = {q: 0}
    for n in vertices:
        nxt = 3 * n + q
        while nxt % 2 == 0:
            nxt //= 2
        successor[n] = nxt
        if nxt < top:
            reverse.setdefault(nxt, []).append(n)
        else:
            rank[n] = 1
    queue = deque(rank)
    while queue:
        n = queue.popleft()
        for before in reverse.get(n, ()):
            if before not in rank:
                rank[before] = rank[n] + 1
                queue.append(before)
    check(len(rank) == len(vertices) == 10604, 'complete bounded graph ranking')
    check(successor[q] == q, 'only permitted graph cycle')
    check(max(rank.values()) == 144, 'maximum exit rank')
    for n in vertices:
        if n != q:
            nxt = successor[n]
            check(nxt >= top or rank[n] > rank[nxt], 'strict graph rank')

    controls = [
        (3, 1, (2,), (1,)),
        (3, -1, (1, 2), (5, 7)),
        (3, -1, (1, 1, 1, 2, 1, 1, 4), (17, 25, 37, 55, 41, 61, 91)),
        (3, 1, (1,), (-1,)),
        (3, 1, (1, 2), (-5, -7)),
        (3, 1, (1, 1, 1, 2, 1, 1, 4), (-17, -25, -37, -55, -41, -61, -91)),
        (5, 1, (1, 1, 5), (13, 33, 83)),
        (5, 1, (1, 3, 3), (17, 43, 27)),
    ]
    for p, b, word, want in controls:
        check(states(word, p, b) == list(map(F, want)), 'literal control accepted')

    expected_loops = [
        (3, (3, 3, 6), (-10, -16, -25)),
        (
            310,
            (310, 310, 310, 310, 310, 620, 2480, 2480),
            (-1675, -2667, -4155, -6387, -9735, -14757, -22445, -34907),
        ),
        (
            1235,
            (1235, 4940, 4940, 4940, 2470, 1235, 1235, 4940, 2470),
            (-11868, -18419, -15049, -25043, -20017, -15630, -24062, -18355, -15001),
        ),
    ]
    for repair, (a, weights, shifts) in zip(
        (repairs[0], repairs[1], repairs[-1]), expected_loops
    ):
        check(repair['a'] == a, 'displayed affine coefficient')
        check(repair['weights'] == list(map(str, weights)), 'displayed weights')
        check(
            repair['translations'] == list(map(str, shifts)), 'displayed translations'
        )
    for repair in repairs[2:4]:
        check(
            all(
                F(value).denominator == 1
                for value in repair['weights'] + repair['translations']
            ),
            'integer coefficients in multiplier-five controls',
        )
    check(primitive_blocks(terminal) == 6, 'maximum repair increases block count')
    print(
        'Coverage: 3003 cell words; 195 lower-block targets; 92 one-block and '
        '1561562 two-block cases; 10604 graph vertices; literal controls.'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
