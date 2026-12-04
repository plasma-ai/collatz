"""Exact finite evidence for span exclusion, periodic skew, and sign repairs.

The owner's main.py calls run(). Required inputs are mathematical words,
parameters and integer minima in assets/hankel_skew.json. The large periodic
minimum is reconstructed by a quadratic polynomial inverse. No finite test
proves the missing source-conditioned supplier. All guards survive -O.
"""

from __future__ import annotations

import itertools
import json
import math
import sys
from fractions import Fraction as F
from functools import reduce
from pathlib import Path

from flint import fmpq_poly, fmpz_mat

from tools import Checker

CHECK = Checker(quiet=True)
HERE = Path(__file__).resolve().parents[1]
P, Q, R = 243, 128, 115
RHO = F(P, Q)


def require(name: str, condition: bool) -> None:
    """Check an obligation and stop before a failed guard is consumed."""
    if not CHECK.check(name, bool(condition)):
        raise ValueError(name)


def kernel(w: list[int], d: int, s: int) -> list[list[int]]:
    """Return an exactly verified integral kernel basis, then reduce it."""
    a = fmpz_mat([[w[i + j] for i in range(d + 1)] for j in range(s)])
    h, t = a.transpose().hnf(transform=True)
    require('unimodular kernel transformation', abs(int(t.det())) == 1)
    require('kernel Hermite identity', h == t * a.transpose())
    rows = [
        [int(t[i, j]) for j in range(t.ncols())]
        for i in range(h.nrows())
        if not any(h[i, j] for j in range(h.ncols()))
    ]
    k = fmpz_mat(rows).lll()
    require('full kernel rank', k.nrows() == d + 1 - a.rank())
    require('literal fitted basis', not any(a * k.transpose()))
    return [[int(k[i, j]) for j in range(k.ncols())] for i in range(k.nrows())]


def pencil(c: list[int], w: list[int], p: int, q: int) -> tuple[int, int]:
    """Exact source-pencil numerator, with the full displayed degree."""
    d = len(c) - 1
    n, s, pa, ba = c[0] * q**d, 0, 1, 0
    for i in range(1, d + 1):
        pa *= p
        ba = p * ba + w[i - 1] * q ** (i - 1)
        n += c[i] * pa * q ** (d - i)
        s += c[i] * ba * q ** (d - i)
    return n, s


