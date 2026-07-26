#!/usr/bin/env python3
"""Evidence for L189 (Regime-I theorem, window discrepancy).

What this checks
----------------
The theorem quantifies over divergent orbits, whose existence is the
open question, so the headline (1)/(3) rest on cited ingredients and
are not directly machine-checkable; what IS checkable, exactly, is
every identity, certificate, and constant the proof composes, plus
the prefix-scoped form (2b) on real orbit data:

1. The L92 identities (i)/(i') at every prefix of the Syracuse
   orbits of 27 (41 blocks) and 703 (62 blocks) down to first
   arrival at 1, with pairwise-distinctness of the prefix values
   asserted.
2. The corridor (2) in its integer certificate form at every such
   prefix -- exactly the machine-testable prefix-scoped remark (2b):
   (num(B_p) * 4947 * x_0)^6 > p^5 * (1000 * den(B_p))^6.
3. The p* certificate chain: the exact rational certificate
   e^(1/2) < 1649/1000 (series partial sum 1957/720 + geometric
   tail 1/4410 = 31967/11760 < (1649/1000)^2), then for (x_0, W) in
   {(1,0), (1,1), (27,2), (703,3)} the minimality of
   p*(x_0, W) (= 7, 59, 26207, 11243492) against the integer
   comparison p^5 1000^6 > (4947 x_0 6^W)^6, and the assembled
   contradiction inequality at p = p*:
   (1 + p 6^(-W)/(3 x_0))^6 > (1649/1000)^6 * p, exact Fractions.
4. The synthetic marginal-band control (x_0 = 1, W = 1): a greedy
   valuation word held level-1 marginal for 300 blocks; the
   word-level linear floor sum_{j<p} R_j^(-1) >= p 6^(-W) at every
   prefix; the exact packing product Q_p; the first crossing
   p_cross = 22 where the forced linear floor exceeds Q_p (so the
   word admits NO realization by pairwise-distinct odd positive
   integers past p_cross); and p_cross <= p* = 59.
5. Sign controls: (a) the 3x-1 Syracuse cycles {1}, {5, 7},
   {17, ..., 91} have periods 1, 2, 7 (repeated values: they exit
   the theorem via the distinctness hypothesis), the map-generic
   identity holds with b = -1 (additive channel pointing DOWN), and
   the per-period products are 2/3, 8/9, 2048/2187 < 1 (no linear
   floor forms); (b) the 5x+1 orbit of 7 satisfies the a = 5
   identity and its ratios R_j = 5^j/2^(e_j) cross 6, 6^2, 6^3, 6^4
   at j = 4, 7, 9, 14 -- the conclusion shape, nothing
   over-excluded.
6. Packing-cap transcription on a range:
   Q_p^6 <= (1649/1000)^6 * p for 1 <= p <= 2000 (the general cap
   is the cited L63(ii); this certifies the transcription used
   here on the tested range).

(The instrument surface extracted from part (2) -- the demand
table, cadence constants, and worked kill shapes -- is checked by
the machine leg of its own claim, L192.)

Exact integer/Fraction arithmetic only; no floats. Deterministic.
Exit 0 iff all checks pass.

Runtime: ~0.1 s (--quick: packing-cap range 300, band control 120
blocks), ~0.3 s (default = full: packing-cap range 2000, band
control 300 blocks).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, syr_step

E_UPPER = Fraction(31967, 11760)     # certified upper bound for e
E_HALF_CERT = Fraction(1649, 1000)   # certified upper bound for e^(1/2)


def syr_orbit(x0, *, m=3, b=1, max_blocks=10_000, stop=1):
    """Block orbit of the (m, b) Syracuse map from odd x0: returns
    (values, valuations); stops after recording the value `stop` or
    at max_blocks."""
    xs, vs = [x0], []
    x = x0
    for _ in range(max_blocks):
        x, v = syr_step(x, m=m, b=b)
        xs.append(x)
        vs.append(v)
        if x == stop:
            break
    return xs, vs


def prefix_ratios(vs, a):
    """R_j = a^j / 2^(e_j) as Fractions for j = 0..len(vs)."""
    rs, e = [Fraction(1)], 0
    for j, v in enumerate(vs):
        e += v
        rs.append(Fraction(a ** (j + 1), 2 ** e))
    return rs


def iroot(n, k):
    """floor(n^(1/k)) for integers n >= 0, k >= 1 (Newton, exact)."""
    if n < 2:
        return n
    x = 1 << (-(-n.bit_length() // k))  # >= true root
    while True:
        y = ((k - 1) * x + n // x ** (k - 1)) // k
        if y >= x:
            return x
        x = y


def p_star(x0, w):
    """Least integer p >= 1 with p^5 * 1000^6 > (4947 x0 6^w)^6."""
    target = (4947 * x0 * 6 ** w) ** 6
    p = max(1, iroot(target // 1000 ** 6, 5))
    while p ** 5 * 1000 ** 6 <= target:
        p += 1
    return p


def check_identities_and_corridor(checker, x0):
    """Legs 1-2 on the full ride of x0: the L92 identities and the
    corridor's integer certificate at every prefix."""
    xs, vs = syr_orbit(x0)
    n = len(vs)
    checker.check(f'orbit of {x0} reaches 1', xs[-1] == 1,
                  f'{n} Syracuse blocks')
    checker.check(f'values on the {x0} prefix pairwise distinct',
                  len(set(xs)) == len(xs))
    rs = prefix_ratios(vs, 3)
    s, prod_p, e = Fraction(0), Fraction(1), 0
    ok_i = ok_ip = ok_c = True
    big = rs[0]
    for p in range(1, n + 1):
        s += 1 / rs[p - 1]
        prod_p *= 1 + Fraction(1, 3 * xs[p - 1])
        e += vs[p - 1]
        y_p = Fraction(xs[p] * 2 ** e, 3 ** p)
        ok_i = ok_i and y_p == x0 + Fraction(1, 3) * s
        ok_ip = ok_ip and 2 ** e * xs[p] == 3 ** p * x0 * prod_p
        ok_ip = ok_ip and y_p == x0 * prod_p
        big = max(big, rs[p - 1])
        lhs = (big.numerator * 4947 * x0) ** 6
        rhs = p ** 5 * (1000 * big.denominator) ** 6
        ok_c = ok_c and lhs > rhs
    checker.check(f'(i) additive identity at every prefix of {x0}', ok_i)
    checker.check(f"(i') product identity at every prefix of {x0}", ok_ip)
    checker.check(f'corridor certificate (2b form) at every prefix of '
                  f'{x0}', ok_c, f'max R_j = {max(rs[:n])} over {n} blocks')
    return xs, vs, rs


