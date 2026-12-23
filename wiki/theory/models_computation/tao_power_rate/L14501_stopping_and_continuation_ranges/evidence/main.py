"""Replay the finite inequalities for L14501 with a C++17 compiler.

The default run computes the ternary correlations at depth 16.
--quick runs the scalar comparisons and a depth 7 transform checked
against direct summation. Neither run tests the asymptotic statements.
"""

from __future__ import annotations

from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path
from struct import Struct
from subprocess import PIPE, run
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

SOURCE = Path(__file__).resolve().parent / 'util' / 'row.cpp'
SCALE = 10**23
SUCCESS = 630929753571457
FAILURE = 369070246428542
MODULI = (1152921505870819351, 1152921507420501307, 1152921507937061959)
TRIPLE = Struct('=QQQ')
D = 3**14
BOUND = 892633727803199852235


def logarithm(z):
    """Enclose the natural logarithm for z = 2 or 3."""
    t = F(z - 1, z + 1)
    lo = 2 * sum(t**i / i for i in range(1, 49, 2))
    return lo, lo + 2 * t**49 / (49 * (1 - t**2))


def power_lower(x, a, b):
    """Lower dyadic approximation to x^(a/b) for 0 <= x <= 1."""
    scale = 1 << 48
    bound = scale**b * x.numerator**a // x.denominator**a
    lo, hi = 0, scale + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**b <= bound:
            lo = mid
        else:
            hi = mid
    return F(lo, scale)


def triple_test(k):
    """Check triples having k copies of x in [0,1] and 3-k ones."""
    c, r = F(77, 400), F(71, 59)
    stop = F(999, 1000)
    # On [stop,1] bound A'' from below, using g >= x^2.
    second = 2 * k**2 * (2 - r) * stop / 9 + 2 * k * (r - 1) * stop**2 / 3
    if second <= (2 * k**2 + 4 * c) / 9:
        return False

    # Compare the tangent to the convex A at a with B at both endpoints.
    todo = [(F(0), stop, 0)]
    while todo:
        a, b, level = todo.pop()
        g = (3 - k + k * power_lower(a, 71, 59)) / 3
        value = power_lower(g, 118, 71)
        slope = F(2 * k, 3) * power_lower(g, 47, 71) * power_lower(a, 12, 59)
        if all(
            9 * (value + slope * (x - a)) > (3 - k + k * x) ** 2 + 2 * c * (1 - x) ** 2
            for x in (a, b)
        ):
            continue
        if level >= 32:
            return False
        mid = (a + b) / 2
        todo.extend(((a, mid, level + 1), (mid, b, level + 1)))
    return True


def scalar_tests(check):
    lo2, hi2 = logarithm(2)
    lo3, hi3 = logarithm(3)
    lo, hi = lo2 / hi3, hi2 / lo3
    check.check('gap weights', F(SUCCESS, 10**15) < lo < hi < 1 - F(FAILURE, 10**15))
    check.check('three-point contraction', triple_test(1) and triple_test(2))
    check.check(
        'centered norm and change of exponent',
        D**125 * F(BOUND, 2**120) ** 64 < F(1905, 10000) ** 189
        and D**8 < F(100922, 100000) ** 13419
        and F(190501, 10**6) * F(100922, 100000) < F(192258, 10**6) < F(77, 400),
    )
    d, u = F(47, 142), F(47, 95)
    theta = F(3, 2)
    bias = (2 * hi - 1) ** 2
    a = F(6, 7)
    check.check(
        'binary budget and matching margins',
        F(1, 2) < lo < hi < F(2, 3)
        and 2 ** (2 * 142 - 47) > 3**142
        and 4 * theta > 5
        and (1 - bias) / (1 + bias) > a
        and a * F(49, 50) > u
        and a * (F(49, 50) + u / 2) > 2 * u
        and (1 + u) * (1 - theta / 2) < 1
        and a * (1 - 2 * d / theta) > d
        and a * (1 - d / theta) > 2 * d,
    )