def realizer(w: list[int]) -> tuple[int, list[int]]:
    """Least positive coset-106 lift and its full unchanged integer orbit."""
    a, mod = 0, 1
    for e in w:
        a = P * a + e * mod
        mod *= Q
    y = -R * a * pow(P, -len(w), mod) % mod
    y += mod * ((106 - y) * pow(mod, -1, R) % R)
    if not y:
        y += R * mod
    require('complete positive source and coset', 0 < y <= R * mod and y % R == 106)
    ys = [y]
    for e in w:
        value = P * ys[-1] + R * e
        require('literal integral transition', e in (0, 1) and value % Q == 0)
        ys.append(value // Q)
    return y, ys


def paley(r: int) -> list[int]:
    """Binary quadratic-residue word with coefficient of X removed."""
    require(
        'prime period three modulo four',
        r % 4 == 3 and all(r % j for j in range(2, math.isqrt(r) + 1)),
    )
    w = [0] * r
    for j in range(1, r):
        w[j * j % r] = 1
    w[1] = 0
    return w


def periodic(row: dict) -> None:
    """Reconstruct the primitive cyclic null vector and exact last minimum."""
    r = row['r']
    w = paley(r)
    f = fmpq_poly(w)
    qq = f + fmpq_poly([0, 1])
    phi = fmpq_poly([1] * r)
    mod = fmpq_poly([-1] + [0] * (r - 1) + [1])
    quad = fmpq_poly([(r + 1) // 4, 1, 1])
    partner = -qq - fmpq_poly([1, 1])
    require('quadratic Gauss identity', (qq * qq + qq + (r + 1) // 4) % phi == 0)
    require('quadratic partner identity', (f * partner - quad) % phi == 0)
    gg, ai, bi = quad.xgcd(phi)
    require('quadratic Bezout identity', gg == 1 and quad * ai + phi * bi == 1)
    jj = ai * partner % phi
    inverse = jj + (1 / f(1) - jj(1)) / r * phi
    require('full cyclic inverse', f * inverse % mod == 1)
    h = inverse * fmpq_poly([0] * (r - 1) + [1]) % mod
    coeff = [F(int(h[-i % r].p), int(h[-i % r].q)) for i in range(r)]
    den = math.lcm(*(v.denominator for v in coeff))
    g = [int(v * den) for v in coeff]
    content = reduce(math.gcd, g)
    g = [v // content for v in g]
    require('actual primitive content', reduce(math.gcd, g) == 1)
    corr = f * fmpq_poly([g[-i % r] for i in range(r)]) % mod
    require(
        'primitive cyclic null relation',
        all(corr[i] == 0 for i in range(r - 1)) and corr[r - 1] != 0,
    )
    lam = max(1, abs(g[-1]), max((abs(v) + 1) // 2 for v in g[:-1]))
    require('retained exact minimum', lam == int(row['last_minimum']))
    s, d = r - 1, 2 * r - 2
    split = [0] * (d + 1)
    for i, v in enumerate(g[:-1]):
        split[i], split[i + r] = v // 2, v - v // 2
    split[r - 1] = g[-1]
    require('matching upper lift', max(map(abs, split)) == lam)
    if r == 31:
        full = (w * 3)[: 3 * s]
        kb = kernel(full, d, s)
        nz = next(i for i, v in enumerate(g) if v)
        for c in kb:
            folded = [sum(c[j] for j in range(i, d + 1, r)) for i in range(r)]
            scale = F(folded[nz], g[nz])
            require(
                'integral folded multiple',
                scale.denominator == 1
                and all(folded[i] == scale * g[i] for i in range(r)),
            )
    if r == 6007:
        require(
            'strict GE-rate counterexample',
            lam * (P ** (2 * s + 1) - Q ** (2 * s + 1)) > Q ** (3 * s) * R,
        )
        y, ys = realizer((w * 3)[: 3 * s])
        require('complete retained source size', y.bit_length() == 126133)
        require('positive period certificate', ys[r] > y and (ys[r] - y) % Q**s == 0)
        require('full source is unpaid', Q ** (s + r) < (y + 1) * P**r)


def three_halves(y: int, n: int) -> tuple[list[int], list[int]]:
    """Actual ordinary 3/2 control, without an infinite exclusion premise."""
    w, ys = [], [y]
    for _ in range(n):
        e = ys[-1] % 2
        w.append(e)
        ys.append((3 * ys[-1] + e) // 2)
    return w, ys


def recovery(data: dict) -> None:
    """Check common-bound source recovery and its source-preserving shifts."""
    for source in data['inverse_sources']:
        s, d, bound = 160, 200, 2**30
        w, ys = three_halves(source, d + s)
        kb = kernel(w, d, s)
        v = sum(F(3, 2) ** i for i in range(d + 1))
        cheap = [c for c in kb if max(map(abs, c)) * bound * v < 2**s]
        require('common-bound cheap rank', len(kb) == 41 and len(cheap) == 40)
        for c in cheap:
            n, ss = pencil(c, w, 3, 2)
            value = sum(c[i] * ys[i] for i in range(d + 1))
            require('exact zero source pencil', 2**d * value == n * source + ss == 0)
        selected = next(
            c
            for c in sorted(kb, key=lambda v: max(map(abs, v)))
            if pencil(c, w, 3, 2)[0]
        )
        n, ss = pencil(selected, w, 3, 2)
        require('word-only selected source', F(-ss, n) == source)
        require(
            'large lift has same prefix',
            three_halves(source + 2 ** (d + s), d + s)[0] == w,
        )
    for source in data['shift_sources']:
        s, d = 100, 125
        w, ys = three_halves(source, d + s + max(data['shifts']) + 1)
        v = sum(F(3, 2) ** i for i in range(d + 1))
        for shift in data['shifts']:
            kb = kernel(w[shift:], d, s)
            cheap = [c for c in kb if max(map(abs, c)) * (ys[shift] + 1) * v < 2**s]
            require('shift cheap rank', len(kb) == 26 and len(cheap) == 25)
            for c in cheap:
                n, ss = pencil(c, w[shift:], 3, 2)
                require('same shifted source', n * ys[shift] + ss == 0)
            require(
                'shift relation before quotients',
                all(
                    2 * ys[shift + i + 1] - 3 * ys[shift + i] == w[shift + i]
                    for i in range(d + 1)
                ),
            )


def gaps(w: list[int], r: int) -> list[tuple[int, int]]:
    """Maximal matching runs for the literal distance r."""
    out, a = [], 0
    for j in range(len(w) - r):
        if w[j] != w[j + r]:
            out.append((a, j))
            a = j + 1
    out.append((a, len(w) - r))
    return out


def repairs() -> None:
    """Check exact sparse-defect constants, counterpatterns, and full lifts."""
    beta, gamma = F(17, 15), F(9, 8)
    c = (beta - 1) * (1 / (beta * (beta**5 - 1)) - 1)
    require(
        'five-defect exact coefficient',
        c == F(162431, 84211455) and c > 0 and P**15 < Q**17,
    )
    require('six-defect exact rate', gamma**5 < 2 < gamma**6 and P**8 > Q**9)
    for r in (31, 127, 503):
        w = paley(r) * 3
        loc = [math.ceil(gamma**i * r) - r for i in range(6)]
        require(
            'six distinct middle defects',
            len(set(loc)) == 6 and 0 == loc[0] < loc[-1] < r,
        )
        for j in loc:
            w[r + j] ^= 1
        require(
            'all original-period forms unpaid',
            all(Q ** (b + r) < P ** (a + r) for a, b in gaps(w, r)),
        )
        require(
            'double-period literal repair',
            w[:r] == w[2 * r :] and Q ** (3 * r) > P ** (2 * r),
        )
        if r <= 127:
            y, ys = realizer(w)
            require(
                'double-period ordinary value',
                ys[2 * r] > y and (ys[2 * r] - y) % Q**r == 0,
            )
            require(
                'double-period full source unpaid',
                Q ** (3 * r) < (y + 1) * P ** (2 * r),
            )
    r = 6007
    w = paley(r) * 3
    for j in (6818, 7738, 8781, 9963, 11303):
        w[j] ^= 1
    y, ys = realizer(w)
    require('five-defect complete source size', y.bit_length() == 126151)
    for a, b in gaps(w, r):
        val = ys[a + r] - ys[a]
        require('matching positive integer value', val > 0 and val % Q ** (b - a) == 0)
        require('matching full source unpaid', Q ** (b + r) < (y + 1) * P ** (a + r))


def separated(data: dict) -> None:
    """Check distinct dependent blocks with full source and constant controls."""
    require('native separated rate', P**7 < Q**8 and RHO**6 > 33)
    require('control rate failures', 3**7 > 2**8 and 3125**7 > 128**8)
    for state, digit, c in (
        (0, 0, [1] + [0] * 7),
        (-1, 1, [-1, 1] + [0] * 6),
        (1, 1, [-1, 1] + [0] * 6),
    ):
        require('constant fitted relation', sum(c) * digit == 0)
        require('constant zero value', sum(c) * state == 0)
    for row in data['balanced_blocks']:
        r, c = row['r'], row['coefficients']
        w = [int(x) for x in row['word']]
        a = fmpz_mat([[w[j + i * r] for i in range(8)] for j in range(r)])
        require(
            'eight distinct blocks',
            len({tuple(w[i * r : (i + 1) * r]) for i in range(8)}) == 8,
        )
        require(
            'exact block relation and rank',
            a.rank() == 7 and not any(a * fmpz_mat([[v] for v in c])),
        )
        require(
            'primitive small coefficients',
            reduce(math.gcd, c) == 1 and max(map(abs, c)) == 1,
        )
        y, ys = realizer(w)
        value = sum(c[i] * ys[i * r] for i in range(8))
        require('dominant positive divisible form', value > 0 and value % Q**r == 0)
        require(
            'separated complete source price',
            value <= (y + 1) * sum(RHO ** (i * r) for i in range(8)),
        )
        for source in (1, 7):
            wc, _ = three_halves(source, 8 * r)
            require(
                'ordinary 3/2 block rank',
                fmpz_mat([[wc[j + i * r] for i in range(8)] for j in range(r)]).rank()
                == 8,
            )


def algebra_controls() -> None:
    """Check the zero-origin defect, probability counts and minor constants."""
    w = [0, 0, 0, 0, 0, 1]
    require(
        'raw excess counterexample',
        fmpz_mat([[w[i + j] for j in range(3)] for i in range(4)]).rank() == 1,
    )
    require(
        'zero-origin precision loss',
        fmpq_poly(w) * fmpq_poly([0, 1]) == fmpq_poly([0] * 6 + [1]),
    )
    require(
        'rational probability comparison',
        P**8 > Q**9 and 17**8 < 2 * 16**8 and F(16, 17) / (1 - F(16, 17)) ** 2 == 272,
    )
    require('joint positive probability', 1 - F(272, 512) - F(1, 256) == F(119, 256))
    for k in range(1, 8):
        require(
            'eight-block cofactor constant', (k + 1) ** (k + 1) <= 32**2 * 2 ** (2 * k)
        )
    for r in range(1, 5):
        for s in range(1, 7):
            count = sum(
                all(word[j] == word[j + r] for j in range(s))
                for word in itertools.product((0, 1), repeat=r + s)
            )
            require('overlapping periodic word count', count == 2**r)


def run() -> int:
    """Run all retained exact finite checks; the infinite claims have proofs."""
    sys.set_int_max_str_digits(0)
    data = json.loads((HERE / 'assets' / 'hankel_skew.json').read_text())
    algebra_controls()
    for row in data['periodic']:
        periodic(row)
    recovery(data)
    repairs()
    separated(data)
    print('Checked exact periodic minima, unchanged finite lifts, source recovery,')
    print('sparse-defect and separated-block forms, and the probability controls.')
    print(
        'No source-conditioned multiscale supplier or infinite exclusion is asserted.'
    )
    return CHECK.finish()
