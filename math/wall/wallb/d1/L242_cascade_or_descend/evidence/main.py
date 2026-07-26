#!/usr/bin/env python3
"""Evidence for L242 (cascade-or-descend).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x):

1. Integer certificates: the constant ladder 10^4 < 3^4 * 2^7,
   372 < 410, 123 < 124 (4/7 < delta*_3 < delta*_41 < 1/L3) and the
   one-odd-step payment certificate 124^24 < 41^24 * 2^39.
2. The dichotomy (a)/(b) on every off-base pd-endpoint window of the
   scan: exact 24-power response sign; if the response is negative
   nothing further is owed; if it is >= 0 (funded) the window meets
   BOTH (b)-displays exactly (10^{24O} 2^{15 dv} >= 3^{24O} 2^{24N}
   and 3 dv <= 2N). Certified-descent soundness: the criterion
   10^{24O} 2^{15 dv} < 3^{24O} 2^{24N} always implies the negative
   exact response.
3. Horn (1) on funded dv <= 0 windows: 10^O >= 3^O 2^N
   (density >= delta*_3); on >= 41 windows, 124^O >= 41^O 2^N
   (density >= delta*_41).
4. Horn (2) exactness on every funded window at delta = O/N: the
   depth display is the power inequality of (b) rearranged, checked
   in that exact power form. Non-vacuity floor: every funded window
   has 10^{12 O} >= 3^{12 O} 2^{7 N} (density >= 7/(12 log2(10/3)),
   the (b) + OL1 composition), which also pins the rate window
   (8/5)(1 - delta log2(10/3)) <= 2/3.
5. Horn (3) channel split on every positive-response consecutive-pd
   hop with all points >= 41 in the scan: exactly one of tail-loud /
   ladder mode (O <= 1, dv >= +1); both horns realized; the ladder
   witness 121 -> 182 -> 91 (strictly-pd start, no tail-loud step,
   dv = +1, value-DECREASING); the >= 41 necessity hop 3 -> 5
   (funded, no tail-loud step, dv = -1 — both horns fail below the
   floor). OL4 escalation algebra swept exactly (ch-1's 5/3 + 2/(3t)
   constant).
6. In-vivo at scale: the dichotomy and the funded-window displays on
   an off-base window of an orbit seeded near 2^181.

Runtime: --quick ~2 s; full (default) ~6 s.
"""

import sys

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L242 (cascade-or-descend): the (a)/(b) dichotomy, horns '
    '(1)-(3), and the certificate ladder.').parse_args()
checker = Checker()

# Scan fences (quick / full).
SCAN_X0 = 800 if arguments.quick else 3000
SCAN_H = 120 if arguments.quick else 200
HOP_X0 = 1500 if arguments.quick else 4001
OL4_T = (3, 4) if arguments.quick else (3, 4, 5, 6)


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def d3(x):
    """D3(x) = max_k (3 v_2(x_k+1) - 2k), certified stopping (L241)."""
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


def depth(x):
    return v2(x + 1) if (x + 1) % 2 == 0 else 0


def response_negative(window, dv):
    """Exact sign of 24 Delta R_A1 = 24 Delta log2 x + 15 dv < 0."""
    scale = 2**(15 * dv) if dv >= 0 else 1
    inv_scale = 1 if dv >= 0 else 2**(-15 * dv)
    return window[-1]**24 * scale < window[0]**24 * inv_scale


def window_report(window):
    """(O, N, dv, funded, dichotomy_ok, sound_ok) for a pd window."""
    odd_points = [x for x in window[:-1] if x % 2]
    o_count, n_len = len(odd_points), len(window) - 1
    dv = depth(window[-1]) - depth(window[0])
    negative = response_negative(window, dv)
    funded = not negative
    # (b)'s ledger display as an exact power comparison
    lhs = 10**(24 * o_count) * (2**(15 * dv) if dv >= 0 else 1)
    rhs = 3**(24 * o_count) * 2**(24 * n_len) * \
        (1 if dv >= 0 else 2**(-15 * dv))
    ledger_holds = lhs >= rhs
    budget_holds = 3 * dv <= 2 * n_len
    dichotomy_ok = negative or (ledger_holds and budget_holds)
    sound_ok = not (lhs < rhs and not negative)  # criterion => descent
    return o_count, n_len, dv, odd_points, funded, dichotomy_ok, sound_ok


# -- 1: integer certificates ------------------------------------------
checker.check('ladder 4/7 < delta*_3: 10^4 < 3^4 * 2^7',
              10**4 < 3**4 * 2**7)
checker.check('ladder delta*_3 < delta*_41: 3*124 < 10*41',
              3 * 124 < 10 * 41)
checker.check('ladder delta*_41 < 1/L3: 3*41 < 124',
              3 * 41 < 124)
checker.check('one-odd-step payment: 124^24 < 41^24 * 2^39',
              124**24 < 41**24 * 2**39)

# -- orbit scan shared by 2/3/4 ----------------------------------------
orbits = {}
for seed in range(1, SCAN_X0, 2):
    orbit = [seed]
    for _ in range(SCAN_H):
        orbit.append(t_map(orbit[-1]))
    orbits[seed] = (orbit, [pd(x) for x in orbit])