def direct():
    """At depth seven sum each lag directly, using inverse gap powers."""
    row = [SCALE]
    for depth in range(1, 8):
        modulus = 3**depth
        weights = [x * SUCCESS // 10**15 for x in row]
        row = [0] * modulus
        for gap in range(1, 65):
            unit = pow(2, -gap, modulus)
            for i, weight in enumerate(weights):
                row[(1 + 3 * i) * unit % modulus] += weight
            weights = [x * FAILURE // 10**15 for x in weights]
    a = row[2::3]
    n = len(a)
    correlations = [
        sum(x * a[(i + h) % n] for i, x in enumerate(a)) for h in range(n)
    ]
    return SCALE - sum(row), sum(a), correlations


def root(p, n):
    """Require order n modulo every prime factor of p."""
    for g in range(2, 128):
        w = pow(g, (p - 1) // n, p)
        if pow(w, n, p) == 1 and gcd(pow(w, n // 3, p) - 1, p) == 1:
            return w
    raise ValueError('no suitable root')


def residues(path, count):
    """Read a complete native-endian table in bounded chunks."""
    if path.stat().st_size != TRIPLE.size * count:
        raise ValueError('wrong correlation file size')
    with path.open('rb') as stream:
        while data := stream.read(TRIPLE.size * 4096):
            yield from TRIPLE.iter_unpack(data)


def moment(square, denominator):
    """Ceiling bound in units of 2^-160 for (square / denominator)^(189/128)."""
    z = ((square << 160) + denominator - 1) // denominator
    if z == 0:
        return 0
    value = term = z
    for index in range(1, 8):
        term = 1 + isqrt((term << 160) - 1)
        if index in (2, 3, 4, 5, 7):
            value *= term
    return 1 + ((value - 1) >> 800)


def replay(check, work, exe, depth):
    """Reconstruct all triples by CRT, counting opposite lags together."""
    d = 3 ** (depth - 2)
    args = [str(z) for p in MODULI for z in (p, root(p, 3 * d))]
    result = run([exe, str(depth), *args], cwd=work, check=True, stdout=PIPE, text=True)
    deficit, mass = map(int, result.stdout.split())
    print(f'depth {depth}, deficit {deficit}, row mass {mass}', flush=True)
    if not (0 < mass <= SCALE - deficit <= SCALE):
        raise ValueError('invalid row mass')
    if depth == 7:
        gap, total, reference = direct()
        check.check('direct depth-seven mass', (gap, total) == (deficit, mass))
    else:
        check.check(
            'depth-sixteen mass and perturbation',
            (deficit, mass) == (2947907304, 73042271030916448094045)
            and 4 * D * deficit * 10**6 < mass,
        )

    modulus = prod(MODULI)
    if modulus <= SCALE**2:
        raise ValueError('insufficient CRT range')
    # Each coefficient is one in its own ring and zero in the other two.
    a, b, c = [(modulus // p) * pow(modulus // p, -1, p) for p in MODULI]
    count = (d + 1) // 2
    tables = [residues(work / f'{i}.bin', count) for i in range(3)]
    seen = correlation_sum = upper = 0
    denominator = 2 * mass**4
    for h, rows in enumerate(zip(*tables, strict=True)):
        u, v, w = (
            (a * x + b * y + c * z) % modulus for x, y, z in zip(*rows, strict=True)
        )
        if max(u, v, w) > mass**2:
            raise ValueError('correlation outside possible range')
        weight = 1 if h == 0 else 2
        seen += weight
        correlation_sum += weight * (u + v + w)
        square = (u - v) ** 2 + (v - w) ** 2 + (w - u) ** 2
        ceiling = moment(square, denominator)
        upper += weight * ceiling
        if depth == 7:
            if (u, v, w) != tuple(reference[h::d]):
                raise ValueError(f'direct lag mismatch at {h}')
            if (square**189 << (160 * 128)) > ceiling**128 * denominator**189:
                raise ValueError('moment underestimate')
    check.check(
        f'depth {depth} complete cyclic mass', seen == d and correlation_sum == mass**2
    )
    print(f'depth {depth}, moment upper numerator at 160 bits {upper}')
    if depth == 16:
        check.check('depth-sixteen moment', upper <= BOUND << 40)


def main():
    quick = evidence_parser(__doc__).parse_args().quick
    check = Checker()
    scalar_tests(check)
    with TemporaryDirectory() as directory:
        work = Path(directory)
        exe = work / 'row'
        run(['c++', '-std=c++17', '-O3', SOURCE, '-o', exe], cwd=work, check=True)
        replay(check, work, exe, 7)
        if quick:
            print('Reduced check. The depth-sixteen correlation bound was skipped.')
        elif check.passed:
            replay(check, work, exe, 16)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
