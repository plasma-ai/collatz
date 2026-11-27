"""Check AREA on the retained finite set of 45,537 ordinary positive sources.

Every integer stays fixed while its actual orbit is followed. Verdicts use
integer comparisons and certified rational logarithm bounds. The source
list is a finite exploratory sample, not an exhaustive source interval.
"""

from fractions import Fraction as F
from pathlib import Path

from .checks import need


def log_interval(q, n=40):
    z = F(q - 1, q + 1)
    lo = 2 * sum((z ** (2 * k + 1) / (2 * k + 1) for k in range(n)), F(0))
    remainder = 2 * z ** (2 * n + 1) / ((2 * n + 1) * (1 - z * z))
    return lo, lo + remainder


def run():
    path = Path(__file__).resolve().parents[1] / 'assets' / 'structured_sources.txt'
    sources = [int(line) for line in path.read_text().splitlines()]
    need(
        len(sources) == 45537 and sources == sorted(set(sources)),
        'structured source domain, size and uniqueness',
    )
    need(all(m > 0 for m in sources), 'positive ordinary source inputs')
    need(
        {27, 31, 319804831, 479707247, 394393759, 1008932249296231} <= set(sources),
        'calibration sources retained',
    )
    log2_lo, log3_hi = 693147180559, 1098612288669
    need(F(log2_lo, 10**12) < log_interval(2)[0], 'strict log2 lower enclosure')
    need(F(log3_hi, 10**12) > log_interval(3)[1], 'strict log3 upper enclosure')
    eligible = fallbacks = 0
    max_sigma = (0, 0)
    for m in sources:
        x, odd, sum_odd, p = m, 0, 0, 1
        bit_lower = (m + 1).bit_length() - 1
        for u in range(5000):
            if p < 2**u:
                max_sigma = max(max_sigma, (u, m))
                break
            sum_odd += odd
            h = u + 1
            tri = h * (h - 1) // 2
            eligible += 1
            sufficient = sum_odd * log3_hi <= (tri + h * bit_lower) * log2_lo
            if not sufficient:
                fallbacks += 1
                need(
                    3**sum_odd <= 2**tri * (m + 1) ** h,
                    ('structured AREA exact integer comparison', m, h),
                )
            if x & 1:
                odd += 1
                p *= 3
                x = (3 * x + 1) // 2
            else:
                x //= 2
        else:
            need(False, ('source did not reach a coefficient dip before cap', m))
    need(eligible == 5382361, 'complete declared structured prefix count')
    need(
        fallbacks == 0, 'all structured inequalities have the rational-log certificate'
    )
    need(max_sigma == (886, 1008932249296231), 'structured maximum stopping time')
    print(
        f'Structured AREA: {len(sources)} sources, {eligible} prefixes; '
        f'{fallbacks} integer fallbacks; max sigma {max_sigma}.'
    )
