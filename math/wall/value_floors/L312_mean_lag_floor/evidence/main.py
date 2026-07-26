"""Machine evidence for L312 (mean-lag floor).

Checks, in exact integer/integer-pair arithmetic throughout
(quantities a + b c with c = log2(124/41); sign of a + b c decided
by one big-integer compare; no floats anywhere):

  A  pair algebra + threshold: 2c - 3 > 0 (15376 > 13448);
     27(2c-3) - 3c == 3(17c - 27) as pairs; tau < 27 iff
     124^17 > 41^17 2^27 (holds); rung boundary 124^15 < 41^15 2^24
     (O = 15 dead) and 124^17 < 41^17 2^28 (one extra halving
     kills); cell criticality: 3^17 < 2^27 (the witness cell is
     subcritical), 3^19 > 2^30 (the realized floor cell is not).
  B  ramp re-verification (consumed input, word-level): over ALL
     parity words of length l = 2..20 satisfying the derived
     segment constraints (opening 0 0, odd-runs <= 2, every run of
     length L entering at offset k obeys 3L <= 2k), the odd count
     obeys 3 O <= 2 l - 3; the witness word attains equality at
     l = 27 (spot).
  C  witness stream: W = 0 0 1 0 (1 1 0)^7 1 1 repeated 60 periods
     (sealed with one extra period for lookahead; quick: 20):
     every committed cap-2 clause -- even successor at every
     coast, runs <= 2, entry gates, pd-free gaps <= 3,
     coast-to-first-pd <= 4 -- with coast set exactly the
     multiples of 27 and lag sequence constant 27.
  D  toll identity: floor((2N-3)/3) == floor(2N/3) - 1 for
     N = 2..200.
  E  rationing: period of n ramp-tight (17,27) segments + 1 chain
     -- reader positive at n = 7 (124^119 > 41^119 2^190), negative
     at n = 6 (124^102 < 41^102 2^163), by BOTH the pair-sign
     route and the direct big-integer compare.
  F  in vivo (battery as on the L310 evidence: T-orbits of 27,
     703, 26623, 9663, 41-fenced): the cubed per-segment ceiling
     x_e^3 41^(2l-3) 2^(3l) <= x_s^3 124^(2l-3) at every realized
     41-fenced inter-chain cap-2 segment; every realized chain is
     an exact halving; the unconditional telescope
     x_end 41^SumO 2^SumN <= x_start 124^SumO on every maximal
     41-fenced consecutive-segment run.
  G  convergent controls: the battery's realized lag stream
     aggregated into R = (2c-3)L' - 3cJ' - 3C -- pair sign
     NEGATIVE (far under the line); realized counts and max lag
     reported (battery-relative calibration data).

Runtime: --quick ~0.5 s; default (full) ~1 s. Exit 0 = all pass.
"""

import sys

from tools import Checker, evidence_parser, v2
from tools.core.maps import collatz_t

arguments = evidence_parser('Verify L312, the mean-lag floor.').parse_args()
checker = Checker()

seeds = (27, 703) if arguments.quick else (27, 703, 26623, 9663)
PERIODS = 20 if arguments.quick else 60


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


# -- A: pair algebra + threshold ---------------------------------------
a_ok = (124 ** 2 == 15376 and 41 ** 2 * 2 ** 3 == 13448
        and qt_sign(-3, 2) > 0)
# 27(2c-3) - 3c = -81 + 51c == 3 * (17c - 27)
pair_lhs = (-81, 51)
pair_rhs = (3 * -27, 3 * 17)
a_ok &= (pair_lhs == pair_rhs)
a_ok &= (qt_sign(-27, 17) > 0)                    # 17c > 27 <=> tau < 27
a_ok &= (124 ** 17 > 41 ** 17 * 2 ** 27)          # the same compare direct
checker.check('A 2c-3 > 0; 27(2c-3)-3c == 3(17c-27); tau < 27 iff '
              '124^17 > 41^17 2^27', bool(a_ok))
