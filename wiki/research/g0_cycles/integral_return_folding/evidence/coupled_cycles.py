# evidence: entry
"""Finite checks for coupled_cycles.md, run from the root with uv run --no-sync.

Default and --quick both exhaust the K96 two-rotation candidate set at |c|<=7,
check the decoder's changing failure location, and construct complete ordinary
65/128-run inverse-path controls with a trailing P after their unique defect.
Arithmetic is exact. Runtime is a few seconds. No universal supplier is tested.
The JP checks include every carry b=3,...,64 and guarded next-run identities,
ordinary paths at seven run lengths, and the exact rational reset controls.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations_with_replacement, pairwise
from math import gcd

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
Word = tuple[int, ...]
P, J, Q = (1, 2), (2, 1), (1, 2, 2)
BLOCKS = {'P': P, 'J': J, 'Q': Q}


def require(ok: bool, label: str) -> None:
    """Make each claimed finite test mandatory even with python -O."""
    if not CHECK.check(label, bool(ok)):
        raise RuntimeError(label)


def data(w: Word) -> tuple[int, int, int, int]:
    """Compute exact whole-word data."""
    n, a = 0, 0
    for e in w:
        n, a = 3 * n + 2**a, a + e
    return len(w), a, n, 2**a - 3 ** len(w)


def val(n: int, p: int) -> int:
    """Valuation of a positive integer."""
    require(n > 0, 'valuation domain')
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def decode(n: int, k: int, a: int) -> tuple[Word | None, int | None]:
    """Unique positive-word decoding and first nonpositive residual location."""
    if n <= 0 or n % 2 != 1:
        return None, None
    word = []
    s = 0
    for i in range(k - 1):
        n -= 3 ** (k - 1 - i)
        if n <= 0:
            return None, i + 1
        z = (n & -n).bit_length() - 1
        if z < 1:
            return None, None
        word.append(z)
        s += z
        n >>= z
    if n != 1 or s >= a:
        return None, None
    return (*word, a - s), None


def inverse(u: int) -> tuple[int, int, int, tuple[int, int] | None] | None:
    """Recover the complete normal or one-defect run, without a length cap."""
    if u <= 5 or u % 54 != 42:
        return None
    v = 5 * u - 48
    h = val(v, 3)
    if h % 3 == 2 or h // 3 < 1:
        return None
    s = h // 3
    raw = 32**s * (v // 27**s) + 48
    if raw % 5:
        return None
    peak = raw // 5
    z = val(peak, 3)
    if z % 2:
        r = (z - 1) // 2
        if r < 1:
            return None
        old = 8**r * (peak // 9**r)
        defect = None
    else:
        j = z // 2
        after = 8**j * (peak // 9**j)
        raw = 8 * after - 2
        if raw <= 0 or raw % 9:
            return None
        before = raw // 9
        h = val(before, 3)
        if h % 2 == 0:
            return None
        i = (h - 1) // 2
        old, r, defect = 8**i * (before // 9**i), i + j + 1, (i, j)
    if old <= 5 or old % 54 != 42:
        return None
    return old, r, s, defect


def literal(start: int, word: Word) -> int:
    """Replay every positive ordinary vertex and exact valuation."""
    x = start
    for exponent in word:
        require(x > 0 and x % 2 == 1, 'entry ordinary vertex')
        raw = 3 * x + 1
        require(
            raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1,
            'entry exact valuation',
        )
        x = raw // 2**exponent
    return x


def main() -> int:
    """Recompute finite failures and entire positive path witnesses."""
    evidence_parser(__doc__).parse_args()

    def branch(word: Word) -> tuple[F, F]:
        u, v = F(1), F(0)
        for e in word:
            u, v = 3 * u / 2**e, (3 * v + 1) / 2**e
        return u, v

    def compose(h: tuple[F, F], g: tuple[F, F]) -> tuple[F, F]:
        return h[0] * g[0], h[0] * g[1] + h[1]

    h, m = (F(9, 8), F(-11, 8)), (F(3, 2), F(-7, 2))
    require(
        compose(m, branch(P + J)) == compose(branch((1, 1, 2)), h), 'JP entry state'
    )
    for r in (1, 2, 6, 64, 257):
        slope = F(3) * F(2) ** (r - 5)
        hr = slope, 5 * slope - 1
        target = (5,) + (1,) * (2 * r - 1)
        require(
            compose(hr, branch(P * r)) == compose(branch(target), m),
            'unbounded P transport',
        )
    for r in (2, 3, 4, 5, 6, 65):
        for following in (P, Q):
            prefix = P + J + P * r
            k, a, n, _ = data(prefix + following)
            modulus = 2 ** (a + 1)
            start = ((2**a - n) * pow(3**k, -1, modulus)) % modulus + modulus
            x = start
            for exponent in prefix:
                raw = 3 * x + 1
                require(
                    raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1,
                    'transport source guard',
                )
                x = raw // 2**exponent
            y = (9 * start - 11) // 8
            for exponent in (1, 1, 2, 5) + (1,) * (2 * r - 1):
                raw = 3 * y + 1
                require(
                    raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1,
                    'transport target guard',
                )
                y = raw // 2**exponent
            require(y == 3 * F(2) ** (r - 5) * (x + 5) - 1, 'transport endpoints')
    x = 87275
    for exponent in P + J + P:
        raw = 3 * x + 1
        require(
            raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1, 'r1 source guard'
        )
        x = raw // 2**exponent
    require(x == 124267 and (3 * x - 1) // 16 == 23300, 'r1 even endpoint witness')
    y = (9 * 87275 - 11) // 8
    for exponent in (1, 1, 2, 5, 3):
        raw = 3 * y + 1
        require(
            raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1,
            'r1 actual target valuations',
        )
        y = raw // 2**exponent
    prefix = P + J + P
    k, a, n, _ = data(prefix)
    endpoint_class = n * pow(2**a, -1, 3**k) % 3**k
    e_state = F(1, 8), F(-3, 8)
    require(
        compose(e_state, branch(prefix)) == compose(branch((1, 1, 2, 5)), h),
        'residue entry affine identity',
    )
    for b in range(3, 65):
        modulus = 2 ** (b + 4)
        residue = (1 + 2 ** (b + 3)) * pow(3, -1, modulus) % modulus
        z = residue + modulus * (
            (endpoint_class - residue) * pow(modulus, -1, 3**k) % 3**k
        )
        z += 1000 * modulus * 3**k
        raw = 2**a * z - n
        require(raw % 3**k == 0, 'entry source inversion')
        start = raw // 3**k
        require(start > 65537 and z % 64 == 43, 'entry positive source cylinder')
        require(literal(start, prefix) == z, 'entry whole source prefix')
        next_source = literal(z, Q)
        target_start = F(9 * start - 11, 8)
        require(target_start.denominator == 1, 'entry ordinary target start')
        endpoint = literal(int(target_start), (1, 1, 2, 5, b))
        require(endpoint == F(3 * z - 1, 2 ** (b + 3)), 'entry complete carry')
        require(
            next_source == 1 + 9 * 2 ** (b - 2) * endpoint,
            'following source endpoint identity',
        )
        require(
            (next_source % 4 == 3) == (b == 3), 'next first exponent restricts carry'
        )
    for r in (0, 1, 2, 3, 6, 64, 129):
        source = P + J + P + Q + P * r
        target = (1, 1, 2, 5, 3, 3 * r + 3)
        scale = F(1, 16 * 3 ** (2 * r + 1))
        lr = scale, 5 * scale
        require(
            compose(lr, branch(source)) == compose(branch(target), h),
            'guarded full next-run identity',
        )
        for after in (P, Q):
            full = source + Q + after
            k, a, n, _ = data(full)
            modulus = 2 ** (a + 1)
            start = (2**a - n) * pow(3**k, -1, modulus) % modulus + 10 * modulus
            endpoint = literal(start, source)
            literal(endpoint, Q + after)
            target_start = F(9 * start - 11, 8)
            require(target_start.denominator == 1, 'guarded ordinary target start')
            y = literal(int(target_start), target)
            require(y == scale * (endpoint + 5), 'guarded complete ordinary target')
    require(compose(branch(Q), (F(0), F(23, 5)))[1] == F(23, 5), 'Q fixed control')
    require((3 * F(1, 5) + 1) / 8 == F(1, 5), 'r0 fixed target control')
    x = F(1, 45)
    for exponent in (4, 1, 1, 1, 2, 1):
        raw = 3 * x + 1
        require(
            raw.denominator % 2 == 1 and val(raw.numerator, 2) == exponent,
            'r1 rational entry',
        )
        x = raw / 2**exponent
    require(x == F(19, 5), 'r1 first rational hit')
    for exponent in (1, 1, 3):
        raw = 3 * x + 1
        require(
            raw.denominator % 2 == 1 and val(raw.numerator, 2) == exponent,
            'r1 rational cycle',
        )
        x = raw / 2**exponent
    require(x == F(19, 5), 'r1 rational cycle closes')
    for u, c in ((F(3, 16), F(5)), (F(6), F(7, 2)), (F(96), F(143, 64))):
        for a in (1, 2, 3, 7):
            up, cp = F(2) ** (a - 1) * u, (3 * c - 1) / 2**a
            require(
                compose((up, up * cp - 1), branch((a,)))
                == compose(branch((1,)), (u, u * c - 1)),
                'changing center and scale',
            )
    for src, location in ((Q + J + P, 6), (Q + J + P + Q + Q, 7)):
        k, a, n, d = data(src)
        raw = 9 * n - 11 * d
        require(raw % 8 == 0, 'integral proposed H numerator')
        require(
            decode(raw // 8, k, a) == (None, location),
            'right endpoint changes failure location',
        )
    code = 'PPPQQPPQPPQQJPPPQQQPPQQQPPPQQQPPPQQQPPQ'
    w = sum((BLOCKS[c] for c in code), ())
    k, a, n, d = data(w)
    require((k, a) == (96, 153) and d > 0 and gcd(n, d) == 1, 'bounded-family source')
    ns = [n]
    for exponent in w[:-1]:
        raw = 3 * ns[-1] + d
        require(raw % 2**exponent == 0, 'rotation numerator division')
        ns.append(raw // 2**exponent)
    exits = sum(e > 1 for e in w)
    candidates = 0
    for r, s in combinations_with_replacement(range(k), 2):
        for c in range(-7, 8):
            raw = ns[r] + ns[s] - c * d
            t, _ = decode(raw, k, a)
            require(
                t is None or sum(e > 1 for e in t) >= exits,
                'no bounded two-rotation descent',
            )
            candidates += 1
    print(f'Entire bounded two-rotation candidate set: {candidates}.')
    for length in (65, 128):
        blocks = [P + P + Q + Q] * length
        exceptional = length // 2
        blocks[exceptional] = J + P + Q + Q
        source = sum(blocks, ())
        k, a, n, _ = data(source)
        modulus = 2 ** (a + 1)
        residue = (2**a - n) * pow(3**k, -1, modulus) % modulus
        start = (
            residue
            + modulus * ((10 - residue) * pow(modulus, -1, 27) % 27)
            + 27 * modulus
        )
        x = start
        valleys = [x + 5]
        for block in blocks:
            for exponent in block:
                raw = 3 * x + 1
                require(
                    raw % 2**exponent == 0 and (raw // 2**exponent) % 2 == 1,
                    'source literal valuation',
                )
                x = raw // 2**exponent
            valleys.append(x + 5)
        require(
            all(u >= 65542 and u % 54 == 42 for u in valleys),
            'all original valley guards',
        )
        require(
            all(a > b for a, b in pairwise(valleys)),
            'all forward valleys decrease',
        )
        for i in range(length - 1, -1, -1):
            defect = (0, 1) if i == exceptional else None
            require(
                inverse(valleys[i + 1]) == (valleys[i], 2, 2, defect),
                'exact full inverse row',
            )
        print(
            f'Ordinary inverse control: {length} rows, one j=1 defect, all increasing backwards.'
        )
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
