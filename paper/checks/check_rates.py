"""Check the digit convolution, block widths and entropy exponent in Theorem E.

Run python3 -I -B checks/check_rates.py from the paper directory.
The integer transform in rates.cpp requires C++17 and 128-bit integers.
"""

from __future__ import annotations

import subprocess
from collections.abc import Iterator
from fractions import Fraction
from math import gcd, isqrt, prod
from pathlib import Path
from struct import Struct
from tempfile import TemporaryDirectory

_SCALE = 10**23
_P, _Q, _DEN = 630_929_753_571_457, 369_070_246_428_542, 10**15
_MODULI = (1152921505870819351, 1152921507420501307, 1152921507937061959)
_TRIPLE = Struct('=QQQ')


def _log_bounds(value: Fraction) -> tuple[Fraction, Fraction]:
    """Bound the natural logarithm for 1 < value <= 3."""
    t = (value - 1) / (value + 1)
    lower = sum(2 * t**i / i for i in range(1, 49, 2))
    upper = lower + 2 * t**49 / (49 * (1 - t**2))
    return lower, upper


def _three_points() -> None:
    """Locate the positive roots of the derivative and test the possible new minimum."""
    lower = Fraction(1_018_607, 10**6)
    upper = Fraction(1_018_608, 10**6)

    def polynomial(u: Fraction) -> Fraction:
        """Give the sign of the derivative of the three-point ratio."""
        return 646 * u**71 - 1108 * u**59 + 1754 * u**12 - 1292

    assert polynomial(Fraction(1)) == 0
    assert polynomial(Fraction(101, 100)) > 0 > polynomial(lower)
    assert polynomial(upper) > 0
    assert (2 + lower**71) / 3 > Fraction(190_076, 10**5)
    assert (554 * upper**118 + 1292 * upper**59 + 1754) / 3600 < Fraction(290_762, 10**5)
    assert 190_076**118 > 290_762**71 * 10**235


def _rates() -> None:
    """Check the digit weights, the four matching margins and the entropy bound."""
    log2, log3 = _log_bounds(Fraction(2)), _log_bounds(Fraction(3))
    assert Fraction(_P, _DEN) < log2[0] / log3[1]
    assert log2[1] / log3[0] < 1 - Fraction(_Q, _DEN)
    assert 2**237 > 3**142 and 3**4 > 2**5 and 3**53 > 2**84
    assert 13 * 11**2 < 42**2

    r, q = Fraction(71, 59), Fraction(71, 24)
    d, rate = Fraction(47, 142), Fraction(142, 95)
    assert 2 / r + 1 / q == 2
    assert 2 / r - 1 == 2 * d and rate * (1 - d) == 1
    u = rate - 1
    a = Fraction(3, 7)
    assert a * Fraction(49, 50) - u / 2 == Fraction(82, 475)
    assert a * (Fraction(49, 50) + u / 2) - u == Fraction(104, 3325)
    assert a * (1 - 4 * d / 3) - d / 2 == Fraction(21, 284)
    assert a * (1 - 2 * d / 3) - d == Fraction(3, 994)

    # Entropy decreases to the right of one half.
    for p in (Fraction(_P, _DEN), 1 - Fraction(_Q, _DEN)):
        for i in (0, 1):
            entropy = p * _log_bounds(1 / p)[i] + (1 - p) * _log_bounds(1 / (1 - p))[i]
            exponent = 1 - rate * (1 - entropy / log2[1 - i])
            assert 925_196_682_744 < 10**12 * exponent < 925_196_682_746


