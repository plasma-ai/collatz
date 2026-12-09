#!/usr/bin/env python3
"""Evidence for L376 (THEOREM NO-U1-RETURN-PW).

What this checks
----------------
1. The continued fraction of L3 = log2(3), certified through index
   530 by dual-bracket agreement on an exact enclosure: max quotient
   through index 217 is 55 (attained at a_14 and a_46); the first
   exceedance is a_218 = 100, then a_230 = 964, a_243 = 88; the 966
   ladder step is scoped by a_330 = 2436, a_528 = 3308; q_217 has
   107 digits and exceeds 10^100.
2. LEMMA PW slot bounds: a_{k+1} + 2 <= 57 on every slot below the
   fence (k <= 216).
3. The fenced measure, exhaustively: 57 q^2 |L3 - p/q| > 1 for every
   1 <= q < q_14 = 10590737 (--quick stops at 3e5, past the binding
   site q_13 = 190537); reports the minimal margin (1.0107 at q_13).
4. kappa = 57 integer-optimality: 56 fails at q_13, and the
   slot-local constants bracket c_13 = 56.394 > c_45 = 55.753 with
   disjoint certified brackets (the two-worst-slots tie-break).
5. The constant 53/100 > log2(1/ln2): 2^53 ln2_lo^100 > 1.
6. Benchmark brackets at N = O = 10^6: clause (a) threshold in
   (46.2259, 46.2261); clause (b) threshold in (294.03, 294.05);
   the minimal-N threshold at O = 10^12 in (86.08, 86.10).
7. The coverage table: largest killed O at floors 2^{20..88} under
   three N scalings, as pure integer power comparisons (boundary
   pass at the table value, fail one above), the E-form gain at 2^71
   (O = 7,006,096,833 at natural E), and the exact E = 1 reach
   floor(2^71 ln2/57) = 28,713,114,150,630,524,990.
8. The reduction-collapse table: N*(r) under clause (a) =
   2941/220/24 and under the depth-law envelope = 21482/1615/174 for
   r = 1/100, 1/10, 2/3, by exact integer power comparison at the
   boundary plus monotonicity spots.
9. LEMMA D end-to-end on real T-orbits: the identity 2^{N'} = 3^O P
   exact in Fractions on harvested u = 1 mantissa-return windows,
   E >= 1, the side law N' > O L3, the smallness bound
   P <= (1 + 1/(X_f+1))^E, and the clause-(a) inequality
   X_f ln2 < 57 O E on every window.
10. Negative control with teeth: a perturbed telescoping product
    must break the identity.

Exact integer/rational arithmetic only; no floats anywhere.
Deterministic. Exit 0 iff all checks pass.

Runtime: ~7 s full (the q < q_14 exhaustive fence sweep dominates),
~0.5 s --quick (fence sweep to 3e5, smaller harvest).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2
from tools.core.exactlog import log2_enclosure, sign_log2_form

arguments = evidence_parser(
    'Verify L376: the fenced PW measure and its CF instantiation, the '
    'NO-U1-RETURN-PW theorem chain, coverage and collapse tables, and '
    'LEMMA D on real orbits.'
).parse_args()
checker = Checker()

FENCE_SWEEP = 3 * 10**5 if arguments.quick else 10590737  # q_14 full
SEED_MAX = 2001 if arguments.quick else 6001
WINDOW_CAP = 200 if arguments.quick else 800


def cf_digits(fr, limit):
    """Continued fraction digits of a positive Fraction (up to limit)."""
    out = []
    num, den = fr.numerator, fr.denominator
    while den and len(out) < limit:
        a, rem = divmod(num, den)
        out.append(a)
        num, den = den, rem
    return out


# 1. certified CF of L3 ---------------------------------------------------
lo3, hi3 = log2_enclosure(3, 2600)
cf_lo = cf_digits(lo3, 560)
cf_hi = cf_digits(hi3, 560)
prefix = 0
while (prefix < min(len(cf_lo), len(cf_hi))
       and cf_lo[prefix] == cf_hi[prefix]):
    prefix += 1
CF = cf_lo[:prefix - 1]  # drop the last agreeing digit (may be truncated)
checker.check(f'CF of L3 certified to index {len(CF) - 1} >= 530 by '
              'dual-bracket agreement', len(CF) - 1 >= 530)

# convergents: CF[0] = a_0 = 1, CF[k] = a_k
P = [0, 1]  # p_{-2}, p_{-1}
Q = [1, 0]
for a in CF:
    P.append(a * P[-1] + P[-2])
    Q.append(a * Q[-1] + Q[-2])
p_k = P[2:]  # p_k[i] = p_i (i = 0 the integer part)
q_k = Q[2:]

max217 = max(CF[1:218])
worst_slots = [j for j in range(1, 218) if CF[j] == max217]
checker.check('max quotient through index 217 is 55, attained exactly at '
              'a_14 and a_46', max217 == 55 and worst_slots == [14, 46])
checker.check('degradation ladder: a_218 = 100, a_230 = 964, a_243 = 88, '
              'a_330 = 2436, a_528 = 3308',
              CF[218] == 100 and CF[230] == 964 and CF[243] == 88
              and CF[330] == 2436 and CF[528] == 3308)
checker.check('q_217 has 107 digits and exceeds 10^100',
              len(str(q_k[217])) == 107 and q_k[217] > 10**100)

# 2. LEMMA PW slot bounds -------------------------------------------------
checker.check('slot bounds: a_{k+1} + 2 <= 57 for every slot k <= 216',
              all(CF[k + 1] + 2 <= 57 for k in range(217)))

# 3. the fenced measure, exhaustively ------------------------------------
S = 260
Llo = (lo3.numerator << S) // lo3.denominator
Lhi = (hi3.numerator << S) // hi3.denominator + 1
HALF = 1 << (S - 1)
ONE = 1 << S
min_num = 57 * ONE  # min of 57 q |q L3 - p|, scaled by 2^S
min_q = 0
fence_ok = True
for q in range(1, FENCE_SWEEP):
    p = (q * Llo + HALF) >> S
    d1 = q * Llo - (p << S)
    d2 = q * Lhi - (p << S)
    if (d1 >= 0) != (d2 >= 0):
        fence_ok = False
        break
    num = 57 * q * min(abs(d1), abs(d2))
    if num <= ONE:
        fence_ok = False
        break
    if num < min_num:
        min_num, min_q = num, q
margin_lo = Fraction(min_num, ONE)
checker.check(f'fenced measure 57 q^2 |L3 - p/q| > 1 exhaustive for '
              f'q < {FENCE_SWEEP} (min margin {float(margin_lo):.4f} at '
              f'q = {min_q}, expected 1.0107 at 190537)',
              fence_ok and min_q == 190537
              and Fraction(10, 10) < margin_lo < Fraction(102, 100))

# 4. kappa optimality and the two-worst-slots tie-break -------------------
def slot_constant(k):
    """Certified bracket of c_k = 1/(q_k^2 |L3 - p_k/q_k|)."""
    q, p = q_k[k], p_k[k]
    d_lo = abs(q * lo3 - p)
    d_hi = abs(q * hi3 - p)
    d_min, d_max = min(d_lo, d_hi), max(d_lo, d_hi)
    return 1 / (q * d_max), 1 / (q * d_min)


c13_lo, c13_hi = slot_constant(13)
c45_lo, c45_hi = slot_constant(45)
fails56 = 56 * q_k[13] * max(abs(q_k[13] * lo3 - p_k[13]),
                             abs(q_k[13] * hi3 - p_k[13])) < 1
checker.check('kappa optimality: 56 fails at q_13 = 190537; '
              'c_13 = 56.394(0.001) > c_45 = 55.753(0.001), brackets '
              'disjoint', q_k[13] == 190537 and fails56
              and Fraction(56393, 1000) < c13_lo
              and c13_hi < Fraction(56395, 1000)
              and Fraction(55752, 1000) < c45_lo
              and c45_hi < Fraction(55754, 1000) and c45_hi < c13_lo)

# 5. the 53/100 constant --------------------------------------------------
ln2_lo = sum(Fraction(1, k * 2**k) for k in range(1, 121))
ln2_hi = ln2_lo + Fraction(1, 121 * 2**120)
checker.check('53/100 > log2(1/ln2): 2^53 ln2_lo^100 > 1',
              2**53 * ln2_lo**100 > 1)

# 6. benchmark brackets ---------------------------------------------------
def log2_br(n):
    return log2_enclosure(n, 200)


l57 = log2_br(57)
l360 = log2_br(360)
lO = log2_br(10**6)
lN2 = log2_br(10**6 + 2)
t_a = (lO[0] + l57[0] + lN2[0] + Fraction(53, 100),
       lO[1] + l57[1] + lN2[1] + Fraction(53, 100))
t_b = (Fraction(133, 10) * lO[0] + l360[0] + lN2[0] + Fraction(53, 100),
       Fraction(133, 10) * lO[1] + l360[1] + lN2[1] + Fraction(53, 100))
lT = log2_br(57 * 10**12 * (10**12 + 3))
t_min = (lT[0] + Fraction(53, 100), lT[1] + Fraction(53, 100))
checker.check('benchmark N = O = 10^6: clause (a) in (46.2259, 46.2261), '
              'clause (b) in (294.03, 294.05); minimal-N threshold at '
              'O = 10^12 in (86.08, 86.10)',
              Fraction(462259, 10**4) < t_a[0] and t_a[1] < Fraction(462261, 10**4)
              and Fraction(29403, 100) < t_b[0] and t_b[1] < Fraction(29405, 100)
              and Fraction(8608, 100) < t_min[0] and t_min[1] < Fraction(8610, 100))

# 7. the coverage table ---------------------------------------------------
def ceil_l3(o):
    """ceil(o L3), certified (both bracket ends agree on the floor)."""
    flo = (o * Llo) >> S
    fhi = (o * Lhi) >> S
    if flo != fhi:
        raise AssertionError(f'L3 bracket too wide at O = {o}')
    return flo + 1


def killed(o, n, f):
    """O(N+2) < 2^{F - 53/100}/57 as a pure integer power comparison."""
    return (57 * o * (n + 2))**100 * 2**53 < 2**(100 * f)


TABLE = {
    20: (111, 88, 69),
    32: (7222, 5737, 4492),
    40: (115580, 91807, 71888),
    48: (1849307, 1468925, 1150223),
    71: (5356171437, 4254465179, 3331404328),
    88: (1939141194748, 1540280923803, 1206097199021),
}
scalings = (lambda o: o + 1, lambda o: ceil_l3(o), lambda o: o + ceil_l3(o))
table_ok = True
for f, row in TABLE.items():
    for value, scale in zip(row, scalings):
        if not (killed(value, scale(value), f)
                and not killed(value + 1, scale(value + 1), f)):
            table_ok = False
checker.check('coverage table exact at all 18 boundary values '
              '(pass at O, fail at O + 1)', table_ok)

E71 = 7006096833


def eform(o, certify_kill):
    e = ceil_l3(o) - o
    if certify_kill:  # 57 O E < 2^71 ln2, certified from below
        return 57 * o * e < 2**71 * ln2_lo
    return 57 * o * e >= 2**71 * ln2_hi  # certified NOT killed


reach_lo = (2**71 * ln2_lo.numerator) // (57 * ln2_lo.denominator)
reach_hi = (2**71 * ln2_hi.numerator) // (57 * ln2_hi.denominator)
checker.check('E-form: at 2^71 natural E the reach is O = 7,006,096,833 '
              '(boundary flip) and the exact E = 1 reach is '
              '28,713,114,150,630,524,990',
              eform(E71, True) and eform(E71 + 1, False)
              and reach_lo == reach_hi == 28713114150630524990)

# 8. the reduction-collapse table -----------------------------------------
def pw_kill(n, ra, rb):
    """r N > log2(57 N (N+2)) + 53/100, r = ra/rb, integer form."""
    return 2**(100 * ra * n) > ((57 * n * (n + 2))**100 * 2**53)**rb


def eim_kill(n, ra, rb):
    """r N > (133/10) log2 N + log2 360 + log2(N+2) + 53/100, decided
    by a certified log2 bracket (loud failure if the bracket is too
    wide to decide)."""
    lo_n, hi_n = log2_enclosure(n, 150)
    lo_c, hi_c = log2_enclosure(360 * (n + 2), 150)
    t_lo = Fraction(133, 10) * lo_n + lo_c + Fraction(53, 100)
    t_hi = Fraction(133, 10) * hi_n + hi_c + Fraction(53, 100)
    rn = Fraction(ra * n, rb)
    if rn > t_hi:
        return True
    if rn < t_lo:
        return False
    raise AssertionError(f'log2 bracket too wide at N = {n}')


COLLAPSE = {(1, 100): (2941, 21482), (1, 10): (220, 1615), (2, 3): (24, 174)}
collapse_ok = True
for (ra, rb), (n_pw, n_eim) in COLLAPSE.items():
    collapse_ok &= (pw_kill(n_pw, ra, rb) and not pw_kill(n_pw - 1, ra, rb)
                    and pw_kill(n_pw + 1, ra, rb)
                    and pw_kill(2 * n_pw, ra, rb))
    collapse_ok &= (eim_kill(n_eim, ra, rb)
                    and not eim_kill(n_eim - 1, ra, rb)
                    and eim_kill(n_eim + 1, ra, rb)
                    and eim_kill(2 * n_eim, ra, rb))
checker.check('collapse table: N* = 2941/220/24 (clause (a)) and '
              '21482/1615/174 (depth-law envelope) at r = 1/100, 1/10, '
              '2/3, boundary-exact with monotonicity spots', collapse_ok)

# 9. LEMMA D end-to-end on real T-orbits ----------------------------------
def anchor_stream(x, max_anchors):
    """(m, d, steps, odds, x) at each anchor along the T-orbit of x."""
    out = []
    steps = odds = 0
    u = x
    while u != 1 and len(out) < max_anchors:
        if u % 2 == 1:
            y = u + 1
            d = v2(y)
            out.append((y >> d, d, steps, odds, u))
            u = (3 * u + 1) // 2
            odds += 1
        else:
            u //= 2
        steps += 1
    return out


def window_data(x0, x1):
    """(O, P, x_min) walking T from odd x0 to odd x1 exactly."""
    o = 0
    prod = Fraction(1)
    x_min = x0
    x = x0
    while x != x1:
        x_min = min(x_min, x)
        if x % 2 == 1:
            o += 1
            x = (3 * x + 1) // 2
        else:
            prod *= 1 + Fraction(1, x + 1)
            x = x // 2
    x_min = min(x_min, x1)
    return o, prod, x_min


pairs = 0
identity_bad = side_bad = small_bad = clause_bad = e_bad = 0
for seed in range(3, SEED_MAX, 2):
    if pairs >= WINDOW_CAP:
        break
    stream = anchor_stream(seed, 250)
    seen = {}
    for (m, d, steps, odds, u) in stream:
        if m in seen and pairs < WINDOW_CAP:
            d0, s0, o0, u0 = seen[m]
            n_steps = steps - s0
            if n_steps > 4000:
                seen[m] = (d, steps, odds, u)
                continue
            o_w, prod, x_min = window_data(u0, u)
            n_prime = n_steps + d - d0
            pairs += 1
            if 2**n_prime != 3**o_w * prod:
                identity_bad += 1
            e_w = n_steps - o_w
            if e_w < 1:
                e_bad += 1
            if sign_log2_form(n_prime, -o_w) <= 0:  # N' - O L3 > 0
                side_bad += 1
            if prod > (1 + Fraction(1, x_min + 1))**e_w:
                small_bad += 1
            if x_min * ln2_hi >= 57 * o_w * e_w:  # X_f ln2 < 57 O E
                clause_bad += 1
        seen[m] = (d, steps, odds, u)
checker.check(f'LEMMA D on {pairs} harvested u = 1 windows: identity '
              'exact, E >= 1, side law, smallness, clause (a) inequality',
              pairs >= WINDOW_CAP and identity_bad == 0 and e_bad == 0
              and side_bad == 0 and small_bad == 0 and clause_bad == 0)

# 10. negative control -----------------------------------------------------
stream = anchor_stream(27, 250)
seen = {}
control_fired = False
for (m, d, steps, odds, u) in stream:
    if m in seen:
        d0, s0, o0, u0 = seen[m]
        o_w, prod, x_min = window_data(u0, u)
        n_prime = (steps - s0) + d - d0
        bad_prod = prod * Fraction(3, 2)  # planted perturbation
        control_fired = 2**n_prime != 3**o_w * bad_prod
        break
    seen[m] = (d, steps, odds, u)
checker.check('negative control: a perturbed telescoping product breaks '
              'the identity', control_fired)

sys.exit(checker.finish())