def check_e_certificate(checker):
    """Leg 3a: the exact e^(1/2) < 1649/1000 chain."""
    s6 = sum(Fraction(1, f) for f in (1, 1, 2, 6, 24, 120, 720))
    checker.check('e-series partial sum S6 = 1957/720',
                  s6 == Fraction(1957, 720))
    t6 = Fraction(1, 5040) * Fraction(8, 7)
    checker.check('geometric tail bound (1/5040)(8/7) = 1/4410',
                  t6 == Fraction(1, 4410))
    checker.check('e upper bound assembles to 31967/11760',
                  s6 + t6 == E_UPPER)
    checker.check('(1649/1000)^2 > e upper bound (so e^(1/2) < '
                  '1649/1000)', E_HALF_CERT ** 2 > E_UPPER,
                  '2719201/1000000 vs 31967/11760')


def check_p_star_certificates(checker):
    """Leg 3b: p* minimality and the assembled contradiction."""
    for (x0, w), expected in (((1, 0), 7), ((1, 1), 59),
                              ((27, 2), 26207), ((703, 3), 11_243_492)):
        ps = p_star(x0, w)
        target = (4947 * x0 * 6 ** w) ** 6
        checker.check(
            f'p* minimality for (x_0, W) = ({x0}, {w})',
            ps == expected and ps ** 5 * 1000 ** 6 > target
            and (ps == 1 or (ps - 1) ** 5 * 1000 ** 6 <= target),
            f'p* = {ps}')
        lin = 1 + Fraction(ps, 6 ** w) / (3 * x0)
        checker.check(
            f'contradiction inequality at p* for ({x0}, {w})',
            lin ** 6 > E_HALF_CERT ** 6 * ps)