checker.check('A rung boundary: O = 15 dead, one extra halving kills O = 17',
              124 ** 15 < 41 ** 15 * 2 ** 24
              and 124 ** 17 < 41 ** 17 * 2 ** 28)
checker.check('A criticality: witness cell subcritical (3^17 < 2^27), '
              'realized floor cell not (3^19 > 2^30)',
              3 ** 17 < 2 ** 27 and 3 ** 19 > 2 ** 30)

# -- B: ramp re-verification, word-level exhaustive --------------------
def max_odd_count(length):
    """Max odd count over parity words of the derived segment model:
    opening 0 0, odd-runs <= 2, run of length L at entry k needs
    3L <= 2k.  DFS with pruning."""
    best = 0

    def extend(t, odd_total):
        nonlocal best
        if t >= length:
            best = max(best, odd_total)
            return
        extend(t + 1, odd_total)                      # even at t
        for run in (1, 2):                            # run entering at t
            if t + run <= length and 3 * run <= 2 * t:
                # run occupies t..t+run-1; position t+run (if any) even
                extend(t + run + 1, odd_total + run)
        best = max(best, odd_total)

    extend(2, 0)                                      # offsets 0,1 even
    return best


b_ok = all(3 * max_odd_count(length) <= 2 * length - 3
           for length in range(2, 21))
WITNESS = (0, 0, 1, 0) + (1, 1, 0) * 7 + (1, 1)
b_ok &= (len(WITNESS) == 27 and sum(WITNESS) == 17
         and 3 * 17 == 2 * 27 - 3)
checker.check('B ramp 3O <= 2l - 3 exhaustive over the derived segment '
              'model, l = 2..20; equality at the l = 27 witness',
              bool(b_ok))

# -- C: the witness stream ----------------------------------------------
def v_profile(word):
    vs, run = [0] * len(word), 0
    for t in range(len(word) - 1, -1, -1):
        run = run + 1 if word[t] else 0
        vs[t] = run
    return vs


stream = WITNESS * (PERIODS + 1)                     # +1 = lookahead seal
horizon = 27 * PERIODS
vs = v_profile(stream)
d3s = [max(3 * vs[t], 3 * vs[t + 1] - 2, 3 * vs[t + 2] - 4)
       for t in range(horizon)]
coast_ts = [t for t in range(horizon) if d3s[t] == 0]
pd_ts = [t for t in range(horizon) if d3s[t] == 3 * vs[t]]

c_ok = (max(vs[:horizon]) <= 2)                      # runs <= 2
c_ok &= (coast_ts == [27 * i for i in range(PERIODS)])
c_ok &= all(stream[s + 1] == 0 for s in coast_ts)    # even successor
lags = [b - a for a, b in zip(coast_ts, coast_ts[1:])]
c_ok &= (set(lags) == {27})
# entry gates: run of length L entering at offset k from its coast
last_coast, entry_ok = None, True
t = 0
while t < horizon:
    if d3s[t] == 0:
        last_coast = t
    if stream[t] == 1 and (t == 0 or stream[t - 1] == 0):
        run_length = vs[t]
        entry_ok &= (last_coast is not None
                     and 3 * run_length <= 2 * (t - last_coast))
        t += run_length
    else:
        t += 1
c_ok &= entry_ok
# pd-free gaps <= 3, coast-to-first-pd <= 4
c_ok &= all(b - a <= 3 for a, b in zip(pd_ts, pd_ts[1:]))
c_ok &= all(min(p for p in pd_ts if p > s) - s <= 4
            for s in coast_ts[:-1])
c_ok &= (124 ** 17 > 41 ** 17 * 2 ** 27)             # funded compare
checker.check('C witness stream: every committed cap-2 clause green, '
              'coast set == multiples of 27, lag constant 27',
              bool(c_ok), f'{PERIODS} periods, {horizon} offsets')

