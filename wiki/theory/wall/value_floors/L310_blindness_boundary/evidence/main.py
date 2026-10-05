"""Machine evidence for L310 (blindness boundary).

Checks, in exact integer arithmetic throughout:

  A  battery + coast anchors: documented convergent battery
     (T-orbits of 27, 703, 26623, 9663 run to 1; 41-fenced
     windows); every coast has v = 0, even value, even successor.
  B  cone-data collapse in vivo: Q = 2g exactly (and > 0) at every
     realized coast pair; discriminating contrast: consecutive
     non-coast pd pairs carry depth increments (dv != 0 realized).
  C  window localization exact: w(M) = ceil(3M/2) - 1 for
     M = 1..12 -- the cap kills every k > w(M), and the boundary
     word defeats the (w(M)-1)-window.
  D  window localization exhaustive: both-boolean equality (full
     D3 = 0 vs w(M)-window quiet) over all 66,297 capped depth
     words at M <= 3, horizon w + 3.
  E  value-exact cap-2 form: D3 == max(3v_t, 3v_{t+1}-2,
     3v_{t+2}-4) and the coast criterion at every full-lookahead
     offset of all 1,705 run-capped length-12 parity words;
     run-cap necessity: the uncapped word 000011111000 undershoots
     by exactly 7.
  F  localization in vivo: D3 = 0 iff w(M_t)-window quiet at every
     41-fenced battery index (M_t = realized in-array future cap).
  G  class-C structural constancy: the odd part is constant along
     every maximal halving run of the battery.

Battery note: the battery is calibration apparatus, chosen
transparent here (four classic high-flyer orbits, full to 1);
realized counts are battery-relative and reported in details. The
word censuses (66,297 capped depth words; 1,705 x 10 offsets) are
battery-free and exact. Any battery built on the same definitions
must reproduce blocks A/B/F/G verbatim; only the realized counts
differ.

Runtime: --quick ~0.5 s; default (full) ~1 s. Exit 0 = all pass.
"""

import sys
from itertools import product

from tools import Checker, evidence_parser, v2
from tools.core.maps import collatz_t

arguments = evidence_parser('Verify L310, the blindness boundary.').parse_args()
checker = Checker()

SEEDS_FULL = (27, 703, 26623, 9663)
SEEDS_QUICK = (27, 703)
seeds = SEEDS_QUICK if arguments.quick else SEEDS_FULL


def v(x):
    return v2(x + 1)


def orbit_to_cycle(x0):
    """T-orbit from x0 until 1 is reached, extended 6 steps into the
    1 -> 2 -> 1 cycle so D3 is exact at every index <= len - 4."""
    xs = [x0]
    while xs[-1] != 1:
        xs.append(collatz_t(xs[-1]))
    for _ in range(6):
        xs.append(collatz_t(xs[-1]))
    return xs


def d3_array(xs):
    """Exact D3 at indices t <= len(xs) - 4: beyond-array terms sit in
    the 1 -> 2 cycle (v <= 1), so 3v - 2k <= 3 - 2k < 0 for k >= 2."""
    vs = [v(x) for x in xs]
    out = []
    for t in range(len(xs) - 3):
        out.append(max(3 * vs[t + k] - 2 * k for k in range(len(xs) - t)))
    return vs, out


def fence41(xs):
    """Indices before the first value < 41 (the 41-fenced window)."""
    for t, x in enumerate(xs):
        if x < 41:
            return t
    return len(xs)


battery = []
for x0 in seeds:
    xs = orbit_to_cycle(x0)
    vs, d3s = d3_array(xs)
    battery.append((x0, xs, vs, d3s, fence41(xs)))

# -- A: coast anchors --------------------------------------------------
coasts_ok, n_coasts = True, 0
for x0, xs, vs, d3s, hi in battery:
    for t in range(min(hi, len(d3s))):
        if d3s[t] == 0:
            n_coasts += 1
            coasts_ok &= (vs[t] == 0 and xs[t] % 2 == 0
                          and xs[t + 1] % 2 == 0)
checker.check('A every realized coast: v = 0, even value, even successor',
              coasts_ok and n_coasts > 0, f'{n_coasts} coasts realized')

# -- B: the collapse + the discriminating contrast ---------------------
q_ok, n_pairs = True, 0
dv_nonzero, n_pdpairs = 0, 0
for x0, xs, vs, d3s, hi in battery:
    window = range(min(hi, len(d3s)))
    coast_ts = [t for t in window if d3s[t] == 0]
    for i, si in enumerate(coast_ts):
        for sj in coast_ts[i + 1:]:
            g = sj - si
            q_ok &= (2 * g - 3 * (vs[sj] - vs[si]) == 2 * g > 0)
            n_pairs += 1
    pd_ts = [t for t in window if d3s[t] == 3 * vs[t] and d3s[t] > 0]
    for ta, tb in zip(pd_ts, pd_ts[1:]):
        n_pdpairs += 1
        dv_nonzero += (vs[tb] - vs[ta] != 0)
