"""Check the six remaining inverse steps in the duration equality case."""

from __future__ import annotations

from fractions import Fraction
from functools import cache
from math import ceil


@cache
def _offset(j: int, v: int, *, unit: bool) -> Fraction:
    """Largest offset for j inverse steps, optionally requiring a unit source."""
    if j == 0:
        return Fraction(0)
    best = Fraction(0)
    upper = 1 + 3 * (Fraction(3, 2) ** (j - 1) - 1)
    gap = 1
    while upper > (1 << gap) * best:
        w, remainder = divmod((v << gap) - 1, 3)
        if not remainder and (w % 3 or (j == 1 and not unit)):
            candidate = (1 + 3 * _offset(j - 1, w % (3**j), unit=unit)) / (1 << gap)
            best = max(best, candidate)
        gap += 1
    return best


def _main() -> None:
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    modulus = 3**7
    endpoint = 1
    offset = Fraction(0)
    for gap in reversed((4, 2, 4, 2, 2, 4)):
        endpoint = (3 * endpoint + 1) * pow(2, -gap, modulus) % modulus
        offset = (3 * offset + 1) / (1 << gap)
    assert endpoint == 1330 and (23 * endpoint - 11 + 39) % modulus == 0
    assert offset == _offset(6, endpoint, unit=True) == Fraction(34243, 262144)
    assert _offset(6, endpoint, unit=False) == offset + Fraction(729, 262144)
    assert 11 - 23 * offset < 8

    limit = 23 * (Fraction(3, 2) ** 6 - 1)
    assert limit * Fraction(11, 3) < 877
    counts = [0, 0, 0]
    candidates = 0
    for b in range(1, 877, 2):
        if b % 3 == 0:
            continue
        u = b
        seen = set()
        duration = 0
        while u != 11 and u not in seen:
            seen.add(u)
            assert len(seen) <= 61
            u = 3 * u + 23
            while u % 2 == 0:
                u //= 2
                duration += 1
        if u != 11:
            counts[0] += 1
            continue
        if len(seen) % 2:
            counts[1] += 1
            continue
        counts[2] += 1
        c = duration - 5 * (len(seen) // 2)
        factor = Fraction(2) ** c
        assert b >= 11 * factor
        if b >= limit + 8 * factor:
            continue
        candidates += 1
        v = (b - 39 * pow(2, c, modulus)) * pow(23, -1, modulus) % modulus
        best = _offset(6, v, unit=False)
        print(b, c, v, ceil(16 * best))
        if b == 11:
            assert c == 0 and v == endpoint
        else:
            assert b - 23 * Fraction(ceil(16 * best), 16) >= 8 * factor
    assert counts == [172, 60, 60] and candidates == 17
    print('All duration comparisons hold.')


if __name__ == '__main__':
    _main()