def _direct() -> tuple[int, int, list[int]]:
    """At depth seven sum each lag directly, using inverse gap powers."""
    row = [_SCALE]
    for depth in range(1, 8):
        modulus = 3**depth
        weights = [x * _P // _DEN for x in row]
        row = [0] * modulus
        for gap in range(1, 65):
            unit = pow(2, -gap, modulus)
            for i, weight in enumerate(weights):
                row[(1 + 3 * i) * unit % modulus] += weight
            weights = [x * _Q // _DEN for x in weights]
    a = row[2::3]
    n = len(a)
    correlations = [
        sum(x * a[(i + h) % n] for i, x in enumerate(a)) for h in range(n)
    ]
    return _SCALE - sum(row), sum(a), correlations


def _root(p: int, n: int) -> int:
    """Require order n modulo every prime factor of p."""
    for g in range(2, 128):
        w = pow(g, (p - 1) // n, p)
        if pow(w, n, p) == 1 and gcd(pow(w, n // 3, p) - 1, p) == 1:
            return w
    raise ValueError('no suitable root')


def _residues(path: Path, count: int) -> Iterator[tuple[int, int, int]]:
    """Read a complete native-endian table in bounded chunks."""
    if path.stat().st_size != _TRIPLE.size * count:
        raise ValueError('wrong correlation file size')
    with path.open('rb') as stream:
        while data := stream.read(_TRIPLE.size * 4096):
            yield from _TRIPLE.iter_unpack(data)


def _moment(square: int, denominator: int) -> int:
    """Round up the squared correlation and then its 71/48 power."""
    z = ((square << 96) + denominator - 1) // denominator
    if z <= 1:
        return z

    # The least t with t**48 >= z**71 is one plus the floor of the
    # 48th root of z**71 - 1. Take four square roots and one cube root.
    n = z**71 - 1
    for _ in range(4):
        n = isqrt(n)
    root = 1 << ((n.bit_length() + 2) // 3)
    while True:
        smaller = (2 * root + n // (root * root)) // 3
        if smaller >= root:
            return root + 1
        root = smaller


def _replay(work: Path, exe: Path, depth: int) -> None:
    """Recover each correlation by the Chinese remainder theorem."""
    d = 3 ** (depth - 2)
    args = [str(z) for p in _MODULI for z in (p, _root(p, 3 * d))]
    result = subprocess.run(
        [exe, str(depth), *args], cwd=work, check=True, capture_output=True, text=True
    )
    deficit, mass = map(int, result.stdout.split())
    print(f'depth {depth}, deficit {deficit}, row mass {mass}', flush=True)
    assert 0 < mass <= _SCALE - deficit <= _SCALE
    if depth == 7:
        gap, total, reference = _direct()
        assert (gap, total) == (deficit, mass)
    else:
        assert (deficit, mass) == (2_947_907_304, 73_042_271_030_916_448_094_045)
        assert 4 * d * deficit * 10**6 < mass

    modulus = prod(_MODULI)
    assert modulus > _SCALE**2
    a, b, c = [(modulus // p) * pow(modulus // p, -1, p) for p in _MODULI]
    count = (d + 1) // 2
    tables = [_residues(work / f'{i}.bin', count) for i in range(3)]
    seen = correlation_sum = upper = 0
    denominator = 2 * mass**4
    for h, rows in enumerate(zip(*tables)):
        u, v, w = (
            (a * x + b * y + c * z) % modulus for x, y, z in zip(*rows)
        )
        assert max(u, v, w) <= mass**2
        weight = 1 if h == 0 else 2
        seen += weight
        correlation_sum += weight * (u + v + w)
        square = (u - v) ** 2 + (v - w) ** 2 + (w - u) ** 2
        ceiling = _moment(square, denominator)
        upper += weight * ceiling
        if depth == 7:
            assert (u, v, w) == tuple(reference[h::d])
            z = ((square << 96) + denominator - 1) // denominator
            assert z == ceiling == 0 or (ceiling - 1) ** 48 < z**71 <= ceiling**48
    assert seen == d and correlation_sum == mass**2
    print(f'depth {depth}, upper sum in units of 2^(-142): {upper}')
    if depth == 16:
        assert upper == 3_506_920_748_531_835_337_849_468_335
        assert d**47 * Fraction(upper, 2**142) ** 24 < Fraction(24, 125) ** 71
        assert Fraction(24, 125) + Fraction(1, 10**6) < Fraction(77, 400)


def _main() -> None:
    """Verify the finite comparisons and the two exact convolution tables."""
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    _rates()
    _three_points()
    source = Path(__file__).with_name('rates.cpp').resolve()
    with TemporaryDirectory() as directory:
        work = Path(directory)
        exe = work / 'rates'
        subprocess.run(['c++', '-std=c++17', '-O3', source, '-o', exe], cwd=work, check=True)
        _replay(work, exe, 7)
        _replay(work, exe, 16)
    print('All comparisons hold.')


if __name__ == '__main__':
    _main()
