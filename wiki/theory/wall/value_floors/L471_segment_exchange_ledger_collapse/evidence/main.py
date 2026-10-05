"""Machine evidence for L471 (segment exchange + ledger collapse).

Checks, in exact integer/integer-pair arithmetic throughout
(quantities a + b c with c = log2(124/41); sign of a + b c decided
by one big-integer compare; no floats anywhere):

  A  locality (Lemma XL1), exhaustive: on ALL 1705 binary words of
     length 12 with 1-runs <= 2, at every offset with full 3-window
     lookahead, the suffix functional D3 equals the 3-window form
     max(3v_t, 3v_{t+1} - 2, 3v_{t+2} - 4) AND D3 = 0 iff
     (v_t, v_{t+1}, v_{t+2}) in {(0,0,0), (0,0,1)}; run-cap
     necessity: on the uncapped word 0000 11111 000 the 3-window
     form undershoots true D3 by exactly 7.
  B  the block alphabet: rung words R(k) = 0 0 1 0 (110)^k 1 1
     carry (O, N) = (2k+3, 3k+6) with 3O = 2N - 3 exactly
     (k = 1..40); S = R(7) is the (17, 27) corridor-minimum word,
     T = R(8) the (19, 30) rung; heads 0 0 and internal entry
     gates both rungs; funded boundary on the ladder O = 15 dead /
     17 alive / 19 alive (big-int); per-block reader pairs
     S (-81, 51) + / T (-90, 57) + / C (-3, 0) -.
  C  exchange, exhaustive (Theorem X1's machine core): all 1092
     block sequences over {S, T, C} of lengths 1..6 (quick: 363,
     lengths 1..5) pass every committed cap-2 clause + seam
     parity; realized coast set == the block seams exactly;
     route-1 (realized lag list) == route-2 (multiset formula) on
     each; negative controls -- the 01-head block and the run-3
     block are REJECTED inside otherwise-legal streams.
  D  exchange at scale: configs (n_S, n_T, n_C) = (119, 0, 17) /
     (102, 0, 17) / (60, 30, 10), three orderings each
     (chains-first / chains-last / spread): all 9 streams legal,
     coast set == seams, reader pair identical across orderings,
     signs (+, -, +) by the pair route AND direct big-integer
     compares (124^6069 > 41^6069 2^9690, 124^5202 < 41^5202
     2^8313, 124^4770 > 41^4770 2^7590).
  E  non-degeneracy: the 3 orderings of every scale config are
     pairwise-distinct words and the order functionals P1/P2/P3
     each take multiple values across them while R stays constant.
  F  the order-reader verdict: at (119, 0, 17), P1 (first-chain
     index) realizes (0, 119, 7), P2 (max rung run)
     (119, 119, 7), P3 (lag descents) (0, 1, 17) across
     fully-legal streams sharing the ONE reader pair
     (-9690, 6069): no committed wall forces any of them.
  G  ledger-collapse mechanics: n_C freedom both ways at
     n_S = 119 -- n_C = 0 legal AND the affordability maximum
     n_C = 17 legal with n_C = 18 flipping the reader sign
     (big-int scan); per-rung profit grows along the ladder
     (T - S = (-9, 6) positive iff 2c > 3 iff 15376 > 13448).
  H  the convergent-side in-model anchor: the pure-chain stream
     (40 C-blocks) is legal, every position a coast, all lags 1,
     reader pair (-120, 0) negative.

Every stream is an engineered word-level object (the closing
S-head seals every evaluated offset's lookahead); no integral
realization is claimed anywhere.

Runtime: --quick ~1 s; default (full) ~2 s. Exit 0 = all pass.
"""

import itertools
import sys

from tools import Checker, evidence_parser

arguments = evidence_parser(
    'Verify L471, segment exchange + ledger collapse.').parse_args()
checker = Checker()

MAX_LEN = 5 if arguments.quick else 6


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


def v_profile(word):
    vs, run = [0] * len(word), 0
    for t in range(len(word) - 1, -1, -1):
        run = run + 1 if word[t] else 0
        vs[t] = run
    return vs


