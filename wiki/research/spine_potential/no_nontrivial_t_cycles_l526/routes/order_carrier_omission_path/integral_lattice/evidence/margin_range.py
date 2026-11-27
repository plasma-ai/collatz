# evidence: entry
"""Where the fixed determinant margin holds, at the conductor and its divisors.

Run from the repository root with uv run --no-sync python -O and this path.
Full deterministic coverage, in four parts. (1) Every positive cell
1 <= K < A < 2048 with Delta = 2^A - 3^K > 1, which is 1321484 cells: the
exact comparison Delta^8 >= 2^(7A+8) holds at all but 33 of them, the
largest with A = 46, and at those 33 an exhaustive search of every
determinant fiber up to AK finds the least signed relation. (2) Every
positive word of the four cells where the margin holds. (3) Every divisor
g > 1 of Delta at the 401 cells with A <= 36, which is 3443 pairs: the least
determinant is searched to AK and, for g < 2^20, compared with c_g |H_g| from
a listed subgroup. (4) The attained 3x-1 cycle of 17 at (K, A) = (7, 11).
Arithmetic uses standard-library integers and tools.Checker. Runtime is
about ten seconds. Nothing is checked at A >= 2048, where the page uses
L328; no source proof or infinite statement is checked.
"""

from __future__ import annotations

from collections.abc import Iterator
from itertools import combinations, product
from math import gcd, isqrt

from tools import Checker, evidence_parser

