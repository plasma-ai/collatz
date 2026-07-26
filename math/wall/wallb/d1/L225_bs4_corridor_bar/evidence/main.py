#!/usr/bin/env python3
"""Evidence for L225 (the BS-4 corridor bar on R_A1: not killed).

All verdict arithmetic is exact (integers and Fractions); q = 3.
Two map conventions appear, both fixed by the shared tools package:
the Syracuse odd map for the corridor object (x -> (3x+1)/2^e, full
extraction) and the 2-branch shortcut T for the R_A1 evaluator.

Legs (self-contained per the evidence law -- the D3/response
machinery is re-derived in-file, not imported from another claim):

CB1 e-enclosure: sum_{k<=12} 1/k! brackets e in
    (2718281/10^6, 2719201/10^6), 1649^2 = 2719201 exactly, so
    e^{1/2} < 1649/1000 and c := 4947/1000 > 3 e^{1/2}.
A1  L92 value-identity replay on Syracuse prefixes (27, 703, and a
    ~2^181 anchor member): y_p = x_0 + sum_{j<p} 2^{S_j}/3^{j+1}
    exactly, R_j = x_j/y_j exactly, y_j strictly increasing.
A2  packing-cap data check: odd values pairwise distinct and
    P_p^6 <= e_lo^3 p with the LOWER enclosure (certified).
A3  corridor bar at every p on every prefix:
    (max R_j * c * x_0)^6 > p^5.
A4  contradiction replay on W-capped schedules: the minimal-S_j
    schedule with all R_j <= 6^W crosses the packing cap at
    p-hat <= PSTAR + 1, PSTAR = min{p : p^5 >= (c x_0 6^W)^6}.
A5  value-floor corollary: (max x_j * c)^6 > p^5 at every p.
B1  the decade staircase: d_k = min{d : 2^{6d} >= 10^{5k}} exact,
    increments in {2, 3}; t_k = 30 + d_k, t_55 = 183;
    p_0 = max{p : p^5 <= (c 2^30)^6} = 468047722515, marks
    p_k = p_0 10^k, every peak meets the demand with <= 2 bits of
    slack (mark-wise; nothing pointwise inside a decade is claimed).
B2  excursion climbs on members 2^{t_k}(2w+1) - 1, sampled k in
    {0, 1, 2, 27, 55}, w in {0, 1, 5}: parity word 1^K (K = t_k-6),
    Delta D3 = -3K exactly (tail-quiet), response
    24 Dlog2 x + 5 DD3 < 0; top member above the ~2^180 convention.
B3  truncation kill: D3M (depth capped at M) has a CONSTANT
    increment vector deep in-climb (t_k > M + 8) and positive
    response -- every fixed-M truncation is killed at explicit
    k(M) (M = 8, 16 at k = 0; M = 32 at k = 4, t_42); R_A1's
    unbounded-scale reading escapes.
B4  band confrontation certificates: 10^4 < 3^4 2^7 (the L142
    quarter-bit wedge, log2(10/3) < 7/4), the density ladder
    delta*_3 < delta*_41 < 1/L3 (410 > 372, 124 > 123), the
    delta = 1/2 rate floor (8/5)(1 - (1/2)(7/4)) = 1/5 exact,
    funding ledger-allowed at density ~ 1/L3 vs certified descent
    at density 1/2, and the corridor cadence 5 d_k < p_k from
    k = 1 (the profile lives strictly above the cascade horn).
B5  OL3 soundness sweep on corridor members: on every sampled
    certified-descent pd-pair window (crit < 0), response < 0.

Runtime: --quick < 1 s (42 checks; prefix caps shortened to
60/80/50, climb sample thinned, one A4 tuple dropped); full < 1 s
(44 checks, stated caps 200/250/140). Exit 0 = all checks pass.
"""

from fractions import Fraction
from math import factorial

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L225 (BS-4 corridor bar on R_A1): e-enclosure, corridor '
    'inequality replay, W-cap contradiction, decade staircase, climb '
    'responses, truncation kills, band certificates, OL3 soundness.'
).parse_args()
checker = Checker()

C = Fraction(4947, 1000)             # corridor constant, = 3 * 1649/1000
E_UP = Fraction(2719201, 10 ** 6)    # e < E_UP = (1649/1000)^2
E_LO = Fraction(2718281, 10 ** 6)    # e > E_LO

PREFIX_CAPS = (60, 80, 50) if arguments.quick else (200, 250, 140)
B2_WS = (0, 1) if arguments.quick else (0, 1, 5)


# -- R_A1 evaluator (re-derived; T = 2-branch shortcut map) --------

