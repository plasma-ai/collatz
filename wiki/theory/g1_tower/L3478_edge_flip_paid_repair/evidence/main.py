"""Exact checks of the edge-flip double-contact obstruction and its repair.

Reconstructs full integer pairs at n=1,2,4,8,12 with zero/one/mixed
prefixes and mixed futures. Checks paid coordinates, exact contacts,
primitive content, full norms, finite tail valuations and component signs.
About half a minute. --quick uses n=1,2,4. Infinite claims use the proof.
"""

from __future__ import annotations

import json
import math
import random
from fractions import Fraction as F

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
QBASE, ZBASE, U = F(2**36, 3**29), F(2**19, 3**18), F(8, 9)
V = U**7


def ck(ok: bool, label: str) -> None:
    """Record an obligation and stop immediately on failure."""
    CHECKER.check(label, bool(ok))
    if not ok:
        raise ArithmeticError(label)


def valuation(x: int | F, prime: int) -> int:
    """Compute the exact prime valuation of a nonzero rational."""
    x = F(x)
    ck(x != 0, 'valuation input is nonzero')
    top, bottom = abs(x.numerator), x.denominator
    if prime == 2:
        return (top & -top).bit_length() - (bottom & -bottom).bit_length()
    value = 0
    while top % prime == 0:
        top //= prime
        value += 1
    while bottom % prime == 0:
        bottom //= prime
        value -= 1
    return value


def mulroot(poly: list[F], root: F) -> list[F]:
    """Multiply a coefficient list by one minus root times X."""
    return [
        (poly[j] if j < len(poly) else F(0)) - (root * poly[j - 1] if j else F(0))
        for j in range(len(poly) + 1)
    ]


