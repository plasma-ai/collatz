"""Machine evidence for L472 (mean-lag floor at depth cap 3).

Checks, in exact integer/integer-pair arithmetic throughout
(quantities a + b c with c = log2(124/41); sign of a + b c decided
by one big-integer compare; no floats anywhere):

  A  positivity: 3c - 4 > 0 iff 124^3 > 41^3 2^4 (1906624 >
     1102736, direct and pair route); 2c - 3 > 0 iff 15376 > 13448.
  B  threshold identity: 14(3c-4) - 6c == 4(9c-14) == (-56, 36) as
     exact pairs; tau_3 < 14 iff 9c > 14 iff 124^9 > 41^9 2^14 --
     the cap-3 floor-cell certificate, recomputed big-int.
  C  the exceptional cell: over all 8 length-3 parity words,
     head-coast + entry gates admit exactly 000 and 001, so
     O_max(3) = 1 with the odd step forced to the last offset; the
     soundness gap (4c - 12) - (3c - 12) = (0, 1) is POSITIVE --
     folding l = 3 into the ramp would be unsound by exactly c.
  D  ramp re-verification (consumed input, word-level): over ALL
     parity words of length l = 2..20, l != 3, satisfying the
     derived cap-3 segment constraints (opening 0 0, odd-runs
     <= 3, run of length L entering at offset k obeys 3L <= 2k),
     the odd count obeys 4O <= 3l - 6; l = 3 is the single
     exception (O_max = 1 > (3l-6)/4).
  E  chain rationing at the (9, 14) floor: 3 floor segments fund
     one chain ((-172, 108) positive iff 124^27 > 41^27 2^43) and
     2 do not ((-116, 72) negative iff 124^18 < 41^18 2^29):
     1-per-3 alive / 1-per-2 dead.
  F  exceptional-cell rationing at the floor: 4 floor segments
     fund one l = 3 segment ((-236, 148) positive iff 124^37 >
     41^37 2^59) and 3 do not ((-180, 112) negative iff 124^28 <
     41^28 2^45): 1-per-4 alive / 1-per-3 dead.
  G  tolls and deficits: the per-length deficit d(l) = 3l -
     4 floor((3l-6)/4) == 6 + ((3l-6) mod 4) for l = 4..40, tight
     (= 6) exactly at l == 2 mod 4 including the floor cell
     l = 14; ramped re-issue toll 6c/4 = 3c/2 bits; exceptional
     toll (12 - 4c)/4 = 3 - c bits, positive iff 124 < 328.
  H  cross-cap monotonicity: tau_2 > tau_3 iff 3(3c-4) - 6(2c-3)
     = (6, -3) is positive iff c < 2 iff 124 < 164; both
     denominators positive.
  I  in vivo (battery as on the L310/L312 evidence: T-orbits of
     27, 703, 26623, 9663, 41-fenced; quick: first two): realized
     segments classed by lag -- chains (l = 1), l = 2, exceptional
     (l = 3), ramped (l >= 4) -- with the l = 2 count ZERO (the
     midpoint-coast exclusion: an inter-chain lag-2 segment would
     need O = 0, making its midpoint a coast); the R3 aggregate
     pair over all realized segments is REPORTED as a
     battery-relative control datum (deep segments, runs > 3,
     counted loud -- the formula is a control read on them, not a
     ceiling). On this battery the realized pair is POSITIVE:
     chain-poor fenced windows do not push the control under the
     line, and no sign is part of any claim.

Runtime: --quick ~0.5 s; default (full) ~1 s. Exit 0 = all pass.
"""

import sys

from tools import Checker, evidence_parser, v2
from tools.core.maps import collatz_t

arguments = evidence_parser(
    'Verify L472, the mean-lag floor at depth cap 3.').parse_args()
checker = Checker()

seeds = (27, 703) if arguments.quick else (27, 703, 26623, 9663)


def qt_sign(a, b):
    """Sign of a + b*c, c = log2(124/41), by one big-int compare."""
    if b < 0:
        return -qt_sign(-a, -b)
    lhs, rhs = 124 ** b, 41 ** b
    if a >= 0:
        lhs <<= a
    else:
        rhs <<= -a
    return (lhs > rhs) - (lhs < rhs)