checker.check('B collapse: Q = 2 x lag exactly (> 0) at every coast pair',
              q_ok and n_pairs > 0, f'{n_pairs} coast pairs')
checker.check('B contrast: non-coast pd pairs carry depth increments',
              0 < dv_nonzero <= n_pdpairs,
              f'{dv_nonzero} of {n_pdpairs} consecutive pairs with dv != 0')

# -- C: w(M) exact, M = 1..12 ------------------------------------------
wl_ok = True
for M in range(1, 13):
    w = -(-3 * M // 2) - 1
    wl_ok &= all(3 * M - 2 * k <= 0 for k in range(w + 1, w + 60))
    wl_ok &= (3 * M - 2 * w) in (1, 2)
checker.check('C w(M) = ceil(3M/2) - 1 exact and minimal, M = 1..12', wl_ok)

# -- D: exhaustive both-boolean equality at M <= 3 ---------------------
d_ok, n_words = True, 0
for M in (1, 2, 3):
    w = -(-3 * M // 2) - 1
    length = w + 4                       # horizon w + 3
    for word in product(range(M + 1), repeat=length):
        n_words += 1
        full_quiet = all(3 * word[k] - 2 * k <= 0 for k in range(length))
        win_quiet = all(3 * word[k] - 2 * k <= 0 for k in range(w + 1))
        d_ok &= (full_quiet == win_quiet)
checker.check('D exhaustive: full-horizon quiet == w(M)-window quiet on '
              'all 66,297 capped depth words at M <= 3',
              d_ok and n_words == 66297, f'{n_words} words')

# -- E: value-exact cap-2 form on run-capped parity words --------------
def v_profile(word):
    vs, run = [0] * len(word), 0
    for t in range(len(word) - 1, -1, -1):
        run = run + 1 if word[t] else 0
        vs[t] = run
    return vs


def capped_words(length):
    for word in product((0, 1), repeat=length):
        run, ok = 0, True
        for b in word:
            run = run + 1 if b else 0
            if run > 2:
                ok = False
                break
        if ok:
            yield word


e_ok, n_capped, n_offsets = True, 0, 0
for word in capped_words(12):
    n_capped += 1
    vs = v_profile(word)
    for t in range(10):                  # t + 2 <= 11: full 3-window
        n_offsets += 1
        full = max(3 * vs[t + k] - 2 * k for k in range(12 - t))
        win3 = max(3 * vs[t], 3 * vs[t + 1] - 2, 3 * vs[t + 2] - 4)
        e_ok &= (full == win3)
        e_ok &= ((full == 0)
                 == ((vs[t], vs[t + 1], vs[t + 2]) in ((0, 0, 0), (0, 0, 1))))
uncapped = v_profile((0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0))
full0 = max(3 * uncapped[k] - 2 * k for k in range(12))
win30 = max(3 * uncapped[0], 3 * uncapped[1] - 2, 3 * uncapped[2] - 4)
checker.check('E value-exact cap-2 form + coast criterion on all 1,705 '
              'run-capped length-12 words x 10 offsets',
              e_ok and n_capped == 1705 and n_offsets == 17050,
              f'{n_capped} words, {n_offsets} offsets')
checker.check('E run-cap necessity: uncapped 000011111000 undershoots by 7',
              full0 - win30 == 7 and full0 == 7)

# -- F: localization in vivo -------------------------------------------
f_ok, n_invivo = True, 0
for x0, xs, vs, d3s, hi in battery:
    for t in range(min(hi, len(d3s))):
        m_t = max(vs[t:])                # realized in-array future cap
        w = -(-3 * m_t // 2) - 1 if m_t else 0
        if t + w >= len(d3s):
            continue                     # horizon fence
        win_quiet = all(3 * vs[t + k] - 2 * k <= 0 for k in range(w + 1))
        f_ok &= ((d3s[t] == 0) == win_quiet)
        n_invivo += 1
checker.check('F in vivo: D3 = 0 iff w(M_t)-window quiet at every fenced '
              'battery index', f_ok and n_invivo > 0, f'{n_invivo} indices')

# -- G: class-C structural constancy -----------------------------------
g_ok, n_runs = True, 0
for x0, xs, vs, d3s, hi in battery:
    t = 0
    while t < hi:
        if xs[t] % 2 == 0:
            odd_parts = set()
            while t < hi and xs[t] % 2 == 0:
                odd_parts.add(xs[t] >> v2(xs[t]))
                t += 1
            g_ok &= (len(odd_parts) == 1)
            n_runs += 1
        else:
            t += 1
checker.check('G odd part constant along every maximal halving run',
              g_ok and n_runs > 0, f'{n_runs} runs')

sys.exit(checker.finish())
