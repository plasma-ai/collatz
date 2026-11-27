#!/usr/bin/env python3
"""Evidence for L241 (the prepayment ledger, OLA-4).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. Integer certificates: the attainment/stopping certificate
   3^3 < 2^5; the constant ladder 10^4 < 3^4 * 2^7 (4/7 < delta*_3),
   372 < 410 (delta*_3 < delta*_41), 123 < 124 (delta*_41 < 1/L3);
   the one-odd-step payment certificate 124^24 < 41^24 * 2^39; the
   OL7 floor certificate 37^24 < 12^24 * 2^39, failing at B = 11
   (the payment closes from odd points >= 13).
2. W2(i): D3(x) = max(3 v_2(x+1), D3(Tx) - 2) exactly on every
   x < W2_BOUND (both parities), D3 by the certified-stopping
   forward evaluator (fails loud at cap, never returns a capped
   value).
3. OL0: on every scanned orbit, every attainment index of D3 is pd;
   pd times recur within the scan fence; between consecutive pd
   times all interior points are fd, D3 rises exactly +2 at each
   step out of an interior point, and the step out of the pd start
   obeys D3(x_{s+1}) <= D3(x_s) + 2 (it may fall).
4. OL1: 3 Delta v <= 2N over every pd pair (consecutive and
   distant) of the scan; the saturation witness 61 -> 92 -> 46 -> 23
   (consecutive pd, N = 3, 3 Delta v = 2N exactly, boundary tie
   P(x_s) = D3(x_{s+1}) - 2).
5. OL2: the integer product identity
   x_N 2^N prod(3 x_j) = x_0 3^O prod(3 x_j + 1) on orbit windows;
   D3 = 3 v_2(x+1) at every scanned pd point (the R_A1 = R_M
   collapse is this equality, by 24 R_A1 = 24 log2 x + 5 D3); the
   eta~ bracket on the off-base pd windows of the scan: eta~ > 0
   exactly when O >= 1, and the cap
   (3B)^O prod(3x+1) <= (3B+1)^O prod(3x) at B = 3 and, where every
   odd point is >= 41, at B = 41.
6. OL3 on off-base pd-endpoint windows of the scan: (i) certified
   descent is SOUND (criterion 10^{24O} 2^{15 dv} < 3^{24O} 2^{24N}
   implies the exact 24-power response comparison
   x_N^{24} 2^{15 dv} < x_0^{24}); (ii) every window with
   response >= 0 satisfies the forced ledger inequality; (iii) every
   response >= 0 window has 10^{24O} >= 3^{24O} 2^{14N}; (iv) every
   response >= 0 window with dv <= 0 has 10^O >= 3^O 2^N
   (density >= delta*_3), and >= 41 windows meet the delta*_41 form
   124^O >= 41^O 2^N.
7. OL4: escalation algebra (any S3-witness with k >= t+1 and
   3v - 2k >= 3t has 3v >= 5t + 2) swept exactly, plus realized
   tail-loud climb entries x = 2^t(2w+1) - 1 whose every S3-witness
   satisfies k* >= t+1 and 3 v* >= 5t + 2.
8. OL7 on every positive-response consecutive-pd hop with all
   points >= 41 in the scan: exactly one of tail-loud / ladder
   (O <= 1 and dv >= +1) holds; both horns realized; the ladder
   witness 121 -> 182 -> 91 (strictly-pd start, no tail-loud step,
   value-decreasing, dv = +1); the >= 41 necessity hop 3 -> 5
   (positive, no tail-loud step, dv = -1).

Runtime: --quick ~2 s; full (default) ~7 s.
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L241 (prepayment ledger): W2(i), OL0-OL4, OL7, and the '
    'integer certificate ladder.').parse_args()
checker = Checker()

# Scan fences (quick / full).
W2_BOUND = 2**11 if arguments.quick else 2**13
SCAN_X0 = 800 if arguments.quick else 3000
SCAN_H = 120 if arguments.quick else 200
HOP_X0 = 1500 if arguments.quick else 4001
OL4_T = (3, 4) if arguments.quick else (3, 4, 5, 6)
OL4_W = 400 if arguments.quick else 1500


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def d3(x):
    """D3(x) = max_k (3 v_2(x_k+1) - 2k), certified stopping.

    Majorant: 2^k (x_k + 1) <= 3^k (x + 1), so the k-th term is
    < 3 * bitlen(3^k (x+1)) - 5k; the loop stops when the majorant
    falls to the running max (decay is the certificate 3^3 < 2^5)
    and raises if a hard cap is ever reached instead.
    """
    best = 3 * (v2(x + 1) if (x + 1) % 2 == 0 else 0)
    point, majorant_scale, k = x, x + 1, 0
    while True:
        k += 1
        point = t_map(point)
        majorant_scale *= 3
        term = 3 * (v2(point + 1) if (point + 1) % 2 == 0 else 0) - 2 * k
        if term > best:
            best = term
        if 3 * majorant_scale.bit_length() - 5 * k <= best:
            return best
        if k > 100000:
            raise RuntimeError(f'D3 evaluator cap reached at x = {x}')


def pd(x):
    return d3(x) == 3 * (v2(x + 1) if (x + 1) % 2 == 0 else 0)


def p_term(x):
    return 3 * (v2(x + 1) if (x + 1) % 2 == 0 else 0)


# -- 1: integer certificates ------------------------------------------
checker.check('attainment/stopping certificate 3^3 < 2^5',
              3**3 < 2**5)
checker.check('ladder 4/7 < delta*_3: 10^4 < 3^4 * 2^7',
              10**4 < 3**4 * 2**7)
checker.check('ladder delta*_3 < delta*_41: 3*124 < 10*41',
              3 * 124 < 10 * 41)
checker.check('ladder delta*_41 < 1/L3: 3*41 < 124',
              3 * 41 < 124)
checker.check('one-odd-step payment: 124^24 < 41^24 * 2^39',
              124**24 < 41**24 * 2**39)
checker.check('OL7 floor: payment (3B+1)^24 < B^24 * 2^39 holds at B = 12 '
              '(37^24 < 12^24 * 2^39) and fails at B = 11',
              37**24 < 12**24 * 2**39 and not 34**24 < 11**24 * 2**39)

# -- 2: W2(i) recurrence ----------------------------------------------
recurrence_ok = all(
    d3(x) == max(p_term(x), d3(t_map(x)) - 2) for x in range(1, W2_BOUND))
checker.check(
    f'W2(i) recurrence D3(x) = max(P(x), D3(Tx) - 2) on all x < {W2_BOUND}',
    recurrence_ok)

# -- orbit scan shared by OL0/OL1/OL2/OL3/OL7 -------------------------
# For each odd seed, walk H steps recording the orbit and pd flags.
orbits = {}
for seed in range(1, SCAN_X0, 2):
    orbit = [seed]
    for _ in range(SCAN_H):
        orbit.append(t_map(orbit[-1]))
    orbits[seed] = (orbit, [pd(x) for x in orbit])

# -- 3: OL0 ------------------------------------------------------------
ol0a_ok, ol0bc_ok = True, True
for seed, (orbit, flags) in orbits.items():
    # (a) the attainment index of D3(seed) is pd.
    value, best_k = d3(seed), None
    for k, point in enumerate(orbit):
        if 3 * (v2(point + 1) if (point + 1) % 2 == 0 else 0) - 2 * k == value:
            best_k = k
            break
    if best_k is None or not flags[best_k]:
        ol0a_ok = False
    # (b) pd recurs in the fence; (c) fd spans rise exactly +2/step.
    pd_times = [k for k, flag in enumerate(flags) if flag]
    if not pd_times or pd_times[-1] < SCAN_H - 60:
        ol0bc_ok = False
    for s, e in zip(pd_times, pd_times[1:]):
        if d3(orbit[s + 1]) > d3(orbit[s]) + 2:
            ol0bc_ok = False
        for j in range(s + 1, e):
            if flags[j] or d3(orbit[j + 1]) != d3(orbit[j]) + 2:
                ol0bc_ok = False
checker.check('OL0(a) every attainment index of D3 is pd (scan)', ol0a_ok)
checker.check('OL0(b,c) pd recurs in fence; fd spans rise +2/step, the step '
              'out of the pd start at most +2 (scan)', ol0bc_ok)

# -- 4: OL1 ------------------------------------------------------------
ol1_ok, pd_pairs = True, 0
for seed, (orbit, flags) in orbits.items():
    pd_times = [k for k, flag in enumerate(flags) if flag]
    # consecutive pairs plus a distant pair per orbit
    pairs = list(zip(pd_times, pd_times[1:]))
    if len(pd_times) >= 3:
        pairs.append((pd_times[0], pd_times[-1]))
    for s, e in pairs:
        dv = (v2(orbit[e] + 1) if (orbit[e] + 1) % 2 == 0 else 0) - \
             (v2(orbit[s] + 1) if (orbit[s] + 1) % 2 == 0 else 0)
        if 3 * dv > 2 * (e - s):
            ol1_ok = False
        pd_pairs += 1
checker.check(f'OL1 budget 3 dv <= 2N on {pd_pairs} pd pairs', ol1_ok)

witness = [61, 92, 46, 23]
witness_orbit_ok = all(t_map(witness[i]) == witness[i + 1] for i in range(3))
witness_dv = v2(23 + 1) - v2(61 + 1)
checker.check(
    'OL1 saturation witness 61 -> 92 -> 46 -> 23: consecutive pd, '
    '3 dv = 2N, boundary tie',
    witness_orbit_ok and pd(61) and pd(23)
    and not pd(92) and not pd(46)
    and 3 * witness_dv == 2 * 3
    and p_term(61) == d3(92) - 2)

# -- 5: OL2 ------------------------------------------------------------
ol2a_ok = True
for seed in (7, 27, 255, 447, 639, 703, 2**60 + 1):
    orbit = [seed]
    for _ in range(120):
        orbit.append(t_map(orbit[-1]))
    for n_len in (7, 40, 111):
        window = orbit[:n_len + 1]
        odd_points = [x for x in window[:-1] if x % 2]
        left = window[-1] * 2**n_len
        right = window[0] * 3**len(odd_points)
        for x in odd_points:
            left *= 3 * x
            right *= 3 * x + 1
        if left != right:
            ol2a_ok = False
checker.check('OL2 integer product identity on 21 windows '
              '(incl. a 2^60-scale seed)', ol2a_ok)

ol2c_ok = all(
    d3(orbit[k]) == p_term(orbit[k])
    for orbit, flags in orbits.values()
    for k, flag in enumerate(flags) if flag)
checker.check('OL2 collapse D3 = 3 v_2(x+1) at every scanned pd point '
              '(R_A1 = R_M there)', ol2c_ok)

# -- 6: OL3 on off-base pd-endpoint windows ---------------------------
ol3i_ok, ol3ii_ok, ol3iii_ok, ol3iv_ok, ol3iv41_ok = True, True, True, True, True
eta_cap_ok, eta_sign_ok = True, True
windows_seen = positives_seen = 0
for seed, (orbit, flags) in orbits.items():
    pd_times = [k for k, flag in enumerate(flags) if flag]
    pairs = list(zip(pd_times, pd_times[1:]))
    if len(pd_times) >= 3:
        pairs.append((pd_times[0], pd_times[-1]))
    for s, e in pairs:
        window = orbit[s:e + 1]
        odd_points = [x for x in window[:-1] if x % 2]
        if any(x < 3 for x in odd_points):
            continue
        windows_seen += 1
        o_count, n_len = len(odd_points), e - s
        # OL2 eta~ bracket in integers: eta~ = log2(prod(3x+1) / prod(3x))
        num = den = 1
        for x in odd_points:
            num *= 3 * x + 1
            den *= 3 * x
        if (num <= den) if o_count else (num != den):
            eta_sign_ok = False
        for floor in (3, 41):
            if all(x >= floor for x in odd_points) and \
                    (3 * floor)**o_count * num > (3 * floor + 1)**o_count * den:
                eta_cap_ok = False
        dv = (v2(window[-1] + 1) if (window[-1] + 1) % 2 == 0 else 0) - \
             (v2(window[0] + 1) if (window[0] + 1) % 2 == 0 else 0)
        # exact response sign: 24 dR = 24 dlog2 + 15 dv
        scale = 2**(15 * dv) if dv >= 0 else 1
        inv_scale = 1 if dv >= 0 else 2**(-15 * dv)
        response_neg = window[-1]**24 * scale < window[0]**24 * inv_scale
        response_pos_or_zero = not response_neg
        # (i) criterion soundness
        crit_scale = 10**(24 * o_count) * (2**(15 * dv) if dv >= 0 else 1)
        crit_rhs = 3**(24 * o_count) * 2**(24 * n_len) * \
            (1 if dv >= 0 else 2**(-15 * dv))
        criterion = crit_scale < crit_rhs
        if criterion and not response_neg:
            ol3i_ok = False
        if response_pos_or_zero:
            positives_seen += 1
            # (ii) forced ledger inequality
            if criterion:
                ol3ii_ok = False
            # (iii) with OL1: 24 O log2(10/3) >= 14N
            if 10**(24 * o_count) < 3**(24 * o_count) * 2**(14 * n_len):
                ol3iii_ok = False
            # (iv) density legs
            if dv <= 0:
                if 10**o_count < 3**o_count * 2**n_len:
                    ol3iv_ok = False
                if all(x >= 41 for x in odd_points) and \
                        124**o_count < 41**o_count * 2**n_len:
                    ol3iv41_ok = False
checker.check(
    f'OL3(i) certified descent SOUND on {windows_seen} off-base pd windows',
    ol3i_ok)
checker.check(
    f'OL3(ii) forced ledger inequality at every response >= 0 window '
    f'({positives_seen} seen)', ol3ii_ok)
checker.check(
    f'OL3(iii) response >= 0 windows meet 10^(24O) >= 3^(24O) 2^(14N) '
    f'({positives_seen} seen)', ol3iii_ok)
checker.check('OL3(iv) dv <= 0 positive windows meet density delta*_3 '
              '(10^O >= 3^O 2^N)', ol3iv_ok)
checker.check('OL3(iv) >= 41 windows meet density delta*_41 '
              '(124^O >= 41^O 2^N)', ol3iv41_ok)
checker.check(
    f'OL2 eta~ cap (3B)^O prod(3x+1) <= (3B+1)^O prod(3x) at B = 3 and '
    f'B = 41 on {windows_seen} off-base pd windows', eta_cap_ok)
checker.check('OL2 eta~ > 0 exactly when O >= 1 (prod(3x+1) > prod(3x), '
              'equality at O = 0) on the same windows', eta_sign_ok)

# -- 7: OL4 ------------------------------------------------------------
ol4a_ok = all(
    3 * v >= 5 * t + 2
    for t in range(1, 2001)
    for k in (t + 1, t + 2, 3 * t)
    for v in ((3 * t + 2 * k + 2) // 3,)
    if 3 * v - 2 * k >= 3 * t)
# the sweep instantiates the minimal v with 3v - 2k >= 3t at each k
checker.check('OL4 escalation algebra: 3v - 2k >= 3t and k >= t+1 force '
              '3v >= 5t + 2 (t <= 2000, minimal witnesses)', ol4a_ok)


def s3_witnesses(x):
    """All (k, v) attaining S3(x) = max_{k>=1}(3 v_2(x_k+1) - 2k)."""
    best, hits, point, majorant_scale, k = None, [], x, x + 1, 0
    while True:
        k += 1
        point = t_map(point)
        majorant_scale *= 3
        depth = v2(point + 1) if (point + 1) % 2 == 0 else 0
        term = 3 * depth - 2 * k
        if best is None or term > best:
            best, hits = term, [(k, depth)]
        elif term == best:
            hits.append((k, depth))
        if 3 * majorant_scale.bit_length() - 5 * k <= best:
            return best, hits
        if k > 100000:
            raise RuntimeError('S3 evaluator cap reached')


ol4b_ok, tail_loud_found = True, 0
for t in OL4_T:
    for w in range(OL4_W):
        x = 2**t * (2 * w + 1) - 1
        s3, hits = s3_witnesses(x)
        if s3 >= 3 * t:  # tail-loud climb entry
            tail_loud_found += 1
            for k_star, v_star in hits:
                if k_star < t + 1 or 3 * v_star < 5 * t + 2:
                    ol4b_ok = False
checker.check(
    f'OL4 realized: every S3-witness of {tail_loud_found} tail-loud climb '
    'entries has k* >= t+1 and 3 v* >= 5t + 2', ol4b_ok and tail_loud_found > 0)

# -- 8: OL7 -------------------------------------------------------------
def tail_loud_step(x):
    return x % 2 == 1 and d3(t_map(x)) - 2 >= p_term(x)


ol7_ok, horn_tail, horn_ladder = True, 0, 0
for seed in range(41, HOP_X0, 2):
    orbit = [seed]
    for _ in range(SCAN_H):
        orbit.append(t_map(orbit[-1]))
    flags = [pd(x) for x in orbit]
    pd_times = [k for k, flag in enumerate(flags) if flag]
    for s, e in zip(pd_times, pd_times[1:]):
        window = orbit[s:e + 1]
        if any(x < 41 for x in window):
            continue
        dv = (v2(window[-1] + 1) if (window[-1] + 1) % 2 == 0 else 0) - \
             (v2(window[0] + 1) if (window[0] + 1) % 2 == 0 else 0)
        scale = 2**(15 * dv) if dv >= 0 else 1
        inv_scale = 1 if dv >= 0 else 2**(-15 * dv)
        if not window[-1]**24 * scale > window[0]**24 * inv_scale:
            continue  # not a positive-response hop
        has_tail_loud = any(tail_loud_step(x) for x in window[:-1])
        o_count = sum(1 for x in window[:-1] if x % 2)
        is_ladder = o_count <= 1 and dv >= 1
        if has_tail_loud and not is_ladder:
            horn_tail += 1
        elif is_ladder and not has_tail_loud:
            horn_ladder += 1
        elif has_tail_loud and is_ladder:
            # the dichotomy is exclusive-or on these hops
            ol7_ok = False
        else:
            ol7_ok = False
checker.check(
    f'OL7 dichotomy on {horn_tail + horn_ladder} positive hops >= 41: '
    f'tail-loud {horn_tail} / ladder {horn_ladder}, exactly one horn each',
    ol7_ok)
checker.check('OL7 both horns realized (neither removable)',
              horn_tail > 0 and horn_ladder > 0)

ladder_window = [121, 182, 91]
checker.check(
    'OL7 ladder witness 121 -> 182 -> 91: strictly-pd start, no tail-loud '
    'step, dv = +1, value-DECREASING, response positive',
    all(t_map(ladder_window[i]) == ladder_window[i + 1] for i in range(2))
    and pd(121) and not pd(182)
    and not any(tail_loud_step(x) for x in ladder_window[:-1])
    and v2(92) - v2(122) == 1
    and 91 < 121
    and 91**24 * 2**15 > 121**24)
checker.check(
    'OL7 the >= 41 floor is NECESSARY: hop 3 -> 5 is positive with no '
    'tail-loud step and dv = -1',
    t_map(3) == 5 and pd(3) and pd(5)
    and not tail_loud_step(3)
    and v2(6) - v2(4) == -1
    and 5**24 > 3**24 * 2**15)

sys.exit(checker.finish())