# -- A: positivity --------------------------------------------------------
a_ok = (124 ** 3 == 1906624 and 41 ** 3 * 2 ** 4 == 1102736
        and 124 ** 3 > 41 ** 3 * 2 ** 4 and qt_sign(-4, 3) > 0)
a_ok &= (15376 > 13448 and qt_sign(-3, 2) > 0)
checker.check('A positivity: 3c - 4 > 0 (1906624 > 1102736) and '
              '2c - 3 > 0 (15376 > 13448), both routes', bool(a_ok))

# -- B: threshold identity ------------------------------------------------
lhs = (14 * (-4) - 0, 14 * 3 - 6)                     # 14(3c-4) - 6c
rhs = (4 * (-14), 4 * 9)                              # 4(9c-14)
b_ok = lhs == rhs == (-56, 36)
b_ok &= qt_sign(-14, 9) > 0
b_ok &= 124 ** 9 > 41 ** 9 * 2 ** 14
b_ok &= (qt_sign(-56, 36) > 0) == (124 ** 9 > 41 ** 9 * 2 ** 14)
checker.check('B threshold identity: 14(3c-4) - 6c == 4(9c-14) == '
              '(-56, 36); tau_3 < 14 iff 124^9 > 41^9 2^14', bool(b_ok))

# -- C: the exceptional cell ----------------------------------------------
legal = []
for bits in range(8):
    wd = [(bits >> i) & 1 for i in range(3)]
    if wd[0] != 0:                                    # head coast is even
        continue
    ok, i = True, 1
    while i < 3:
        if wd[i] == 1:
            start = i
            while i < 3 and wd[i] == 1:
                i += 1
            ok &= 3 * (i - start) <= 2 * start        # entry gate
        else:
            i += 1
    if ok:
        legal.append(wd)
gap = (-12 - (-12), 4 - 3)                            # (4c-12) - (3c-12)
checker.check('C exceptional cell: length-3 words admit exactly 000 and '
              '001, O_max(3) = 1; soundness gap (0, 1) positive',
              legal == [[0, 0, 0], [0, 0, 1]]
              and max(sum(w) for w in legal) == 1
              and gap == (0, 1) and qt_sign(*gap) > 0)

# -- D: cap-3 ramp re-verification, word-level exhaustive ------------------
def max_odd_count_cap3(length):
    """Max odd count over parity words of the derived cap-3 segment
    model: opening 0 0, odd-runs <= 3, run of length L at entry k
    needs 3L <= 2k.  DFS with pruning."""
    best = 0

    def extend(t, odd_total):
        nonlocal best
        if t >= length:
            best = max(best, odd_total)
            return
        extend(t + 1, odd_total)                      # even at t
        for run in (1, 2, 3):                         # run entering at t
            if t + run <= length and 3 * run <= 2 * t:
                extend(t + run + 1, odd_total + run)
        best = max(best, odd_total)

    extend(2, 0)                                      # offsets 0, 1 even
    return best


d_ok = all(4 * max_odd_count_cap3(length) <= 3 * length - 6
           for length in range(2, 21) if length != 3)
d_ok &= max_odd_count_cap3(3) == 1 and 4 * 1 > 3 * 3 - 6
checker.check('D cap-3 ramp 4O <= 3l - 6 exhaustive over the derived '
              'segment model, l = 2..20, with l = 3 the single '
              'exception (O_max = 1)', bool(d_ok))

# -- E/F: rationing at the (9, 14) floor -----------------------------------
FLOOR_PAIR = (-56, 36)                                # 4(9c-14) per segment


def period_pair(n_floor, extra):
    return (n_floor * FLOOR_PAIR[0] + extra[0],
            n_floor * FLOOR_PAIR[1] + extra[1])


CHAIN, EXCEPTIONAL = (-4, 0), (-12, 4)
e_ok = (period_pair(3, CHAIN) == (-172, 108)
        and qt_sign(-172, 108) > 0 and 124 ** 27 > 41 ** 27 * 2 ** 43)