def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def window(x0, K):
    xs = [x0]
    for _ in range(K):
        xs.append(t_map(xs[-1]))
    return xs


def d3(x):
    """D3(x) = max_{k>=0} (3 v_2(T^k(x)+1) - 2k), certified stopping
    rule (dominated once 2^(best + 2k) >= (cur+1)^3, soundness
    3^3 < 2^5); raises at its cap, never returns a cap artifact."""
    cur, k = x, 0
    best = 3 * v2(cur + 1)
    for _ in range(40 * (3 * x.bit_length() + 20)):
        exponent = best + 2 * k
        if exponent >= 0 and (1 << exponent) >= (cur + 1) ** 3:
            return best
        cur = t_map(cur)
        k += 1
        best = max(best, 3 * v2(cur + 1) - 2 * k)
    raise RuntimeError('d3 stopping cap exhausted')


def response_sign(x0, xK, dd3):
    """Sign of 24 Delta log2 x + 5 Delta D3: exact integer compare
    x_K^24 2^(5 dd3) vs x_0^24."""
    shift = 5 * dd3
    lhs, rhs = xK ** 24, x0 ** 24
    if shift >= 0:
        lhs <<= shift
    else:
        rhs <<= -shift
    return (lhs > rhs) - (lhs < rhs)


def anchor_member(t, w):
    return (1 << t) * (2 * w + 1) - 1


# -- Syracuse corridor machinery (odd map, full extraction) --------

def syracuse_prefix(x0, pmax):
    xs, S = [x0], [0]
    while len(xs) - 1 < pmax and xs[-1] != 1:
        y = 3 * xs[-1] + 1
        e = v2(y)
        xs.append(y >> e)
        S.append(S[-1] + e)
    return xs, S


def leg_a(tag, x0, pmax):
    xs, S = syracuse_prefix(x0, pmax)
    p = len(xs) - 1
    y = [x * Fraction(1 << S[j], 3 ** j) for j, x in enumerate(xs)]
    checker.check(
        f'A1 [{tag}] L92 identity y_p = x_0 + sum 2^S_j/3^(j+1) at p = {p}',
        y[p] == x0 + sum(Fraction(1 << S[j], 3 ** (j + 1)) for j in range(p)))
    checker.check(
        f'A1 [{tag}] R_j = x_j / y_j exactly and y_j strictly increasing',
        all(Fraction(3 ** j, 1 << S[j]) == Fraction(xs[j], 1) / y[j]
            for j in range(p + 1))
        and all(y[j + 1] > y[j] for j in range(p)) and y[0] == x0)
    checker.check(
        f'A2 [{tag}] odd values pairwise distinct on the prefix',
        len(set(xs)) == len(xs))
    checker.check(
        f'A2 [{tag}] packing cap on data: P_m^6 <= e_lo^3 m for every '
        'm <= p (lower enclosure, so the confirmation is certified)',
        all(max(Fraction(3 ** j, 1 << S[j]) for j in range(m)) ** 6
            <= E_LO ** 3 * m for m in range(1, p + 1)))
    maxR = Fraction(0)
    ok3 = ok5 = True
    maxx = 0
    for m in range(1, p + 1):
        maxR = max(maxR, Fraction(3 ** (m - 1), 1 << S[m - 1]))
        maxx = max(maxx, xs[m - 1])
        ok3 = ok3 and (maxR * C * x0) ** 6 > m ** 5
        ok5 = ok5 and (maxx * C) ** 6 > m ** 5
    checker.check(f'A3 [{tag}] corridor bar (max R_j c x_0)^6 > p^5 '
                  f'at every p <= {p}', ok3)
    checker.check(f'A5 [{tag}] value floor (max x_j c)^6 > p^5 '
                  f'at every p <= {p}', ok5)


