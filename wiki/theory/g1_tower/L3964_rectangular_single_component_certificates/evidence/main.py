"""Exact finite support for the rectangular single-component proof.

From the repository root run uv run --no-sync python with this file path.
Default: eight choices, orders through 30; --quick: three small choices.
Checks exact contacts, denominators, complete contents, paid heights, actual
source valuations, prefix pullbacks, signed controls and failure of the
bounded-defect transplant, using python-flint rational arithmetic.
No external data. All guards survive -O.
Finite checks do not replace the infinite argument in the written proof.
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

from flint import ctx, fmpq as Q

from tools import Checker, evidence_parser

ctx.threads = 1
sys.set_int_max_str_digits(0)
OUT = Path(__file__).resolve().parent / 'output'


def require(condition, message):
    if not condition:
        raise ValueError(message)


def v2(x):
    x = Q(x)
    require(x, 'x')
    a, b = (abs(int(x.p)), int(x.q))
    return (a & -a).bit_length() - (b & -b).bit_length()


def lg(x):
    x = Q(x)
    return math.log2(abs(int(x.p))) - math.log2(int(x.q))


def gaussian(q, n):
    row = [Q(1)]
    for k in range(1, n + 1):
        old = row
        row = (
            [Q(1)] + [old[j] + q ** (k - j) * old[j - 1] for j in range(1, k)] + [Q(1)]
        )
    return row


def test(n, h=1, d0=4, g=1, m=None):
    m = 12 * n // 7 if m is None else m
    require(m >= n, 'm >= n')
    q, z = (Q(2, 3) ** h, 2**g * Q(2, 3) ** (d0 + h))
    gb = gaussian(q, n)
    b = [(-1) ** j * q ** (m * j) * gb[j] * z**j for j in range(n + 1)]
    a = [q ** (k * (k - 1) // 2) * z**k for k in range(m + n + 5)]
    conv = [
        sum((b[j] * a[k - j] for j in range(min(n, k) + 1)), Q(0))
        for k in range(len(a))
    ]
    require(
        all(not conv[k] for k in range(m + 1, m + n + 1)),
        'all((not conv[k] for k in range(m + 1, m + n + 1)))',
    )
    P = h * (m * (m + 1) // 2 + m * n) + (g + d0 + h) * (m + n + 1)
    require(v2(conv[m + n + 1]) == P, 'v2(conv[m + n + 1]) == P')
    require(
        all(v2(conv[k + 1]) > v2(conv[k]) for k in range(m + n + 1, len(a) - 1)),
        'all((v2(conv[k + 1]) > v2(conv[k]) for k in range(m + n + 1, len(a) - 1)))',
    )
    E = m * (m - 1) // 2 + n * (n + 1) // 2
    den = 3 ** (h * E + (d0 + h) * m)
    require(
        all((x * den).q == 1 for x in b + conv[: m + 1]),
        'all(((x * den).q == 1 for x in b + conv[:m + 1]))',
    )
    B, A = (sum(b), sum(conv[: m + 1]))
    c = (2**g - 1) * Q(2, 3) ** d0
    pair = [B, B + c * A]
    clear = math.lcm(*(int(x.q) for x in pair))
    ints = [int(x * clear) for x in pair]
    content = math.gcd(*ints)
    primitive = [x // content for x in ints]
    require(all(x > 0 for x in primitive), 'all((x > 0 for x in primitive))')
    require(primitive[0] % 2, 'primitive[0] % 2')
    cost = Q(clear, content) * sum(
        (abs(b[j]) * (2 + c * sum(a[: m - j + 1])) for j in range(n + 1)), Q(0)
    )
    require(cost >= sum(primitive), 'cost >= sum(primitive)')
    H = P + v2(c)
    word_length = (m + n + 2) * (d0 + g) + h * (m + n + 1) * (m + n + 2) // 2
    prec = max(H + 20, word_length + 2)
    modulus = 1 << prec
    val, k = (0, 0)
    while True:
        x = q ** (k * (k - 1) // 2) * z**k
        if v2(x) >= prec:
            break
        val = (val + int(x.p) * pow(int(x.q), -1, modulus)) % modulus
        k += 1
    source = (-1 - int(c.p) * pow(int(c.q), -1, modulus) * val) % modulus
    state = source
    for k in range(m + n + 2):
        for _ in range(d0 + h * k):
            require(state % 2 == 1, 'direct odd-run parity')
            state = (3 * state + 1) // 2
        for _ in range(g):
            require(state % 2 == 0, 'direct even-gap parity')
            state //= 2
    require(word_length > H, 'finite prefix determines exact source precision')
    if g == 1 and n >= 4:
        require(
            cost <= 16 * 3 ** (d0 + h * E + 2 * n * (d0 + h)), 'uniform complete charge'
        )
    actual = (primitive[0] * source + primitive[1]) % modulus
    require(actual and v2(actual) == H, 'actual and v2(actual) == H')
    raw_cost = (
        den
        * 3**d0
        * sum((abs(b[j]) * (2 + c * sum(a[: m - j + 1])) for j in range(n + 1)), Q(0))
    )
    result = dict(
        n=n,
        m=m,
        h=h,
        d0=d0,
        g=g,
        P=P,
        H=H,
        E=E,
        paid_gain=H - lg(cost),
        raw_gain=H - lg(raw_cost),
        content_bits=math.log2(content),
        primitive=list(map(str, primitive)),
        coefficient_lift=list(map(str, b)),
        paid=str(cost),
        source_bits=prec,
        source=str(source),
    )
    print(
        {
            k: v
            for k, v in result.items()
            if k not in {'primitive', 'coefficient_lift', 'paid', 'source'}
        },
        flush=True,
    )
    return result


def test_bounded_defect(n, expected_H):
    """Keep the affine denominator and rebuild the numerator on the actual tape."""
    m = 2 * n
    q, z = Q(2, 3), 2 * Q(2, 3) ** 5
    b = [(-1) ** j * q ** (m * j) * c * z**j for j, c in enumerate(gaussian(q, n))]
    depths = [4 + k + k.bit_count() % 2 for k in range(m + n + 20)]
    S = [0]
    for d in depths[1:]:
        S.append(S[-1] + d)
    a = [2**k * Q(2, 3) ** s for k, s in enumerate(S)]
    conv = [
        sum((b[j] * a[k - j] for j in range(min(n, k) + 1)), Q(0))
        for k in range(len(a))
    ]
    require(
        all(conv[k] for k in range(m + 1, m + n + 1)),
        'every transplanted contact fails, first at m+1',
    )
    B, A, c = sum(b), sum(conv[: m + 1]), Q(16, 81)
    pair = [B, B + c * A]
    clear = math.lcm(*(int(x.q) for x in pair))
    raw = [int(x * clear) for x in pair]
    content = math.gcd(*raw)
    primitive = [x // content for x in raw]
    cost = Q(clear, content) * sum(
        (abs(b[j]) * (2 + c * sum(a[: m - j + 1])) for j in range(n + 1)), Q(0)
    )
    require(content == 1, 'bounded-defect image content is one')
    require(cost >= sum(map(abs, primitive)), 'complete bounded-defect charge')
    # All omitted moments have larger valuation, so this is an actual source
    # residue, rather than an unchecked approximation to its infinite tail.
    precision = v2(a[-1])
    modulus = 1 << precision
    source = sum(int(x.p) * pow(int(x.q), -1, modulus) for x in a) % modulus
    source = (-1 - 16 * pow(81, -1, modulus) * source) % modulus
    word_length = sum(d + 1 for d in depths[: m + n + 2])
    require(precision > word_length, 'source precision covers the complete prefix')
    state = source
    for d in depths[: m + n + 2]:
        for _ in range(d):
            require(state % 2 == 1, 'bounded-defect odd-run parity')
            state = (3 * state + 1) // 2
        require(state % 2 == 0, 'bounded-defect even-gap parity')
        state //= 2
    value = (primitive[0] * source + primitive[1]) % modulus
    require(value != 0 and v2(value) == expected_H, 'bounded-defect exact valuation')
    require(expected_H < precision, 'valuation lies below known source precision')
    require(cost > 2**expected_H, 'bounded-defect transplanted paid gain is negative')
    print(
        dict(
            bounded_defect_order=n,
            first_broken_contact=m + 1,
            broken_contacts=n,
            H=expected_H,
            paid_gain=expected_H - lg(cost),
            content=content,
        ),
        flush=True,
    )


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    cases = [(1, 1, 4, 1), (2, 1, 4, 1), (4, 1, 4, 1)]
    if not args.quick:
        cases += [
            (12, 1, 4, 1),
            (30, 1, 4, 1),
            (12, 2, 4, 1),
            (12, 1, 4, 3),
            (12, 1, 1, 1),
        ]
    for n, h, d0, g in cases:
        row = test(n, h, d0, g, m=2 * n)
        U, V = map(int, row['primitive'])
        raw = [9 * U, 5 * U + 4 * V]
        content = math.gcd(*raw)
        pulled = [x // content for x in raw]
        modulus = 1 << row['source_bits']
        original = (4 * int(row['source']) - 5) * pow(9, -1, modulus) % modulus
        value = (pulled[0] * original + pulled[1]) % modulus
        require(
            content % 2 == 1 and value != 0 and (v2(value) == row['H'] + 2),
            'complete prefix content and actual valuation',
        )
        require(
            all(x > 0 for x in pulled) and sum(pulled) <= 14 * Q(row['paid']),
            'complete prefix price and negative root',
        )
        checker.check(
            f'exact contacts, content, charge, source and prefix {(n, h, d0, g)}', True
        )
    defects = [(4, 99)]
    if not args.quick:
        defects += [(8, 251), (12, 466), (20, 1090), (30, 2230)]
    for n, H in defects:
        test_bounded_defect(n, H)
        checker.check(f'bounded-defect transplant fails at order {n}', True)
    for a, eta, d, g, x in [(3, 1, 1, 1, 1), (3, -1, 2, 1, 5), (5, 1, 2, 3, 1)]:
        start = x
        for k in range(d + g):
            require(x % 2 == (1 if k < d else 0), 'control parity')
            x = (a * x + eta) // 2 if x % 2 else x // 2
        require(x == start, 'signed control cycle')
        require(2 ** (d + g) == a**d + eta * (2**g - 1), 'signed reset')
    require(3**5 < 2**8 < 5**5, 'base-three margin and base-five failure')
    checker.check('three signed cycles and multiplier-sensitive margin', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
