# evidence: entry
"""Exact least signed-relation determinants modulo the full conductor.

Run from the repository root with uv run --no-sync python -O and this path.
Full deterministic coverage: every positive cell 1 <= K < A <= 36 with
Delta = 2^A - 3^K > 1, which is 401 cells, 78 of them in the strip
K < A < 2K. At each cell the least N = |Av + Ku| > 0 over all integer
(u, v) with 2^u 3^v = +-1 mod Delta is computed from an explicit basis of
the relation lattice and checked against c |H|, where H is the image of
<2, 3> in (Z/Delta)^x / {+-1} and c is the content of (A, -K). Two other
computations check it: an exhaustive search of every determinant fiber up
to AK, and a direct enumeration of <2, 3, -1> for every Delta below 2^20.
Arithmetic uses standard-library integers and tools.Checker. Runtime is
about a second. Every cell has A < 88, so no cell meets the proved threshold
A >= 88 + 112 log2 K; no word, cycle census, source proof or infinite
statement is checked.
"""

from __future__ import annotations

from math import gcd, isqrt
from typing import NamedTuple

from tools import Checker, evidence_parser

LIMIT = 1 << 18


class Cell(NamedTuple):
    """Exact relation-lattice data of one positive cell."""

    a: int
    k: int
    delta: int
    order_two: int
    half_order: int
    step: int
    content: int
    least: int
    sign: int


def require(ok: bool, message: str) -> None:
    """Reject an invalid computation even under optimized Python."""
    if not ok:
        raise ArithmeticError(message)


def primes_to(limit: int) -> list[int]:
    """Sieve every prime up to the limit."""
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return [i for i in range(limit + 1) if flags[i]]


PRIMES = primes_to(LIMIT)


def factor(n: int) -> dict[int, int]:
    """Factor n < LIMIT**2 completely by trial division."""
    require(0 < n < LIMIT * LIMIT, 'Input outside the trial-division range.')
    result: dict[int, int] = {}
    for p in PRIMES:
        if p * p > n:
            break
        while n % p == 0:
            result[p] = result.get(p, 0) + 1
            n //= p
    if n > 1:
        result[n] = result.get(n, 0) + 1
    return result