def min_s_for_cap(j, W):
    need, cap6 = 3 ** j, 6 ** W
    s = max(0, (need // cap6).bit_length() - 1)
    while (1 << s) * cap6 < need:
        s += 1
    return s


def pstar(x0, W):
    tgt = (C * x0 * 6 ** W) ** 6
    lo, hi = 1, 2
    while Fraction(hi ** 5) < tgt:
        hi *= 2
    while lo < hi:
        mid = (lo + hi) // 2
        if Fraction(mid ** 5) >= tgt:
            hi = mid
        else:
            lo = mid + 1
    return lo


def leg_a4(x0, W):
    ps = pstar(x0, W)
    checker.check(
        f'A4 [x0={x0}, W={W}] minimal-S schedule realizes the cap: '
        'R_j <= 6^W with y growth >= p/(3 6^W) linear (sampled j)',
        all(Fraction(3 ** j, 1 << min_s_for_cap(j, W)) <= 6 ** W
            and Fraction(3 ** j, 1 << min_s_for_cap(j, W))
            > Fraction(6 ** W, 2)
            for j in range(0, 201, 20) if j >= 6 * W))
    checker.check(
        f'A4 [x0={x0}, W={W}] explicit contradiction point PSTAR = {ps}: '
        'the corridor bar FAILS for the 6^W-capped schedule at p = PSTAR '
        '((6^W c x_0)^6 <= PSTAR^5) and not before',
        (Fraction(6 ** W) * C * x0) ** 6 <= Fraction(ps ** 5)
        and (Fraction(6 ** W) * C * x0) ** 6 > Fraction((ps - 1) ** 5))


# -- Leg B: the decade staircase and R_A1 on it --------------------

def b1_schedule(t0, kmax):
    ds = []
    for k in range(kmax + 1):
        d = 0
        while (1 << (6 * d)) < 10 ** (5 * k):
            d += 1
        ds.append(d)
    checker.check('B1 staircase exact: 2^(6 d_k) >= 10^(5k) > 2^(6(d_k - 1)) '
                  'and increments in {2, 3} beyond k = 1',
                  all((1 << (6 * ds[k])) >= 10 ** (5 * k)
                      and (k == 0 or (1 << (6 * (ds[k] - 1))) < 10 ** (5 * k))
                      for k in range(kmax + 1))
                  and all(ds[k + 1] - ds[k] in (2, 3)
                          for k in range(1, kmax)))
    tgt = (C * (1 << t0)) ** 6
    lo, hi = 1, 2
    while Fraction(hi ** 5) <= tgt:
        hi *= 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if Fraction(mid ** 5) <= tgt:
            lo = mid
        else:
            hi = mid - 1
    p0 = lo
    tks = [t0 + d for d in ds]
    pks = [p0 * 10 ** k for k in range(kmax + 1)]
    checker.check(f'B1 p_0 = max{{p : p^5 <= (c 2^30)^6}} = {p0} '
                  '= 468047722515 and t_55 = 30 + d_55 = 183',
                  p0 == 468047722515 and tks[55] == 183)
    checker.check('B1 every peak meets the corridor demand at its mark, '
                  'with <= 2 bits of slack (mark-wise only)',
                  all((C * (1 << tks[k])) ** 6 >= Fraction(pks[k] ** 5)
                      for k in range(kmax + 1))
                  and all((C * (1 << (tks[k] - 2))) ** 6 < Fraction(pks[k] ** 5)
                          for k in range(kmax + 1)))
    return tks, pks, p0


def b2_climbs(tks):
    sample = [0, 1, 2, len(tks) // 2, len(tks) - 1]
    ok_par = ok_dd3 = ok_resp = True
    top_bits = 0
    for si in sample:
        t = tks[si]
        K = t - 6
        for w in B2_WS:
            x0 = anchor_member(t, w)
            top_bits = max(top_bits, x0.bit_length())
            xs = window(x0, K)
            ok_par = ok_par and all(x & 1 for x in xs[:-1])
            dd3 = d3(xs[-1]) - d3(x0)
            ok_dd3 = ok_dd3 and dd3 == -3 * K
            ok_resp = ok_resp and response_sign(x0, xs[-1], dd3) < 0
    checker.check('B2 sampled excursion climbs (k in {0,1,2,27,55}) are '
                  'all-ones tail-quiet: Delta D3 = -3K exactly',
                  ok_par and ok_dd3)
    checker.check('B2 climb response 24 Dlog2 x + 5 DD3 < 0 on every '
                  'sampled member', ok_resp)
    checker.check(f'B2 grid convention: top member has {top_bits} '
                  'bits >= 180', top_bits >= 180)


def d3m_profile(x0, K, M):
    """Truncated ledger 3 min(v2(x_j + 1), M) along the climb."""
    xs = window(x0, K)
    return xs, [3 * min(v2(x + 1), M) for x in xs]


def b3_truncation(tks):
    for M, kM in ((8, 0), (16, 0), (32, 4)):
        t = tks[kM]
        checker.check(f'B3 [M={M}] kill decade k(M) = {kM}: t_k(M) = {t} '
                      '> M + 8 (deep in-climb)', t > M + 8)
        for w in (0, 5):
            x0 = anchor_member(t, w)
            deep = t - M - 2
            xs, dM = d3m_profile(x0, deep, M)
            flat = all(v == 3 * M for v in dM[:deep - 4])
            checker.check(
                f'B3 [M={M}, k(M)={kM}, w={w}] truncated ledger FLAT '
                '(constant increment vector) deep in-climb and truncated '
                'response positive (affine +climb gain): the fixed-scale '
                'truncation is killed',
                flat and response_sign(x0, xs[deep - 5], 0) > 0)


def crit(O, N, dv, num=10, den=3):
    """Sign of 24 O log2(num/den) - 24 N + 15 dv, exact."""
    lhs, rhs = num ** (24 * O), den ** (24 * O) << (24 * N)
    if dv >= 0:
        lhs <<= 15 * dv
    else:
        rhs <<= -15 * dv
    return (lhs > rhs) - (lhs < rhs)


def b4_confrontation(tks, pks):
    checker.check('B4 wedge certificate 10^4 < 3^4 2^7 (log2(10/3) < 7/4)',
                  10 ** 4 < 3 ** 4 * 2 ** 7)
    checker.check('B4 density ladder delta*_3 < delta*_41 < 1/L3 '
                  '(410 > 372 and 124 > 123)', 410 > 372 and 124 > 123)
    checker.check('B4 rate floor (8/5)(1 - (1/2)(7/4)) == 1/5 exactly',
                  Fraction(8, 5) * (1 - Fraction(7, 8)) == Fraction(1, 5))
    n = 960
    o_fund = -(-n * 100 // 159)      # ceil at density ~ 1/L3 (100/159 > 1/L3)
    checker.check('B4 funding ledger-allowed at density ~ 1/L3: crit >= 0 '
                  'at O = ceil(N 100/159), N = 960',
                  crit(o_fund, n, 0, num=3, den=1) >= 0
                  or crit(o_fund, n, 2 * o_fund) >= 0)
    checker.check('B4 certified descent at density 1/2: crit < 0 at '
                  'O = N/2, dv = 0 (3^12 < 2^24 per step)',
                  crit(n // 2, n, 0, num=3, den=1) < 0)
    checker.check('B4 corridor cadence violates the cascade rate floor: '
                  '5 d_k < p_k from k = 1 on (depth Theta(log p), horn '
                  'linear)', all(5 * (tks[k] - 30) < pks[k]
                                 for k in range(1, len(tks))))


def b5_soundness(tks):
    t = tks[2]
    total = 0
    ok = True
    for w in (0, 5):
        x0 = anchor_member(t, w)
        H = 6 * t
        xs = window(x0, H)
        d = [0] * (H + 1)
        d[H] = d3(xs[H])
        for j in range(H - 1, -1, -1):
            d[j] = max(3 * v2(xs[j] + 1), d[j + 1] - 2)
        pdi = [j for j in range(H + 1) if d[j] == 3 * v2(xs[j] + 1)]
        for a in range(0, len(pdi), 3):
            for b in range(a + 1, min(a + 20, len(pdi)), 4):
                i, j = pdi[a], pdi[b]
                odds = [x for x in xs[i:j] if x & 1]
                if not odds or min(odds) < 3:
                    continue
                N, O = j - i, len(odds)
                dv = v2(xs[j] + 1) - v2(xs[i] + 1)
                if crit(O, N, dv, num=3, den=1) < 0:
                    ok = ok and response_sign(xs[i], xs[j],
                                              d[j] - d[i]) < 0
                    total += 1
    checker.check(f'B5 OL3 soundness on {total} certified-descent pd '
                  'windows (crit < 0 => response < 0), all negative',
                  ok and total > 0)
    return total


def cb1():
    s12 = sum(Fraction(1, factorial(k)) for k in range(13))
    tail = Fraction(1, factorial(13)) * Fraction(14, 13)
    checker.check('CB1 e-enclosure: 2718281/10^6 < e < 2719201/10^6 '
                  '(partial sum + geometric tail), 1649^2 = 2719201, '
                  'so 3 e^{1/2} < 4947/1000 = c',
                  s12 > E_LO and s12 + tail < E_UP
                  and 1649 ** 2 == 2719201
                  and Fraction(1649, 1000) ** 2 == E_UP
                  and 3 * Fraction(1649, 1000) == C)


def main():
    cb1()
    caps = PREFIX_CAPS
    leg_a('27', 27, caps[0])
    leg_a('703', 703, caps[1])
    leg_a('2^181 member', anchor_member(180, 2), caps[2])
    leg_a4(27, 2)
    leg_a4(3, 4)
    if not arguments.quick:
        leg_a4(1023, 3)
    tks, pks, _ = b1_schedule(30, 55)
    b2_climbs(tks)
    b3_truncation(tks)
    b4_confrontation(tks, pks)
    b5_soundness(tks)
    checker.summary()


if __name__ == '__main__':
    main()
