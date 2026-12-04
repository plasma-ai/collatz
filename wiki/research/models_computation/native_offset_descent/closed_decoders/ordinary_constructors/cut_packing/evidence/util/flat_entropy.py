"""Exact author certificate; domain and proof bridge are on the owning pages."""

from .checks import require
from fractions import Fraction as F
import json
from pathlib import Path


def ln_bounds(x, terms=90):
    t = (F(x) - 1) / (F(x) + 1)
    require(0 <= t < 1, 'flat_entropy: 0 <= t < 1')
    low = sum((2 * t ** (2 * k + 1) / F(2 * k + 1) for k in range(terms)), F(0))
    err = 2 * t ** (2 * terms + 1) / ((2 * terms + 1) * (1 - t * t))
    return (low, low + err)


def run():
    require(2**19 * 11**22 > 20**22, 'flat_entropy: 2 ** 19 * 11 ** 22 > 20 ** 22')
    require(2**27 * 3**22 > 7**22, 'flat_entropy: 2 ** 27 * 3 ** 22 > 7 ** 22')
    require(F(11, 20) + F(3, 7) < 1, 'flat_entropy: F(11, 20) + F(3, 7) < 1')
    require(
        13**10 * 5**10 * 2**193 < 3**160,
        'flat_entropy: 13 ** 10 * 5 ** 10 * 2 ** 193 < 3 ** 160',
    )
    require(
        15**10 * 79335**77 > 17**220 * 2**390,
        'flat_entropy: 15 ** 10 * 79335 ** 77 > 17 ** 220 * 2 ** 390',
    )
    z0 = 759037952
    modulus = 2**16 * 3**7 * 13
    require(modulus == 1863254016, 'flat_entropy: modulus == 1863254016')
    require(0 < z0 < modulus, 'flat_entropy: 0 < z0 < modulus')
    require(z0 % 2**16 == 0, 'flat_entropy: z0 % 2 ** 16 == 0')
    require(z0 * 2**11 % 3**7 == 1, 'flat_entropy: z0 * 2 ** 11 % 3 ** 7 == 1')
    require(z0 % 13 == 10, 'flat_entropy: z0 % 13 == 10')
    spread = 512
    m = F(93312, 13) * F(243, 256) ** 2 * z0 / spread + F(319, 13)
    require(m > 9 * 10**9, 'flat_entropy: m > 9 * 10 ** 9')
    l2, u2 = ln_bounds(2)
    l3, u3 = ln_bounds(3)
    dlo, dhi = (l3 / u2, u3 / l2)
    err = 1 / (3 * m * l2)
    minimum = None
    for n in range(1, 79335):
        elo = (n * dlo).numerator // (n * dlo).denominator
        ehi = (n * dhi).numerator // (n * dhi).denominator
        require(elo == ehi, 'flat_entropy: elo == ehi')
        e = elo + 1
        gap = F(e, n) - dhi
        require(gap > err, 'flat_entropy: gap > err')
        if minimum is None or gap < minimum[0]:
            minimum = (gap, n, e)
    leaf = [1]
    for t in range(1, 301):
        leaf.append(leaf[max(0, t - 19)] + leaf[max(0, t - 27)])
        require(
            leaf[t] ** 22 <= 2 ** (t + 26),
            'flat_entropy: leaf[t] ** 22 <= 2 ** (t + 26)',
        )
    out = dict(
        standing='author check; no independent verification',
        normalized_peak_floor=z0,
        minimum_odd_lower_bound=str(m),
        normalized_spread_cap=spread,
        period_cap=79335,
        finite_cases=79334,
        closest_upper_type=dict(n=minimum[1], E=minimum[2]),
        closest_gap_lower=float(minimum[0]),
        allowed_gap_upper=float(err),
        entropy_exponent='1/22',
        precision_cases=300,
    )
    print(json.dumps(out, indent=2))