e_ok &= (period_pair(2, CHAIN) == (-116, 72)
         and qt_sign(-116, 72) < 0 and 124 ** 18 < 41 ** 18 * 2 ** 29)
checker.check('E chain rationing: 3 floor segments fund one chain, 2 do '
              'not (pair route == direct big-int)', bool(e_ok))

f_ok = (period_pair(4, EXCEPTIONAL) == (-236, 148)
        and qt_sign(-236, 148) > 0 and 124 ** 37 > 41 ** 37 * 2 ** 59)
f_ok &= (period_pair(3, EXCEPTIONAL) == (-180, 112)
         and qt_sign(-180, 112) < 0 and 124 ** 28 < 41 ** 28 * 2 ** 45)
checker.check('F exceptional-cell rationing: 4 floor segments fund one '
              'l = 3 segment, 3 do not (both routes)', bool(f_ok))

# -- G: tolls and deficits -------------------------------------------------
g_ok = True
for length in range(4, 41):
    o_max = (3 * length - 6) // 4
    deficit = 3 * length - 4 * o_max
    g_ok &= deficit == 6 + ((3 * length - 6) % 4)
    if length % 4 == 2:
        g_ok &= deficit == 6
g_ok &= 3 * 14 - 4 * ((3 * 14 - 6) // 4) == 6         # floor cell tight
g_ok &= qt_sign(3, -1) > 0 and 124 < 328              # 3 - c > 0
checker.check('G deficits d(l) == 6 + ((3l-6) mod 4), tight at the '
              'l = 14 floor cell; exceptional toll 3 - c positive '
              'iff 124 < 328', bool(g_ok))

# -- H: cross-cap monotonicity ---------------------------------------------
diff = (3 * (-4) - 6 * (-3), 3 * 3 - 6 * 2)           # 3(3c-4) - 6(2c-3)
checker.check('H cross-cap: tau_2 > tau_3 iff (6, -3) positive iff '
              '124 < 164; denominators positive',
              diff == (6, -3) and qt_sign(6, -3) > 0 and 124 < 164
              and qt_sign(-3, 2) > 0 and qt_sign(-4, 3) > 0)

# -- I: in vivo battery ------------------------------------------------------
def v(x):
    return v2(x + 1)


def orbit_to_cycle(x0):
    xs = [x0]
    while xs[-1] != 1:
        xs.append(collatz_t(xs[-1]))
    for _ in range(6):
        xs.append(collatz_t(xs[-1]))
    return xs


a = b = 0
n_chain = n_lag2 = n_e = n_ramped = mass_ramped = n_deep = 0
for x0 in seeds:
    xs = orbit_to_cycle(x0)
    vso = [v(x) for x in xs]
    d3o = [max(3 * vso[t + k] - 2 * k for k in range(len(xs) - t))
           for t in range(len(xs) - 3)]
    hi = next((t for t, x in enumerate(xs) if x < 41), len(xs))
    coasts = [t for t in range(min(hi, len(d3o))) if d3o[t] == 0]
    for sa, sb in zip(coasts, coasts[1:]):
        lag = sb - sa
        n_deep += max(vso[sa:sb]) > 3
        if lag == 1:
            n_chain += 1
            a += -4
        elif lag == 2:
            n_lag2 += 1
        elif lag == 3:
            n_e += 1
            a += -12
            b += 4
        else:
            n_ramped += 1
            mass_ramped += lag
            a += -4 * lag
            b += 3 * lag - 6
checker.check('I in vivo: realized lag-2 inter-chain segments == 0 '
              '(midpoint-coast exclusion); all classes realized '
              '(exceptional cells appear on the full battery only)',
              n_lag2 == 0 and n_chain > 0 and n_ramped > 0
              and (arguments.quick or n_e > 0),
              f'{n_chain} chains, {n_e} exceptional, {n_ramped} ramped '
              f'of mass {mass_ramped}, {n_deep} deep (runs > 3, control '
              f'read); R3 pair ({a}, {b}) sign '
              f'{"+" if qt_sign(a, b) > 0 else "-"} (battery-relative '
              f'control datum, no sign claimed)')

sys.exit(checker.finish())
