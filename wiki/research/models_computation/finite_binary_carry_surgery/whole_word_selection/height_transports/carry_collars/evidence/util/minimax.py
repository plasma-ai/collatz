"""Exact all-scale minimax for two supplied ordinary native cycles."""

from fractions import Fraction as Q
from functools import lru_cache
from math import gcd, lcm

from .bridge import require
from .collars import source_rows


def floor_log2(x):
    require(x > 0)
    e = x.numerator.bit_length() - x.denominator.bit_length()
    if Q(2)**e > x:
        e -= 1
    require(Q(2)**e <= x < Q(2)**(e + 1))
    return e


@lru_cache(maxsize=None)
def power_table(modulus):
    require(modulus > 1 and modulus % 2 == 1)
    value, powers = 1, {}
    while value not in powers:
        powers[value] = len(powers)
        value = 2 * value % modulus
    require(value == 1, 'powers did not form the expected unit subgroup')
    return powers


def phase_congruence(n, y, offset):
    modulus = abs(offset)
    require(modulus > 0 and modulus % 2 == 1)
    common = gcd(n, modulus)
    if gcd(y, modulus) != common:
        return None
    modulus //= common
    if modulus == 1:
        return 0, 1
    desired = (n // common) * pow(y // common, -1, modulus) % modulus
    powers = power_table(modulus)
    if desired not in powers:
        return None
    return powers[desired], len(powers)


def optimum(start, target, offset, multiplier=3, restricted=False):
    """Return the optimum eta=c/s radius; the target is explicitly supplied."""
    _, ns, source_gaps = source_rows(start, offset, multiplier)
    _, ys, target_gaps = source_rows(target, offset, multiplier)
    require(sum(source_gaps) * len(target_gaps)
            == sum(target_gaps) * len(source_gaps), 'unequal slopes')
    best = None
    for rotation in range(len(ys)):
        delta, aa, nn = 0, [], []
        for j in range(lcm(len(ns), len(ys))):
            i, h = j % len(ns), (j + rotation) % len(ys)
            nn.append(Q(ns[i]))
            aa.append(Q(2)**delta * ys[h])
            delta += target_gaps[h] - source_gaps[i]
        require(delta == 0)
        radius = max(abs(x * b - y * a) / (a + b)
                     for x, a in zip(nn, aa) for y, b in zip(nn, aa))
        lower = max((x - radius) / a for x, a in zip(nn, aa))
        upper = min((x + radius) / a for x, a in zip(nn, aa))
        require(0 < lower == upper, 'minimax intersection')
        require(max(abs(x - lower * a) for x, a in zip(nn, aa)) == radius)
        exponent, step = floor_log2(lower), 1
        congruence = phase_congruence(int(nn[0]), int(aa[0]), offset)
        if restricted:
            if congruence is None:
                continue
            residue, step = congruence
            exponent = residue + step * ((exponent - residue) // step)
        for e in (exponent, exponent + step):
            carries = [(x - Q(2)**e * a) / offset for x, a in zip(nn, aa)]
            bound = max(map(abs, carries))
            dyadic = all(x.denominator & (x.denominator - 1) == 0 for x in carries)
            require(not restricted or dyadic, 'offset congruence not sufficient')
            certificate = dict(radius=str(bound), rotation=rotation, exponent=e,
                               carries=list(map(str, carries)), dyadic=dyadic,
                               phase_congruence=congruence)
            if best is None or bound < best[0]:
                best = bound, certificate
    return best[1] if best else None