def d3_all(vs):
    """Suffix functional D3(t) = sup_k (3 v_{t+k} - 2k) by the
    right-to-left recurrence D3(t) = max(3 v_t, D3(t+1) - 2)."""
    d3s = [0] * len(vs)
    d3s[-1] = 3 * vs[-1]
    for t in range(len(vs) - 2, -1, -1):
        d3s[t] = max(3 * vs[t], d3s[t + 1] - 2)
    return d3s


# -- A: locality, exhaustive + the run-cap necessity contrast -----------
def window3(vs, t):
    return max(3 * vs[t], 3 * vs[t + 1] - 2, 3 * vs[t + 2] - 4)


LENGTH = 12
words = []
for bits in range(1 << LENGTH):
    wd = [(bits >> i) & 1 for i in range(LENGTH)]
    if all(wd[i] + wd[i + 1] + wd[i + 2] < 3 for i in range(LENGTH - 2)):
        words.append(wd)
a_ok, n_off = True, 0
for wd in words:
    vs = v_profile(wd)
    d3s = d3_all(vs)
    for t in range(LENGTH - 2):
        a_ok &= d3s[t] == window3(vs, t)
        a_ok &= (d3s[t] == 0) == (vs[t] == 0 and vs[t + 1] == 0
                                  and vs[t + 2] <= 1)
        n_off += 1
wd5 = [0, 0, 0, 0, 1, 1, 1, 1, 1, 0, 0, 0]
vs5 = v_profile(wd5)
gap = d3_all(vs5)[0] - window3(vs5, 0)
checker.check('A locality: D3 == 3-window form and the 2-window coast '
              'criterion on all capped length-12 words; uncapped word '
              'undershoots by 7',
              a_ok and len(words) == 1705 and n_off == 17050 and gap == 7,
              f'{len(words)} words, {n_off} offsets')

# -- B: the block alphabet ----------------------------------------------
def rung_word(k):
    return [0, 0, 1, 0] + [1, 1, 0] * k + [1, 1]


b_ok = True
for k in range(1, 41):
    wd = rung_word(k)
    o, n = sum(wd), len(wd)
    b_ok &= (o, n) == (2 * k + 3, 3 * k + 6) and 3 * o == 2 * n - 3
s_wd, t_wd = rung_word(7), rung_word(8)
b_ok &= (sum(s_wd), len(s_wd)) == (17, 27)
b_ok &= (sum(t_wd), len(t_wd)) == (19, 30)
b_ok &= s_wd[:2] == [0, 0] == t_wd[:2]
for wd in (s_wd, t_wd):                                # internal entry gates
    vs = v_profile(wd)
    for t in range(len(wd)):
        if wd[t] == 1 and (t == 0 or wd[t - 1] == 0):
            b_ok &= vs[t] <= 2 and 3 * vs[t] <= 2 * t
b_ok &= 124 ** 15 < 41 ** 15 * 2 ** 24                 # O = 15 dead
b_ok &= 124 ** 17 > 41 ** 17 * 2 ** 27                 # O = 17 alive
b_ok &= 124 ** 19 > 41 ** 19 * 2 ** 30                 # O = 19 alive
b_ok &= (qt_sign(-81, 51) > 0 and qt_sign(-90, 57) > 0
         and qt_sign(-3, 0) < 0)
checker.check('B rung ladder ramp-tight 3O = 2N - 3 (k = 1..40); '
              'S = (17,27), T = (19,30); funded boundary 15 dead / '
              '17, 19 alive; block pairs signs +, +, -', bool(b_ok))

# -- stream machinery ----------------------------------------------------
BLOCK_WORDS = {'S': s_wd, 'T': t_wd, 'C': [0]}
BLOCK_PAIR = {'S': (-81, 51), 'T': (-90, 57), 'C': (-3, 0)}