RANGE = 2048
CENSUS = 36
SIEVE = 1 << (CENSUS // 2)
LISTED = 1 << 20

BELOW = [
    (1, 3), (1, 4), (2, 4), (1, 5), (2, 5), (3, 5), (1, 6), (2, 6), (3, 6),
    (1, 7), (2, 7), (3, 7), (4, 7), (1, 8), (2, 8), (3, 8), (4, 8), (5, 8),
    (4, 9), (5, 9), (5, 10), (6, 10), (6, 11), (7, 12), (8, 13), (9, 15),
    (10, 16), (11, 18), (13, 21), (15, 24), (17, 27), (22, 35), (29, 46),
]  # fmt: skip
WITHIN = {
    (1, 3): (2, -1),
    (2, 4): (6, 1),
    (3, 5): (2, -1),
    (3, 6): (18, -1),
    (4, 7): (23, 1),
    (5, 8): (6, -1),
}
MARGIN = [(1, 3), (2, 4), (3, 5), (5, 8)]


def require(ok: bool, message: str) -> None:
    """Reject an invalid computation even under optimized Python."""
    if not ok:
        raise ArithmeticError(message)


def bezout(x: int, y: int) -> tuple[int, int, int]:
    """Return (d, s, t) with s x + t y = d = gcd(x, y) > 0, for x, y > 0."""
    old_r, r, old_s, s, old_t, t = x, y, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def least_relation(a: int, k: int, g: int, bound: int) -> tuple[int, int] | None:
    """Least n <= bound with 2^u 3^v = +-1 mod g and A v + K u = n, and its sign.

    The fiber A v + K u = n is one coset of (A/d, -K/d), d = gcd(A, K). With
    s A + t K = d its classes are (2^t 3^s)^(n/d) times the d powers of
    2^(A/d) 3^-(K/d), so every fiber up to the bound is searched in full.
    """
    d, s, t = bezout(a, k)
    require(s * a + t * k == d, 'Bezout identity failed.')
    base = pow(2, t, g) * pow(3, s, g) % g
    zeta = pow(2, a // d, g) * pow(3, -(k // d), g) % g
    require(pow(zeta, d, g) == 1, '(A, -K) is not a relation modulo g.')
    value = 1
    for n in range(d, bound + 1, d):
        value = value * base % g
        shifted = value
        for _ in range(d):
            if shifted == 1:
                return n, 1
            if shifted == g - 1:
                return n, -1
            shifted = shifted * zeta % g
    return None


def primes_to(limit: int) -> list[int]:
    """Sieve every prime up to the limit."""
    flags = bytearray([1]) * (limit + 1)
    flags[0] = flags[1] = 0
    for i in range(2, isqrt(limit) + 1):
        if flags[i]:
            flags[i * i :: i] = bytearray(len(flags[i * i :: i]))
    return [i for i in range(limit + 1) if flags[i]]


def divisors_above_one(n: int, primes: list[int]) -> list[int]:
    """Every divisor g > 1 of n <= SIEVE^2, by trial division to SIEVE."""
    require(0 < n <= SIEVE * SIEVE, 'Input outside the trial-division range.')
    powers: list[list[int]] = []
    for p in primes:
        if p * p > n:
            break
        if n % p == 0:
            column = [1]
            while n % p == 0:
                column.append(column[-1] * p)
                n //= p
            powers.append(column)
    if n > 1:
        powers.append([1, n])
    out = []
    for choice in product(*powers):
        g = 1
        for x in choice:
            g *= x
        if g > 1:
            out.append(g)
    return sorted(out)


def quotient_order(g: int) -> int:
    """Order of the image of <2, 3> in the units modulo g and +-1, by listing."""
    seen, frontier = {1, g - 1}, [1]
    while frontier:
        x = frontier.pop()
        for m in (2, 3):
            y = x * m % g
            if y not in seen:
                seen.update((y, g - y))
                frontier.append(y)
    return len(seen) // 2


def content(a: int, k: int, g: int) -> int:
    """Largest c with (A/c, -K/c) a signed relation modulo g."""
    d = gcd(a, k)
    return max(
        c
        for c in range(1, d + 1)
        if d % c == 0 and pow(2, a // c, g) * pow(3, -(k // c), g) % g in (1, g - 1)
    )


def words(k: int, a: int) -> Iterator[tuple[int, ...]]:
    """Every positive composition of a into k parts."""
    for cuts in combinations(range(1, a), k - 1):
        bounds = (0, *cuts, a)
        yield tuple(bounds[i + 1] - bounds[i] for i in range(k))


def rho(word: tuple[int, ...]) -> int:
    """The word numerator: sum of 3^(K-1-i) 2^(E_i) over prefix sums E_i."""
    k, prefix, total = len(word), 0, 0
    for i, e in enumerate(word):
        total += 3 ** (k - 1 - i) * 2**prefix
        prefix += e
    return total


def check_range(checker: Checker) -> None:
    """Part 1: the size comparison below A = 2048 and the cells it leaves."""
    cells, below = 0, []
    for a in range(2, RANGE):
        two, three = 1 << a, 1
        for k in range(1, a):
            three *= 3
            delta = two - three
            if delta <= 0:
                break
            if delta == 1:
                continue
            cells += 1
            # Delta >= 2^(7A/8+1) exactly when Delta^8 >= 2^(7A+8).
            if delta.bit_length() > (7 * a + 15) // 8:
                continue
            if delta**8 < 1 << (7 * a + 8):
                below.append((k, a))
    checker.check(
        'complete positive-cell coverage below A = 2048',
        cells == 1321484,
    )
    checker.check(
        'Delta >= 2^(7A/8+1) at all but 33 cells, none with A > 46',
        below == BELOW and max(a for _, a in below) == 46,
    )
    checker.check(
        'size comparison is sharp: (29, 46) below, (41, 65) above by under one bit',
        (2**46 - 3**29) ** 8 < 2**330 and 2**463 <= (2**65 - 3**41) ** 8 < 2**471,
    )
    found = {}
    for k, a in below:
        relation = least_relation(a, k, 2**a - 3**k, a * k)
        if relation is not None:
            found[k, a] = relation
    checker.check(
        'least relation with N <= AK exists at exactly six of the 33 cells',
        found == WITHIN,
    )
    checker.check(
        'margin N <= 3AK/4 holds modulo Delta at exactly four cells below A = 2048',
        [key for key, (n, _) in found.items() if 4 * n <= 3 * key[0] * key[1]]
        == MARGIN,
    )


def check_words(checker: Checker) -> None:
    """Part 2: every positive word of the four margin cells."""
    counts, classes, integral = [], [], []
    for k, a in MARGIN:
        delta = 2**a - 3**k
        cell = list(words(k, a))
        counts.append(len(cell))
        # one representative per rotation class: the least rotation of a word
        classes.append(len({min(w[i:] + w[:i] for i in range(k)) for w in cell}))
        integral += [w for w in cell if rho(w) % delta == 0]
    checker.check(
        'the four margin cells hold 1, 3, 6 and 35 words; only (2, 2) is integral',
        counts == [1, 3, 6, 35] and integral == [(2, 2)],
    )
    checker.check(
        'those 45 words fall into 1, 2, 2 and 7 rotation classes, 12 in all',
        classes == [1, 2, 2, 7] and sum(counts) == 45 and sum(classes) == 12,
    )


def check_divisors(checker: Checker) -> None:
    """Part 3: the margin modulo every divisor g > 1 of Delta, A <= 36."""
    primes = primes_to(SIEVE)
    cells = pairs = listed = nested = strict = 0
    identity = consumer = below = divides = True
    margin, proper, largest = 0, 0, (0, 0, 0, 0)
    for a in range(2, CENSUS + 1):
        for k in range(1, a):
            delta = 2**a - 3**k
            if delta <= 1:
                continue
            cells += 1
            least: dict[int, int | None] = {}
            for g in divisors_above_one(delta, primes):
                pairs += 1
                relation = least_relation(a, k, g, a * k)
                least[g] = None if relation is None else relation[0]
                if g < LISTED:
                    listed += 1
                    exact = content(a, k, g) * quotient_order(g)
                    identity &= least[g] == (exact if exact <= a * k else None)
                if relation is None:
                    continue
                n, sign = relation
                consumer &= g ** (2 * k) < 2 ** (
                    a * k + n + (0 if sign == 1 else 2 * k)
                )
                if 4 * n <= 3 * a * k:
                    margin += 1
                    below &= g**8 < 1 << (7 * a + 8)
                    if g < delta:
                        proper += 1
                        largest = max(largest, (g, k, a, n))
            for g, n in least.items():
                if n is None:
                    continue
                for h, m in least.items():
                    if g % h == 0:
                        nested += 1
                        strict += h < g
                        divides &= m is not None and n % m == 0
    checker.check(
        'complete divisor coverage at the 401 cells with A <= 36',
        (cells, pairs, listed) == (401, 3443, 2424),
    )
    checker.check(
        'least determinant modulo g equals c_g |H_g| for every g below 2^20',
        identity,
    )
    checker.check('consumer bound (4) at every least relation found', consumer)
    checker.check(
        'margin holds modulo 758 divisors, 754 of them proper, 2288 proper fail',
        (margin, proper, pairs - cells - proper) == (758, 754, 2288),
    )
    checker.check(
        'every divisor with the margin is below 2^(7A/8+1)',
        below,
    )
    checker.check(
        'largest proper divisor with the margin is 16105 at (K, A) = (21, 35)',
        largest == (16105, 21, 35, 322),
    )
    checker.check(
        'least determinant modulo a divisor of g divides the one modulo g',
        divides and (nested, strict) == (1546, 706),
    )


def check_minus_cycle(checker: Checker) -> None:
    """Part 4: the attained 3x-1 cycle at (K, A) = (7, 11)."""
    k, a, word = 7, 11, (1, 1, 1, 2, 1, 1, 4)
    modulus = 3**k - 2**a
    x, orbit = 17, []
    for e in word:
        orbit.append(x)
        y, r = divmod(3 * x - 1, 2**e)
        require(r == 0 and y % 2 == 1, 'Minus cycle step failed.')
        x = y
    checker.check(
        'the 3x-1 cycle of 17 closes with word (1,1,1,2,1,1,4) and conductor 139',
        x == 17
        and orbit == [17, 25, 37, 55, 41, 61, 91]
        and modulus == 139
        and sum(word) == a
        and rho(word) == 17 * modulus,
    )
    # A v + K u is unchanged by adding (A, -K). A relation with 0 < N <= AK
    # therefore has a representative with 0 <= u < A and -K < v <= K.
    hits = [
        abs(a * v + k * u)
        for u in range(a)
        for v in range(-k, k + 1)
        if a * v + k * u != 0
        and pow(2, u, modulus) * pow(3, v, modulus) % modulus in (1, modulus - 1)
    ]
    checker.check(
        'at that integral word the least determinant is 69 = |H| > 3AK/4',
        quotient_order(modulus) == 69
        and content(a, k, modulus) == 1
        and min(hits) == 69
        and 3 * a * k < 4 * 69,
    )


def main() -> int:
    """Run all declared exact checks and propagate any failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    check_range(checker)
    check_words(checker)
    check_divisors(checker)
    check_minus_cycle(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
