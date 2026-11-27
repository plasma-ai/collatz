"""Exact author evidence for L1057's unrestricted weighted-pair counterexample.

Checks the input word, finite remainders, modular exponent reductions,
certified real logarithm reduction, and sign/multiplier controls. Integers and
rational intervals only. Published Bugeaud--Laurent Theorem 3 and Matveev
Corollary 2.3 supply the infinite bounds derived in the refutation; this program
does not verify their source proofs. Default coverage is full, with no quick
mode. Expected runtime: about thirty seconds, depending on the host.
From the repository root:
uv run --no-sync python wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/main.py
"""

import itertools
import json
from fractions import Fraction
from pathlib import Path

from math import gcd

from tools import Checker, evidence_parser

checker = Checker(quiet=True)

ROOT = Path(__file__).parent
PREC = 10**100
TERMS = 128
AXIS_CAP = 10**12
MIXED_CAP = 10**20


def require(ok, message):
    if not checker.check(message, bool(ok)):
        raise ValueError(message)


def rotations(w, multiplier=3, offset=1):
    rho, power = 0, 1
    for e in w:
        rho = multiplier * rho + offset * power
        power <<= e
    delta = power - multiplier ** len(w)
    rs = [rho]
    for e in w[:-1]:
        nxt = multiplier * rs[-1] + offset * delta
        if nxt % (2**e):
            raise ValueError('inexact rotation')
        rs.append(nxt // (2**e))
    return rs, delta


def strip(n, primes=(2, 3)):
    n = abs(n)
    for p in primes:
        while n and n % p == 0:
            n //= p
    return n


def closest_scaled(rs, c, d):
    i = j = 0
    best = where = None
    while i < len(rs) and j < len(rs):
        n = c * rs[i][0] - d * rs[j][0]
        if n and (best is None or abs(n) < best):
            best, where = abs(n), (rs[i][1], rs[j][1])
        if n <= 0:
            i += 1
        else:
            j += 1
    return best, where


def finite_remainder(rs, delta):
    best = min(strip(a - b) for a, b in itertools.combinations(rs, 2))
    require(best >= delta, 'all unweighted pairs fail')
    require(
        min(strip(a + b) for a, b in itertools.combinations_with_replacement(rs, 2))
        >= delta,
        'all unweighted positive sums fail',
    )
    for prime, bound in ((2, 128), (3, 64)):
        power = 1
        best = None
        for _ in range(bound):
            power *= prime
            scaled = [power * r for r in rs]
            for r in rs:
                for s in scaled:
                    for sign in (1, -1):
                        value = strip(r - sign * s)
                        if best is None or value < best:
                            best = value
        require(best >= delta, f'pure-{prime} finite remainder fails')
    sr = sorted((r, i) for i, r in enumerate(rs))
    for a in range(1, 21):
        for b in range(1, 14):
            n, _ = closest_scaled(sr, 1, 2**a * 3**b)
            require(n is not None and n >= delta, 'same-sign mixed remainder fails')
    require(all(strip(r + delta) >= delta for r in rs), 'anchor minus one also fails')
    print('Finite pair, axis and same-sign mixed remainders: no certificate')


def controls():
    cases = [
        (3, 1, [1], -1),
        (3, 1, [1, 2], -5),
        (3, 1, [1, 1, 1, 2, 1, 1, 4], -17),
        (3, -1, [1, 2], 5),
        (3, -1, [1, 1, 1, 2, 1, 1, 4], 17),
        (5, 1, [1, 1, 5], 13),
        (5, 1, [1, 3, 3], 17),
        (3, 1, [2], 1),
    ]
    for multiplier, offset, w, start in cases:
        rs, d = rotations(w, multiplier, offset)
        require(Fraction(rs[0], d) == start, 'control starting value')
        require(all(r % d == 0 for r in rs), 'control integrality')
        found = False
        for r, s in itertools.product(rs, repeat=2):
            for a, b, sign in itertools.product(range(-5, 6), range(-5, 6), (1, -1)):
                n = (
                    2 ** max(-a, 0) * multiplier ** max(-b, 0) * r
                    - sign * 2 ** max(a, 0) * multiplier ** max(b, 0) * s
                )
                if n and strip(n, (2, multiplier)) < abs(d):
                    found = True
        require(not found, 'integer controls have no weighted certificate')
    rs, d = rotations([2, 1, 2])
    require(rs == [29, 23, 37] and d == 5, 'positive detector control')
    require(strip(rs[2] - rs[0]) < d, 'detector finds a genuine rational certificate')
    small_sums = [
        strip(sum(values))
        for values in itertools.combinations_with_replacement((19, 31, 49), 4)
    ]
    require(
        small_sums == [19, 11, 53, 25, 59, 17, 7, 65, 37, 83, 31, 71, 5, 89, 49],
        'one-block four-sum obstruction',
    )
    print('All sign/multiplier controls and positive detector control pass')


def atanh_log(u, v):
    """Integer enclosure, in units 1/PREC, of 2*atanh(u/v), 0<=u/v<=1/3."""
    require(0 <= 3 * u <= v, 'atanh domain')
    require(3 ** (2 * TERMS + 1) > 3 * PREC, 'atanh tail below 1/PREC')
    up, vp = u, v
    s = 0
    for j in range(TERMS):
        s += (2 * PREC * up) // ((2 * j + 1) * vp)
        up *= u * u
        vp *= v * v
    return s, s + TERMS + 1


LN2 = atanh_log(1, 3)


def ln(n):
    require(n > 0, 'positive logarithm input')
    k = n.bit_length() - 1
    lo, hi = atanh_log(n - 2**k, n + 2**k)
    return lo + k * LN2[0], hi + k * LN2[1]


def log2(n):
    lo, hi = ln(n)
    return Fraction(lo, LN2[1]), Fraction(hi, LN2[0])


def dlog_two_three_power(r, exponent):
    modulus, order = 3, 2
    result = 0 if r % 3 == 1 else 1
    for _ in range(1, exponent):
        modulus *= 3
        solutions = [
            result + j * order
            for j in range(3)
            if pow(2, result + j * order, modulus) == r % modulus
        ]
        require(len(solutions) == 1, 'unique base-2 lifting digit')
        result = solutions[0]
        order *= 3
    require(pow(2, result, modulus) == r % modulus, 'base-2 modular identity')
    return result


def dlog_three_two_power(r, exponent):
    sign = 1 if r % 8 in (1, 3) else -1
    target = sign * r
    modulus, order = 8, 2
    result = 0 if target % 8 == 1 else 1
    for _ in range(3, exponent):
        modulus *= 2
        solutions = [
            result + j * order
            for j in range(2)
            if pow(3, result + j * order, modulus) == target % modulus
        ]
        require(len(solutions) == 1, 'unique base-3 lifting digit')
        result = solutions[0]
        order *= 2
    require(pow(3, result, modulus) == target % modulus, 'base-3 modular identity')
    return sign, result


def axis_tails(rs):
    # The theorem specialization gives all possible exponents < AXIS_CAP.
    # At a>=129, a certificate would have v_3(N)>=80.
    # At b>=65, a certificate would have v_2(N)>=96.
    require(3**79 < 2**128, 'pure-2 necessary valuation 80')
    require(2**95 < 3**64, 'pure-3 necessary valuation 96')
    order3, order2 = 2 * 3**79, 2**94
    require(order3 > AXIS_CAP and order2 > AXIS_CAP, 'modular periods exceed cutoff')
    logs3 = [dlog_two_three_power(r, 80) for r in rs]
    logs2 = [dlog_three_two_power(r, 96) for r in rs]
    min2 = order3
    min3 = order2
    for i, j, sign in itertools.product(range(len(rs)), range(len(rs)), (1, -1)):
        residue = (logs3[i] - logs3[j] + (0 if sign == 1 else order3 // 2)) % order3
        if residue:
            min2 = min(min2, residue)
        require(not 129 <= residue < AXIS_CAP, 'no pure-2 tail residue')
        if logs2[i][0] != sign * logs2[j][0]:
            continue
        residue = (logs2[i][1] - logs2[j][1]) % order2
        if residue:
            min3 = min(min3, residue)
        require(not 65 <= residue < AXIS_CAP, 'no pure-3 tail residue')
    print(
        'axis tails: all positive exponents above (128,64) and below',
        AXIS_CAP,
        'excluded',
    )
    print('least positive modular residues: pure 2', min2, 'pure 3', min3)
    require(
        min2 == 288423570416381963281802156098013 and min3 == 838166930808399798254387,
        'displayed least positive modular residues',
    )
    return dict(pure2_least_residue=min2, pure3_least_residue=min3)


def integer_distance_lower(lo, hi):
    """Lower bound for distance of any real in [lo,hi] to the integers."""
    require(lo <= hi, 'ordered interval')
    floorlo = lo.numerator // lo.denominator
    if hi >= floorlo + 1 or lo == floorlo:
        return Fraction(0)
    return min(lo - floorlo, floorlo + 1 - hi)


def convergents(x):
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    n, d = x.numerator, x.denominator
    while d:
        a, n, d = n // d, d, n % d
        p, q = a * pm1 + pm2, a * qm1 + qm2
        yield p, q
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q


def archimedean_tail(rs):
    theta = log2(3)
    logrs = [log2(r) for r in rs]
    for p, q in convergents((theta[0] + theta[1]) / 2):
        if q < 10**27:
            continue
        delta = max(abs(q * theta[0] - p), abs(q * theta[1] - p))
        eta = Fraction(1)
        worst = None
        for i, j in itertools.combinations(range(len(rs)), 2):
            mu_lo = logrs[i][0] - logrs[j][1]
            mu_hi = logrs[i][1] - logrs[j][0]
            lower = integer_distance_lower(q * mu_lo, q * mu_hi) - MIXED_CAP * delta
            if lower < eta:
                eta, worst = lower, (i, j)
        if eta <= 0:
            print('reduction denominator rejected', q, 'nonpositive gap')
            continue
        require(
            p == 3864812267597295609689840565 and q == 2438425051595107335801557824,
            'displayed reduction integers',
        )
        require(
            eta > Fraction(2727257, 100000000000), 'displayed uniform reduction margin'
        )
        j = 0
        while 3**j * eta <= 3 * q:
            j += 1
        print('Archimedean reduction p,q:', p, q)
        print(
            'positive uniform eta; conservative rational lower bound:',
            Fraction(eta.numerator * 10**12 // eta.denominator, 10**12),
            'worst pair',
            worst,
        )
        print('every opposite-sign mixed certificate has exponent t <', j)
        return j, dict(
            p=p,
            q=q,
            eta_numerator=eta.numerator,
            eta_denominator=eta.denominator,
            worst=worst,
            cutoff=j,
        )
    raise ValueError('no successful reduction denominator')


def mixed_remainder(rs, delta, jmax):
    sr = sorted((r, i) for i, r in enumerate(rs))
    best = None
    bestwhere = None
    for t in range(1, jmax):
        for a in range(1, 2 * t + 22):
            n, where = closest_scaled(sr, 3**t, 2**a)
            require(
                n is not None and n >= delta,
                'mixed finite remainder has no certificate',
            )
            if best is None or n < best:
                best, bestwhere = n, (*where, a, -t)
    print(
        'opposite-sign mixed remainder: no certificates; minimum ratio',
        Fraction(best, delta),
        bestwhere,
    )


def main():
    evidence_parser(__doc__.splitlines()[0], quick=False).parse_args()
    w = json.loads((ROOT / 'assets/word.json').read_text())
    require(
        len(w) == 306
        and sum(w) == 485
        and all(isinstance(e, int) and e >= 1 for e in w),
        'word domain',
    )
    require(gcd(len(w), sum(w)) == 1, 'primitive by coprime totals')
    require(sum(e >= 2 for e in w) == 110, 'block count')
    rs, d = rotations(w)
    require(
        0 < d < 3 ** len(w) and gcd(rs[0], d) == 1,
        'positive first cell and reduced conductor',
    )
    require(min(rs) > d, 'all orbit values exceed 1')
    require(max(rs) < 2**20 * min(rs), 'spread bound')
    require(max(rs) < 2**512, 'coefficient height bound')
    require(min(rs) > 3390 * d and max(rs) < 2643190000 * d, 'descriptive orbit bounds')
    require(len(set(rs)) == len(rs), 'distinct points')
    require(all(r % 2 and r % 3 for r in rs), '2- and 3-adic units')
    require(3 * LN2[0] > 2 * PREC, 'ln2 > 2/3')
    require(ln(3)[0] > PREC, 'ln3 >1')
    require(5 * ln(3)[1] < 6 * PREC, 'ln3 < 6/5')
    require(ln(AXIS_CAP)[1] < 28 * PREC, 'ln axis cutoff <28')
    require((AXIS_CAP - 1) > 2 * 300000 * 40**2, 'Bugeaud--Laurent cutoff comparison')
    require(2**38 * 1024 < 10**15, 'Matveev coefficient bound')
    require(ln(2 * MIXED_CAP + 21)[1] < 62 * PREC, 'ln mixed cutoff bound')
    require(MIXED_CAP - 1 > 10**15 * 63, 'Matveev cutoff comparison')
    finite_remainder(rs, d)
    axis_tails(rs)
    j, _ = archimedean_tail(rs)
    require(j == 68, 'displayed mixed exponent cutoff')
    mixed_remainder(rs, d, j)
    require(3 * rs[169] - 2 * rs[170] == -d, 'exact norm-one boundary')
    positive_four = 2 * rs[170] + rs[167] + rs[189]
    require(
        positive_four % 34992 == 0 and 0 < positive_four < 34992 * d,
        'positive four-term certificate lies outside the refuted family',
    )
    controls()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