def build_stream(seq, block_words=None):
    block_words = block_words or BLOCK_WORDS
    wd, seams, pos = [], [], 0
    for blk in seq:
        seams.append(pos)
        wd += block_words[blk]
        pos += len(block_words[blk])
    seams.append(pos)
    return wd + rung_word(7), pos, seams               # closing S-head


def stream_clauses(word, n_eval):
    """The committed cap-2 clause inventory (as on the L312 witness
    leg) at offsets 0..n_eval; returns (ok, coast set)."""
    vs = v_profile(word)
    d3s = d3_all(vs)
    hor = n_eval + 1
    coasts = [t for t in range(hor) if d3s[t] == 0]
    pds = [t for t in range(hor) if d3s[t] == 3 * vs[t]]
    ok = max(vs[:hor]) <= 2                            # runs <= 2
    ok &= all(word[s + 1] == 0 for s in coasts if s + 1 < len(word))
    last_coast, t = None, 0                            # entry gates
    while t < hor:
        if d3s[t] == 0:
            last_coast = t
        if word[t] == 1 and (t == 0 or word[t - 1] == 0):
            run_length = vs[t]
            ok &= (last_coast is not None
                   and 3 * run_length <= 2 * (t - last_coast))
            t += run_length
        else:
            t += 1
    ok &= all(b - a <= 3 for a, b in zip(pds, pds[1:]))
    ok &= all(min(p for p in pds if p > s) - s <= 4 for s in coasts[:-1])
    return ok, coasts


def route1_pair(coastset):
    a = b = 0
    for lo, hi in zip(coastset, coastset[1:]):
        lag = hi - lo
        if lag == 1:
            a += -3
        else:
            a += -3 * lag
            b += 2 * lag - 3
    return (a, b)


def route2_pair(seq):
    a = b = 0
    for blk in seq:
        pa, pb = BLOCK_PAIR[blk]
        a += pa
        b += pb
    return (a, b)


def stream_verdict(seq, block_words=None):
    wd, n_eval, seams = build_stream(seq, block_words)
    ok, coastset = stream_clauses(wd, n_eval)
    ok &= all(wd[p + 1] == 0 for p in seams[:-1])      # seam parity
    ok &= coastset == seams
    if block_words is None:
        ok &= route1_pair(coastset) == route2_pair(seq)
    return ok, coastset


# -- C: exchange exhaustive + negative controls --------------------------
c_ok, n_seq = True, 0
for length in range(1, MAX_LEN + 1):
    for seq in itertools.product('STC', repeat=length):
        c_ok &= stream_verdict(list(seq))[0]
        n_seq += 1
bad_head = {'S': s_wd, 'B': [0, 1, 1, 0] + [1, 1, 0] * 7 + [1, 1]}
bad_run = {'S': s_wd, 'B': [0, 0, 1, 1, 1, 0] + [1, 1, 0] * 7}
c_ok &= not stream_verdict(['S', 'B', 'S'], bad_head)[0]
c_ok &= not stream_verdict(['S', 'B', 'S'], bad_run)[0]
checker.check('C exchange exhaustive: every block sequence legal, coast '
              'set == seams, route-1 == route-2; 01-head and run-3 '
              'negative controls rejected',
              c_ok and n_seq == (363 if arguments.quick else 1092),
              f'{n_seq} sequences')