# -- D: toll identity ----------------------------------------------------
checker.check('D floor((2N-3)/3) == floor(2N/3) - 1 for N = 2..200',
              all((2 * n - 3) // 3 == 2 * n // 3 - 1
                  for n in range(2, 201)))

# -- E: rationing --------------------------------------------------------
def period_pair(n_segments, n_chains):
    """Reader pair over n ramp-tight (17,27) segments + chains."""
    lag_mass, j_count = 27 * n_segments, n_segments
    return (-3 * lag_mass - 3 * n_chains, 2 * lag_mass - 3 * j_count)


e_ok = (qt_sign(*period_pair(7, 1)) > 0 > qt_sign(*period_pair(6, 1)))
e_ok &= (124 ** 119 > 41 ** 119 * 2 ** 190)          # n = 7 direct
e_ok &= (124 ** 102 < 41 ** 102 * 2 ** 163)          # n = 6 direct
checker.check('E rationing: 1 chain per 7 minimum-cell segments alive, '
              'per 6 dead (pair route == direct big-int)', bool(e_ok))

# -- F/G: in vivo battery -------------------------------------------------
def v(x):
    return v2(x + 1)


def orbit_to_cycle(x0):
    xs = [x0]
    while xs[-1] != 1:
        xs.append(collatz_t(xs[-1]))
    for _ in range(6):
        xs.append(collatz_t(xs[-1]))
    return xs


f_ok, n_inter, n_chain_seg = True, 0, 0
tel_ok, n_runs = True, 0
lag_mass_total, j_total, c_total, max_lag = 0, 0, 0, 0
for x0 in seeds:
    xs = orbit_to_cycle(x0)
    vso = [v(x) for x in xs]
    d3o = [max(3 * vso[t + k] - 2 * k for k in range(len(xs) - t))
           for t in range(len(xs) - 3)]
    hi = next((t for t, x in enumerate(xs) if x < 41), len(xs))
    coasts = [t for t in range(min(hi, len(d3o))) if d3o[t] == 0]
    run_start, run_o, run_n = None, 0, 0
    for sa, sb in zip(coasts, coasts[1:]):
        lag = sb - sa
        odd = sum(1 for t in range(sa, sb) if xs[t] % 2 == 1)
        max_lag = max(max_lag, lag)
        if lag == 1:
            n_chain_seg += 1
            c_total += 1
            f_ok &= (xs[sb] == xs[sa] // 2)
        else:
            j_total += 1
            lag_mass_total += lag
            if max(vso[sa:sb]) <= 2:                  # cap-2 segment
                n_inter += 1
                f_ok &= (xs[sb] ** 3 * 41 ** (2 * lag - 3) * 2 ** (3 * lag)
                         <= xs[sa] ** 3 * 124 ** (2 * lag - 3))
        # telescope accumulators (all segments in the fenced window)
        if run_start is None:
            run_start = sa
        run_o += odd
        run_n += lag
    if run_start is not None and coasts:
        tel_ok &= (xs[coasts[-1]] * 41 ** run_o * 2 ** run_n
                   <= xs[run_start] * 124 ** run_o)
        n_runs += 1
checker.check('F cubed ceiling at every 41-fenced inter-chain cap-2 '
              'segment; chains exact halvings; telescope on maximal runs',
              f_ok and tel_ok and n_inter > 0 and n_chain_seg > 0
              and n_runs > 0,
              f'{n_inter} cap-2 inter-chain, {n_chain_seg} chains, '
              f'{n_runs} telescope runs')

r_pair = (-3 * lag_mass_total - 3 * c_total, 2 * lag_mass_total - 3 * j_total)
checker.check('G convergent controls: realized reader pair NEGATIVE',
              qt_sign(*r_pair) < 0,
              f'R pair {r_pair}; {c_total} chains, {j_total} inter-chain, '
              f'lag mass {lag_mass_total}, max lag {max_lag}')

sys.exit(checker.finish())