dichotomy_ok = soundness_ok = True
horn1_ok = horn1_41_ok = True
horn2_ok = floor_ok = True
windows_seen = funded_seen = 0
for seed, (orbit, flags) in orbits.items():
    pd_times = [k for k, flag in enumerate(flags) if flag]
    pairs = list(zip(pd_times, pd_times[1:]))
    if len(pd_times) >= 3:
        pairs.append((pd_times[0], pd_times[-1]))
    for s, e in pairs:
        window = orbit[s:e + 1]
        o_count, n_len, dv, odd_points, funded, dich, sound = \
            window_report(window)
        if any(x < 3 for x in odd_points):
            continue
        windows_seen += 1
        dichotomy_ok &= dich
        soundness_ok &= sound
        if not funded:
            continue
        funded_seen += 1
        # horn (1): density legs on dv <= 0 funded windows
        if dv <= 0:
            if 10**o_count < 3**o_count * 2**n_len:
                horn1_ok = False
            if all(x >= 41 for x in odd_points) and \
                    124**o_count < 41**o_count * 2**n_len:
                horn1_41_ok = False
        # horn (2) at delta = O/N is (b)'s power inequality rearranged:
        # 5 dv >= 8N - 8 O log2(10/3) iff 10^{24O} 2^{15 dv} >= 3^{24O} 2^{24N}
        lhs = 10**(24 * o_count) * (2**(15 * dv) if dv >= 0 else 1)
        rhs = 3**(24 * o_count) * 2**(24 * n_len) * \
            (1 if dv >= 0 else 2**(-15 * dv))
        horn2_ok &= lhs >= rhs
        # non-vacuity floor from (b) + OL1: 10^{12O} >= 3^{12O} 2^{7N}
        floor_ok &= 10**(12 * o_count) >= 3**(12 * o_count) * 2**(7 * n_len)
checker.check(
    f'(a)/(b) dichotomy exact on {windows_seen} off-base pd windows '
    f'({funded_seen} funded: both (b)-displays hold)', dichotomy_ok)
checker.check(
    '(a) certified descent SOUND (criterion implies negative response)',
    soundness_ok)
checker.check('horn (1) funded dv <= 0 windows meet delta*_3 '
              '(10^O >= 3^O 2^N)', horn1_ok)
checker.check('horn (1) >= 41 windows meet delta*_41 '
              '(124^O >= 41^O 2^N)', horn1_41_ok)
checker.check('horn (2) depth display exact at delta = O/N on every '
              'funded window', horn2_ok)
checker.check('horn (2) non-vacuity floor 10^{12O} >= 3^{12O} 2^{7N} on '
              'every funded window (rate window inside the 2/3 cap)',
              floor_ok and funded_seen > 0)

# -- 5: horn (3) channel split ------------------------------------------
def tail_loud_step(x):
    return x % 2 == 1 and d3(t_map(x)) - 2 >= p_term(x)


ol4_ok = all(
    3 * v >= 5 * t + 2
    for t in range(1, 2001)
    for k in (t + 1, t + 2, 3 * t)
    for v in ((3 * t + 2 * k + 2) // 3,)
    if 3 * v - 2 * k >= 3 * t)
checker.check('ch-1 escalation algebra: 3v - 2k >= 3t and k >= t+1 force '
              '3v >= 5t + 2 (t <= 2000, minimal witnesses)', ol4_ok)

split_ok, horn_tail, horn_ladder = True, 0, 0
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
        dv = depth(window[-1]) - depth(window[0])
        scale = 2**(15 * dv) if dv >= 0 else 1
        inv_scale = 1 if dv >= 0 else 2**(-15 * dv)
        if not window[-1]**24 * scale > window[0]**24 * inv_scale:
            continue  # not a positive-response hop
        has_tail_loud = any(tail_loud_step(x) for x in window[:-1])
        o_count = sum(1 for x in window[:-1] if x % 2)
        is_ladder = o_count <= 1 and dv >= 1
        if has_tail_loud == is_ladder:  # exactly one horn must hold
            split_ok = False
        elif has_tail_loud:
            horn_tail += 1
        else:
            horn_ladder += 1
checker.check(
    f'horn (3) split on {horn_tail + horn_ladder} positive hops >= 41: '
    f'tail-loud {horn_tail} / ladder {horn_ladder}, exactly one each',
    split_ok)
checker.check('horn (3) both channels realized (neither removable)',
              horn_tail > 0 and horn_ladder > 0)

ladder_window = [121, 182, 91]
checker.check(
    'ch-2 witness 121 -> 182 -> 91: strictly-pd start, no tail-loud step, '
    'dv = +1, value-DECREASING, funded',
    all(t_map(ladder_window[i]) == ladder_window[i + 1] for i in range(2))
    and pd(121) and not pd(182)
    and not any(tail_loud_step(x) for x in ladder_window[:-1])
    and v2(92) - v2(122) == 1
    and 91 < 121
    and 91**24 * 2**15 > 121**24)
checker.check(
    'the >= 41 floor is NECESSARY: hop 3 -> 5 is funded with no tail-loud '
    'step and dv = -1 (both channels fail)',
    t_map(3) == 5 and pd(3) and pd(5)
    and not tail_loud_step(3)
    and v2(6) - v2(4) == -1
    and 5**24 > 3**24 * 2**15)

# -- 6: in-vivo at ~2^181 scale ----------------------------------------
big_seed = 2**181 + 61  # odd, off-base for its whole scanned window
orbit = [big_seed]
for _ in range(160):
    orbit.append(t_map(orbit[-1]))
flags = [pd(x) for x in orbit]
pd_times = [k for k, flag in enumerate(flags) if flag]
big_ok = len(pd_times) >= 2
if big_ok:
    window = orbit[pd_times[0]:pd_times[-1] + 1]
    o_count, n_len, dv, odd_points, funded, dich, sound = \
        window_report(window)
    big_ok = all(x >= 3 for x in odd_points) and dich and sound
checker.check(
    'in-vivo: dichotomy + soundness exact on an off-base pd window of the '
    '~2^181 orbit', big_ok)

sys.exit(checker.finish())