def unit_order(x: int, n: int) -> int:
    """Multiplicative order of x modulo n, from the factored totient."""
    require(gcd(x, n) == 1, 'Not a unit.')
    totient, primes = 1, set()
    for p, e in factor(n).items():
        totient *= p ** (e - 1) * (p - 1)
        if e > 1:
            primes.add(p)
        primes.update(factor(p - 1))
    order = totient
    for p in primes:
        while order % p == 0 and pow(x, order // p, n) == 1:
            order //= p
    require(pow(x, order, n) == 1, 'Order computation failed.')
    return order


def is_relation(u: int, v: int, delta: int) -> int:
    """Return the sign of 2^u 3^v modulo delta when it is +-1, else 0."""
    value = pow(2, u, delta) * pow(3, v, delta) % delta
    return 1 if value == 1 else -1 if value == delta - 1 else 0


def ternary_step(a: int, k: int, delta: int, half: int) -> tuple[int, int]:
    """Least t > 0 with 3^t in +-<2>, and an exponent j with 2^j = +-3^t.

    The least t divides K, since 2^A 3^-K = 1. For a divisor v of K with
    m = K / v, any j with 2^j = +-3^v satisfies m j = A modulo the order of
    2 modulo +-1, so only those at most m residues need testing.
    """
    for v in range(1, k + 1):
        if k % v:
            continue
        m = k // v
        common = gcd(m, half)
        if a % common:
            continue
        modulus = half // common
        start = (a // common) * pow(m // common, -1, modulus) % modulus
        for i in range(common):
            j = start + i * modulus
            if is_relation(j, -v, delta):
                return v, j
    raise ArithmeticError('No ternary step: (A, -K) is not a relation.')


def bezout(x: int, y: int) -> tuple[int, int, int]:
    """Return (d, s, t) with s x + t y = d = gcd(x, y) >= 0."""
    old_r, r, old_s, s, old_t, t = x, y, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def cell_data(a: int, k: int) -> Cell:
    """Build the relation lattice of one cell and its least determinant."""
    delta = 2**a - 3**k
    order_two = unit_order(2, delta)
    half = order_two
    if order_two % 2 == 0 and pow(2, order_two // 2, delta) == delta - 1:
        half = order_two // 2
    step, j = ternary_step(a, k, delta, half)
    # The lattice is spanned by (half, 0) and (j, -step); N(u, v) = A v + K u.
    first, second = k * half, k * j - a * step
    least, x, y = bezout(first, second)
    u, v = x * half + y * j, -y * step
    require(a * v + k * u == least > 0, 'Bezout witness failed.')
    sign = is_relation(u, v, delta)
    require(sign != 0, 'Basis witness is not a relation.')
    content = max(
        c
        for c in range(1, gcd(a, k) + 1)
        if gcd(a, k) % c == 0 and is_relation(a // c, -(k // c), delta)
    )
    return Cell(a, k, delta, order_two, half, step, content, least, sign)


def fiber_search(
    a: int, k: int, delta: int, bound: int, signs: tuple[int, ...] = (1, -1)
) -> int | None:
    """Least n <= bound with a relation of determinant n, by full fibers.

    The fiber A v + K u = n is one coset of (A/d, -K/d), d = gcd(A, K), and
    its classes are one class times the d powers of 2^(A/d) 3^-(K/d).
    """
    d, s, t = bezout(a, k)
    targets = {sign % delta for sign in signs}
    zeta = pow(2, a // d, delta) * pow(3, -(k // d), delta) % delta
    for n in range(d, bound + 1, d):
        u, v = t * (n // d), s * (n // d)
        require(a * v + k * u == n, 'Fiber parametrization failed.')
        value = pow(2, u, delta) * pow(3, v, delta) % delta
        for _ in range(d):
            if value in targets:
                return n
            value = value * zeta % delta
    return None


def enumerated_quotient(delta: int) -> int:
    """Order of the image of <2, 3> in the units modulo +-1, by listing."""
    seen, x = set(), 1
    while True:
        seen.update((x, delta - x))
        x = 2 * x % delta
        if x == 1:
            break
    power, y = 1, 3 % delta
    while y not in seen:
        power, y = power + 1, 3 * y % delta
    return len(seen) * power // 2


def check_cells(checker: Checker) -> None:
    """Run every declared check over the complete cell box."""
    cells, unit_cells = [], []
    for a in range(2, 37):
        for k in range(1, a):
            delta = 2**a - 3**k
            if delta == 1:
                unit_cells.append((k, a))
            if delta > 1:
                cells.append(cell_data(a, k))
    strip = [c for c in cells if c.k < c.a < 2 * c.k]
    checker.check(
        'complete positive-cell coverage',
        (len(cells), len(strip), unit_cells) == (401, 78, [(1, 2)]),
    )
    checker.check(
        'basis determinant equals content times quotient order',
        all(c.least == c.content * c.half_order * c.step for c in cells),
    )
    checker.check(
        'content one except at (K, A) = (2, 4)',
        [(c.k, c.a) for c in cells if c.content != 1] == [(2, 4)]
        and next(c.content for c in cells if (c.k, c.a) == (2, 4)) == 2,
    )
    searched, agree = 0, True
    for c in cells:
        bound = c.a * c.k
        found = fiber_search(c.a, c.k, c.delta, bound)
        agree &= found == (c.least if c.least <= bound else None)
        searched += c.least <= bound
    checker.check(
        'exhaustive fiber search to AK agrees at every cell',
        agree and searched == 6,
    )
    small = [c for c in cells if c.delta < 1 << 20]
    checker.check(
        'enumerated quotient order agrees for every Delta below 2^20',
        len(small) == 122
        and all(enumerated_quotient(c.delta) == c.half_order * c.step for c in small),
    )
    checker.check(
        'controlling cases vary: halving, step 1, step K, proper step',
        any(c.half_order < c.order_two for c in cells)
        and any(c.half_order == c.order_two for c in cells)
        and any(c.step == 1 for c in cells)
        and any(c.step == c.k > 1 for c in cells)
        and any(1 < c.step < c.k for c in cells),
    )
    by_cell = {(c.k, c.a): c for c in cells}
    checker.check(
        'sign quotient and content both change a searched minimum',
        fiber_search(3, 1, 5, 3, (1,)) is None
        and fiber_search(3, 1, 5, 4, (1,)) == 4
        and by_cell[1, 3].least == 2
        and by_cell[2, 4].half_order * by_cell[2, 4].step == 3
        and fiber_search(4, 2, 7, 8) == 6,
    )
    checker.check(
        'width bound (6) at every cell',
        all(2**c.a < 2**10 * c.k**14 * c.delta for c in cells),
    )
    checker.check(
        'consumer bound (4) at every least relation with N <= AK',
        all(
            c.delta ** (2 * c.k)
            < 2 ** (c.a * c.k + c.least + (0 if c.sign == 1 else 2 * c.k))
            for c in cells
            if c.least <= c.a * c.k
        ),
    )
    lower = True
    for c in cells:
        rest = c.a * c.k - 22 * c.k - c.least
        lower &= rest < 0 or c.k ** (28 * c.k) > 2**rest
    checker.check('lower bound (9) at every cell', lower)
    margin = sorted((c.k, c.a) for c in cells if 4 * c.least <= 3 * c.a * c.k)
    strip_margin = [(k, a) for k, a in margin if k < a < 2 * k]
    checker.check(
        'margin N <= 3AK/4 holds exactly at four cells, two in the strip',
        margin == [(1, 3), (2, 4), (3, 5), (5, 8)]
        and strip_margin == [(3, 5), (5, 8)]
        and len(strip) - len(strip_margin) == 76,
    )
    pins = {
        (5, 8): (13, 6, 1, 1, 6),
        (2, 4): (7, 3, 1, 2, 6),
        (17, 27): (5077565, 1001140, 1, 1, 1001140),
        (22, 36): (37338417127, 6258060, 2, 1, 12516120),
    }
    checker.check(
        'retained witness rows',
        all(
            (c.delta, c.half_order, c.step, c.content, c.least) == pins[key]
            for key, c in by_cell.items()
            if key in pins
        )
        and pins.keys() <= by_cell.keys(),
    )


def main() -> int:
    """Run all declared exact checks and propagate any failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_cells(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