def physical(poly: list[F], clearing: int) -> list[int]:
    """Apply the q-polynomial transformation and its paid three clearing."""
    qq = [
        3**clearing * ZBASE**j * QBASE ** (-j * (j + 1) // 2) * x
        for j, x in enumerate(poly)
    ]
    ck(all(x.denominator == 1 for x in qq), 'Q is integral')
    return [int(x) for x in qq]


def coefficient(qq: list[int], source: list[F], k: int) -> F:
    """Compute one coefficient of the exact source product."""
    return sum((qq[j] * source[k - j] for j in range(min(k, len(qq) - 1) + 1)), F(0))


def paid_weights(order: int, start: int, counts: list[int]) -> list[int]:
    """Construct the full dyadic and three-adic coordinate prices."""
    weights = []
    for j in range(2 * order + 1):
        c = 36 * (start * j + (j - 1) ** 2 // 4 - j * (j + 1) // 2)
        c += 19 * j + 21 * (j // 2)
        k = start - 1 - j
        b = 29 * k * (k - 1) // 2 + 32 * k + 2 * counts[k + 1] + 2
        weights.append(2**c * 3**b)
    return weights


def integer_prefix(qq: list[int], h: list[F], start: int) -> list[int]:
    """Reconstruct and check every coefficient of the integral prefix."""
    pp = [coefficient(qq, h, k) for k in range(start)]
    ck(all(x.denominator == 1 for x in pp), 'complete prefix P is integral')
    return [int(x) for x in pp]


def check_case(n: int, prefix: str) -> dict[str, int | str]:
    """Check both pairs on one order and deterministic complete source."""
    rng = random.Random(834 + n)
    bits = [rng.randrange(2) for _ in range(5 * n + 7)]
    if prefix != 'mixed':
        bits[: 2 * n] = [int(prefix == 'ones')] * (2 * n)
    bits[2 * n : 5 * n] = [1] + [0] * (3 * n - 1)
    counts = [0]
    for bit in bits:
        counts.append(counts[-1] + bit)
    d0 = counts[2 * n]
    aa = [
        QBASE ** (k * (k - 1) // 2) * ZBASE**k * U ** counts[k]
        for k in range(len(bits))
    ]
    bb = [aa[k] * U ** (7 * k + bits[k] + 1) for k in range(len(bits))]
    hh = [a - b for a, b in zip(aa, bb)]
    start = 4 * n
    gg = [F(1)]
    for k in range(start + 1, start + n):
        gg = mulroot(gg, QBASE**k)
    for k in range(start, start + n):
        gg = mulroot(gg, V * QBASE**k)
    jj = 1 - V
    for s in range(1, n):
        jj *= (1 - QBASE**s) * (1 - V * QBASE**s)
    kk = V**n * QBASE ** (n * (n - 1)) / 8
    ck(jj - kk > F(1, 4), 'ordinary lower bound for Q constant coefficient')
    ck(valuation(jj, 2) == valuation(jj - kk, 2) == 0, 'odd leading units')
    ck(valuation(jj, 3) == -29 * n * n + 15 * n, 'J three valuation')
    ck(
        valuation(jj - kk, 3) == -29 * n * n + 15 * n + 2,
        'two-power three cancellation',
    )
    rr = [
        (jj - kk) * (gg[j] if j < len(gg) else 0)
        - QBASE**start * jj * (gg[j - 1] if j else 0)
        for j in range(len(gg) + 1)
    ]
    clearing = 290 * n * n - 46 * n - 1 + 2 * d0
    qq = physical(rr, clearing)
    weights = paid_weights(n, start, counts)
    ck(all(x % w == 0 for x, w in zip(qq, weights)), 'bad pair is fully paid')
    uu = [x // w for x, w in zip(qq, weights)]
    ck(math.gcd(*uu) == 1, 'bad coordinate vector is primitive')
    ck(all(valuation(x, 2) == 0 for x in uu), 'bad vector has odd coordinates')
    ck(
        all(
            coefficient(qq, aa, k) == coefficient(qq, bb, k) == 0
            for k in range(start, start + n)
        ),
        'all separate component contacts',
    )
    pp = integer_prefix(qq, hh, start)
    ck(valuation(pp[-1], 3) == 0, 'last prefix coefficient is a three-adic unit')
    ck(math.gcd(*(pp + qq)) == 1, 'bad full coefficient content is one')
    precision = 414 * n * n - 10 * n + 3 * d0 + 3
    tail = [coefficient(qq, hh, 5 * n + t) for t in range(5)]
    ck(valuation(tail[0], 2) == precision, 'bad first error exact valuation')
    ck(
        all(valuation(x, 2) > precision for x in tail[1:]),
        'bad tested later valuations',
    )
    ck(
        all(coefficient(qq, source, 5 * n) > 0 for source in (aa, bb, hh)),
        'both component errors and their difference are positive',
    )
    cost = sum(abs(x) for x in pp + qq)
    ck(4 * cost > 3**clearing, 'bad full cost lower bound')
    if n >= 2:
        ck(cost > 2**precision, 'bad cost exceeds its exact precision budget')
    result = {
        'n': n,
        'prefix': prefix,
        'prefix_ones': d0,
        'bad_error_v2': precision,
        'bad_cost_bits_upper': cost.bit_length(),
        'bad_gain': precision - cost.bit_length(),
    }
    if n >= 2:
        order = n - 1
        rr = [F(1)]
        for k in range(start, start + order):
            for root in (QBASE**k, V * QBASE**k):
                rr = mulroot(rr, root)
        clearing = 261 * n * n - 89 * n + 15 + 2 * d0
        qq = physical(rr, clearing)
        weights = paid_weights(order, start, counts)
        ck(all(x % w == 0 for x, w in zip(qq, weights)), 'repaired pair is fully paid')
        ck(
            all(valuation(x // w, 2) == 0 for x, w in zip(qq, weights)),
            'repaired odd-coordinate guard',
        )
        pp = integer_prefix(qq, hh, start)
        ck(math.gcd(*(pp + qq)) == 1, 'repaired full coefficient content is one')
        ck(
            all(coefficient(qq, hh, k) == 0 for k in range(start, start + order)),
            'all repaired actual contacts',
        )
        precision = 414 * n * n - 118 * n - 1 + 3 * d0
        tail = [coefficient(qq, hh, start + order + t) for t in range(5)]
        ck(valuation(tail[0], 2) == precision, 'repaired first error exact valuation')
        ck(
            all(valuation(x, 2) > precision for x in tail[1:]),
            'repaired tested later valuations',
        )
        ck(
            all(coefficient(qq, source, start + order) > 0 for source in (aa, bb, hh)),
            'repaired component errors and difference are positive',
        )
        cost = sum(abs(x) for x in pp + qq)
        ck(cost < 2 * 3**clearing, 'repaired full cost upper bound')
        ck(cost < 2**precision, 'repaired positive gain')
        result.update(
            {
                'repaired_error_v2': precision,
                'repaired_cost_bits_upper': cost.bit_length(),
                'repaired_gain': precision - cost.bit_length(),
            }
        )
    return result


def main() -> int:
    """Run the selected finite domain and return the shared check status."""
    args = evidence_parser(__doc__).parse_args()
    ck(3**12 > 2**19, 'logarithm lower bound')
    ck(3**5 < 2**8, 'logarithm upper bound')
    ck(3**29 < 2**46, 'positive quadratic repair budget')
    ck(5**261 > 2**414, 'five-multiplier budget is negative')
    for n in (1, 2, 4) if args.quick else (1, 2, 4, 8, 12):
        for prefix in ('zeros', 'ones', 'mixed'):
            print(json.dumps(check_case(n, prefix)), flush=True)
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