def check_band_control(checker, blocks):
    """Leg 4: the synthetic level-1 marginal-band control at
    (x_0, W) = (1, 1)."""
    band_lo, band_hi = Fraction(1, 6), Fraction(6)
    rs = [Fraction(1)]
    for _ in range(blocks):
        v = 1 if rs[-1] <= 1 else 2  # greedy: x3/2 below 1, x3/4 above
        rs.append(rs[-1] * Fraction(3, 2 ** v))
    checker.check(f'control word stays level-1 marginal ({blocks} '
                  'blocks)', all(band_lo <= r <= band_hi for r in rs))
    s, ok_floor = Fraction(0), True
    for p in range(1, blocks + 1):
        s += 1 / rs[p - 1]
        ok_floor = ok_floor and s >= Fraction(p, 6)
    checker.check('word-level linear floor at every control prefix',
                  ok_floor)
    q, p_cross = Fraction(1), None
    for p in range(1, blocks + 1):
        q *= 1 + Fraction(1, 3 * (2 * p - 1))
        if p_cross is None and 1 + Fraction(p, 6) / 3 > q:
            p_cross = p
    checker.check('control: forced linear floor crosses the exact '
                  'packing product at p_cross = 22',
                  p_cross == 22, f'p_cross = {p_cross}')
    checker.check('control: p_cross <= p*(1, 1) = 59 (the certificate '
                  'upper-bounds the true crossing)',
                  p_cross is not None and p_cross <= p_star(1, 1))


def check_sign_controls(checker):
    """Leg 5: the 3x-1 cycles and the 5x+1 blowup."""
    for x0, period in ((1, 1), (5, 2), (17, 7)):
        xs, vs = [x0], []
        x = x0
        for _ in range(3 * period):
            x, v = syr_step(x, b=-1)
            xs.append(x)
            vs.append(v)
        checker.check(f'3x-1 orbit of {x0} is a cycle of period '
                      f'{period}', xs[period] == x0 and xs[2 * period] == x0)
        rs = prefix_ratios(vs, 3)
        s, e, ok_id = Fraction(0), 0, True
        for p in range(1, len(vs) + 1):
            s += 1 / rs[p - 1]
            e += vs[p - 1]
            ok_id = ok_id and (Fraction(xs[p] * 2 ** e, 3 ** p)
                               == x0 - Fraction(1, 3) * s)
        checker.check(f'map-generic identity (b = -1) on the {x0}-cycle '
                      '(additive channel points DOWN)', ok_id)
        prod = Fraction(1)
        for xv in xs[:period]:
            prod *= 1 - Fraction(1, 3 * xv)
        checker.check(f'3x-1 per-period product < 1 on the {x0}-cycle '
                      '(no linear floor forms)', prod < 1,
                      f'product = {prod}')
    xs5, vs5 = syr_orbit(7, m=5, max_blocks=300, stop=0)
    rs5 = prefix_ratios(vs5, 5)
    s, e, ok_id5 = Fraction(0), 0, True
    for p in range(1, len(vs5) + 1):
        s += 1 / rs5[p - 1]
        e += vs5[p - 1]
        ok_id5 = ok_id5 and (Fraction(xs5[p] * 2 ** e, 5 ** p)
                             == 7 + Fraction(1, 5) * s)
    checker.check('map-generic identity (a = 5) on the 5x+1 orbit of 7',
                  ok_id5)
    crossings = {}
    for k in (1, 2, 3, 4):
        for j, r in enumerate(rs5):
            if r > 6 ** k:
                crossings[k] = j
                break
    checker.check('5x+1 control: R_j crosses 6, 6^2, 6^3, 6^4 at '
                  'j = 4, 7, 9, 14 (conclusion shape; nothing '
                  'over-excluded)',
                  crossings == {1: 4, 2: 7, 3: 9, 4: 14},
                  str(crossings))


def check_packing_range(checker, p_max):
    """Leg 6: Q_p^6 <= (1649/1000)^6 p on 1 <= p <= p_max."""
    q, cap6, ok = Fraction(1), E_HALF_CERT ** 6, True
    for p in range(1, p_max + 1):
        q *= 1 + Fraction(1, 3 * (2 * p - 1))
        ok = ok and q ** 6 <= cap6 * p
    checker.check(f'packing-cap transcription Q_p^6 <= (1649/1000)^6 p '
                  f'for 1 <= p <= {p_max}', ok)


def main():
    arguments = evidence_parser(
        'Verify the machine-checkable legs of L189: the L92 identity '
        'replays, the corridor certificates, the e^(1/2) and p* '
        'certificate chains, the marginal-band control, the sign '
        'controls, and the packing-cap transcription '
        'range.').parse_args()
    quick = arguments.quick
    checker = Checker()
    check_identities_and_corridor(checker, 27)
    check_identities_and_corridor(checker, 703)
    check_e_certificate(checker)
    check_p_star_certificates(checker)
    check_band_control(checker, 120 if quick else 300)
    check_sign_controls(checker)
    check_packing_range(checker, 300 if quick else 2000)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