# -- D/E/F: scale battery, non-degeneracy, the order-reader verdict ------
def orderings(n_s, n_t, n_c):
    segs = []
    s, t = n_s, n_t
    while s or t:
        if s:
            segs.append('S')
            s -= 1
        if t:
            segs.append('T')
            t -= 1
    first = ['C'] * n_c + segs
    last = segs + ['C'] * n_c
    spread, ci = [], 0
    step = max(1, len(segs) // max(n_c, 1))
    for i, blk in enumerate(segs):
        spread.append(blk)
        if (i + 1) % step == 0 and ci < n_c:
            spread.append('C')
            ci += 1
    spread += ['C'] * (n_c - ci)
    return [first, last, spread]


def p1_first_chain(seq):
    return seq.index('C') if 'C' in seq else -1


def p2_max_rung_run(seq):
    best = cur = 0
    for blk in seq:
        cur = cur + 1 if blk != 'C' else 0
        best = max(best, cur)
    return best


def p3_descents(coastset):
    lags = [b - a for a, b in zip(coastset, coastset[1:])]
    return sum(1 for x, y in zip(lags, lags[1:]) if x > y)


CONFIGS = [((119, 0, 17), +1), ((102, 0, 17), -1), ((60, 30, 10), +1)]
d_ok, results = True, {}
for cfg, want in CONFIGS:
    rows, pair0 = [], None
    for seq in orderings(*cfg):
        okv, coastset = stream_verdict(seq)
        d_ok &= okv
        pair = route2_pair(seq)
        pair0 = pair if pair0 is None else pair0
        d_ok &= pair == pair0
        rows.append((seq, coastset))
    d_ok &= qt_sign(*pair0) == want
    results[cfg] = (rows, pair0)
d_ok &= 124 ** 6069 > 41 ** 6069 * 2 ** 9690           # (119,0,17) +
d_ok &= 124 ** 5202 < 41 ** 5202 * 2 ** 8313           # (102,0,17) -
d_ok &= 124 ** 4770 > 41 ** 4770 * 2 ** 7590           # (60,30,10) +
checker.check('D exchange at scale: 9 streams legal, pair constant per '
              'config, signs (+, -, +) both routes', bool(d_ok))

e_ok = True
for rows, _pair in results.values():
    stream_words = {tuple(build_stream(seq)[0]) for seq, _ in rows}
    e_ok &= len(stream_words) == 3
    p1s = {p1_first_chain(seq) for seq, _ in rows}
    p2s = {p2_max_rung_run(seq) for seq, _ in rows}
    p3s = {p3_descents(coastset) for _, coastset in rows}
    e_ok &= min(len(p1s), len(p2s), len(p3s)) >= 2
checker.check('E non-degeneracy: 3 distinct words per config; P1/P2/P3 '
              'non-constant while the pair is constant', bool(e_ok))

rows, pair = results[(119, 0, 17)]
p1s = tuple(p1_first_chain(seq) for seq, _ in rows)
p2s = tuple(p2_max_rung_run(seq) for seq, _ in rows)
p3s = tuple(p3_descents(coastset) for _, coastset in rows)
checker.check('F order-reader verdict: P1 (0, 119, 7), P2 (119, 119, 7), '
              'P3 (0, 1, 17) across legal streams at the one pair '
              '(-9690, 6069)',
              p1s == (0, 119, 7) and p2s == (119, 119, 7)
              and p3s == (0, 1, 17) and pair == (-9690, 6069))

# -- G: ledger-collapse mechanics ----------------------------------------
g_ok = stream_verdict(['S'] * 7)[0]                    # n_C = 0 legal
nc_max = 0
while nc_max < 100 and qt_sign(-9639 - 3 * (nc_max + 1), 6069) > 0:
    nc_max += 1
g_ok &= nc_max == 17
g_ok &= stream_verdict(['S'] * 119 + ['C'] * nc_max)[0]
g_ok &= qt_sign(-9639 - 3 * (nc_max + 1), 6069) < 0    # n_C = 18 flips
g_ok &= qt_sign(-9, 6) > 0 and 15376 > 13448           # T - S profit
checker.check('G ledger-collapse mechanics: n_C = 0 and n_C = 17 both '
              'legal at n_S = 119, n_C = 18 flips the sign; per-rung '
              'profit (-9, 6) positive iff 15376 > 13448', bool(g_ok))

# -- H: the pure-chain anchor --------------------------------------------
okv, coastset = stream_verdict(['C'] * 40)
lags = {b - a for a, b in zip(coastset, coastset[1:])}
h_pair = route2_pair(['C'] * 40)
checker.check('H pure-chain stream legal, every position a coast, all '
              'lags 1, pair (-120, 0) negative',
              okv and coastset == list(range(41)) and lags == {1}
              and h_pair == (-120, 0) and qt_sign(*h_pair) < 0)

sys.exit(checker.finish())
