"""Check the chain counts and entropy inequalities for L14359.

Run from the repository root with
uv run --no-sync python wiki/theory/g0_cycles/L14359_stationary_gaps_after_adjacent_swaps/evidence/main.py

Both modes check both sets of weights and all chains of lengths two and
three, using exact integers and fractions. Allow about a second with the
standard library and the repository checker. No nontrivial cycle, imported
bound, pair identification or entropy argument is tested.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product

from tools import Checker, evidence_parser

N_MIN = 50_000_000
DELTA = F(3, 10**7)


def ln_bounds(x):
    """Use the first 16 odd powers and a geometric tail on [1,2]."""
    if not 1 <= x <= 2:
        raise ValueError('Argument outside [1,2]')
    y = (x - 1) / (x + 1)
    lo = sum(2 * y**j / j for j in range(1, 32, 2))
    return lo, lo + 2 * y**33 / (33 * (1 - y**2))


LN2_LO, LN2_HI = ln_bounds(F(2))


def logs(x):
    """Enclose a binary logarithm of a positive rational."""
    if x <= 0:
        raise ValueError('Expected a positive rational')
    shift = 0
    x = F(x)
    while x < 1:
        x *= 2
        shift -= 1
    while x >= 2:
        x /= 2
        shift += 1
    lo, hi = ln_bounds(x)
    return shift + lo / LN2_HI, shift + hi / LN2_LO


def combination(*terms):
    """Bound a linear combination, allowing coefficients of either sign."""
    low = high = 0
    for coeff, (left, right) in terms:
        low += min(coeff * left, coeff * right)
        high += max(coeff * left, coeff * right)
    return low, high


def magnitude(bounds):
    return max(map(abs, bounds))


def chains(length):
    """Map each ordered record to its minimum total number of stays."""
    words = {
        word: word.count(0)
        for word in product((-1, 0, 1), repeat=length)
        if (1, -1) not in zip(word, word[1:])
    }
    minima = {}
    for one, two in product(words, repeat=2):
        record = tuple((x, y) if x != y else None for x, y in zip(one, two, strict=True))
        total = words[one] + words[two]
        minima[record] = min(minima.get(record, total), total)
    return words, minima


def weights(table, u, z, w, v):
    """Sum pattern and record weights over the two different alphabets."""
    words, minima = table
    p = sum(u**stays for stays in words.values())
    q = 0
    for record, minimum in minima.items():
        unequal = [pair for pair in record if pair is not None]
        mixed = sum(0 in pair for pair in unequal)
        q += z**minimum * w**mixed * v**(len(unequal) - mixed)
    return p, q


def check_row(chk, tables, name, parameters, targets):
    """Check exact weight sums, tangent bounds, rates and error allowances."""
    s, r, u, z, w, v = map(F, parameters)
    q2, q3, slope_min, slope_max, bound_a, bound_d = map(F, targets)
    (p, q), (pp, qq) = [weights(table, u, z, w, v) for table in tables]
    chk.check(f'{name} record sums', (q, qq) == (q2, q3))
    chk.check(f'{name} concavity and signs', 0 < z <= 1 and 0 < w**4 < v <= 1)
    lz, lw, lv = map(logs, (z, w, v))
    value = combination(
        (-2 * s, lz), (-2 * s * (1 - s), lw), (-(1 - s)**2 / 2, lv)
    )
    slope = combination(
        (-2, lz), (-2 * (1 - 2 * s), lw), (1 - s, lv)
    )
    chk.check(f'{name} tangent slope', slope_min < slope[0] <= slope[1] < slope_max)
    offset = combination((1, value), (-s, slope))
    theta_lo, theta_hi = logs(3)
    a_hi, b_hi = 7 * theta_hi - 11, 8 - 5 * theta_lo
    lam_lo, lam_hi = 2 - theta_hi, 2 - theta_lo
    lp, lpp, lq, lqq = (logs(x)[1] for x in (p, pp, q, qq))
    lu = logs(u)
    penalty = max(-s * lam * lu[0] for lam in (lam_lo, lam_hi))
    rate_a = r * (a_hi * lp + b_hi * lpp + penalty)
    rate_d = (1 - r) * (a_hi * lq + b_hi * lqq + lam_hi * value[1])
    chk.check(f'{name} pattern rate', rate_a < bound_a)
    chk.check(f'{name} entropy rate', rate_d < bound_d)
    chk.check(f'{name} pattern error', 130 * (lp + lpp) + 97 * magnitude(lu) < 6000)
    error = 130 * (lq + lqq) + 650 * magnitude(offset) + 97 * magnitude(slope)
    chk.check(f'{name} entropy error', error < 6000)
    chk.check(
        f'{name} rate including errors',
        max(bound_a, bound_d) + F(6000, N_MIN) < F('.30658'),
    )


def main() -> int:
    """Check the numerical margins and enumerate the two chain lengths."""
    evidence_parser(__doc__).parse_args()
    chk = Checker()
    lo, hi = logs(3)
    chk.check('Log bounds', F('1.58496250') < lo < hi < F('1.58496251') and LN2_LO > F(1, 2))
    chk.check('Correction', 1 / lo < F('.631') and F(25, 3 * 2**25) < DELTA)
    chk.check('Single direction', F(8, 3) / (1 - DELTA) < F('2.68179'))
    chk.check('Two directions', F(32, 9) / (1 - DELTA) < F('3.56'))
    chk.check('Window length', F(31, 6) * 2**24 / hi > N_MIN)
    chk.check('Rate and ceiling loss', 6 * lo / 31 > F('.30676') and 6 * (57 + hi) / 31 < 12)
    chk.check(
        'Selection cost at lower endpoint and derivative',
        23 + 30 * logs(N_MIN + 1)[1] < F('.00006') * N_MIN
        and 30 / (LN2_LO * (N_MIN + 1)) < F('.00006'),
    )
    chk.check('Low sampling fraction', 1 - F(954, 955) > F(1, 1000))
    capacity = F(2, 5) * N_MIN
    chk.check(
        'High sampling fraction',
        1000 * (F('.0004') * capacity - F(1, 10**6)) > F('.296') * capacity + 1,
    )
    tables = [chains(j) for j in (2, 3)]
    for (words, records), counts, size in zip(
        tables, ((3, 4, 1), (4, 10, 6, 1)), (41, 239), strict=True
    ):
        j = len(counts) - 1
        terms = tuple(sum(value == i for value in words.values()) for i in range(j + 1))
        chk.check(f'Length {j} patterns and records', terms == counts and len(records) == size)
    check_row(
        chk, tables, 'Low',
        ('.0955', '.649', '.146', '.52', '.235', '.76'),
        ('7.49632376', '16.783237883648', '4.90', '4.92', '.30634', '.30645'),
    )
    check_row(
        chk, tables, 'High',
        ('.704', '.6405', '4.3', '1', '.21', '.05'),
        ('3.6284', '6.783568', '-3.13', '-3.11', '.30624', '.30625'),
    )
    return chk.finish()


if __name__ == '__main__':
    raise SystemExit(main())
