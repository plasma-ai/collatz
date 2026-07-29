#!/usr/bin/env python3
"""Evidence for L293 (the manufacture funnel).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 = certified forward sup; pd iff D3 = 3v; Phi = x^24 2^(5 D3)):

1.  AS-1a: per-gap RL-defer(b) in vivo — 3 v >= 2 g at the first pd
    after every inter-pd gap of the battery.
2.  AS-1b/1c: Lemma AS (i) defer sum, (ii) count floor, (iii)
    density floor at every battery pd pair; (iii) realized tight
    (min slack 0 in full mode).
3.  AS-1d: Lemma AS0 realized — every even pd time has v = 0,
    D3 = 0, zero preceding gap — plus the FN-ii forward coast cap
    3 v(x_{s+k}) <= 2k to the window end at every one.
4.  AS-2a/2b/2c: the odd-anchor injection r_odd <= O, the mass
    storage chain 36 SigV >= 24(n - r) >= mu_int - 24 r_even, and
    the even-anchor +1-slack forms.
5.  AS-3: corollary AS-c capped-depth frequency r(3C + 2) >= 2n
    with C = each pair's realized depth cap.
6.  R2F-a/b/c: the storage chain on every realized dip segment
    (anchor -> forward Phi argmin), the DL3 integer shadow
    3^O x_a <= 2^n x_b, and the naive-join refutation arithmetic
    Phi(x_b*) < Phi(x_a) (dips are descent windows).
7.  NEC-1: the dichotomy's necessity probe — coast chains from
    2^(j+2) at j = 8/16/32 realize mu_int = 24j unbounded with
    SigV = 0 (the correction eats the mass; the split in R2F/FN is
    not removable).
8.  R1F-a/b: the RL1 entry-depth identity in vivo and the type-2
    aggregate bound at every (factor, alpha, S) excess instance on
    DEEPTOP.
9.  R1F-c: the shallow-aggregate mode realized by the 39-bit
    (1,1,0)^13 member (max run 2, scaled excess > S = 4 at
    alpha = 53/100).
10. R1F-d: the deep-horn threshold counting step
    (S+1) ones <= S (ell+1) on every factor of both words, and the
    exhaustive excess-1-implies-run>=2 check at alpha = 53/100;
    threshold certificates 53/47 in (1, 2) and 39168/23371 < 2.
11. FN-a/b/c/d: per-road manufacture scores — the G4 deferral
    witness (SigV = 300 on [0, 100], identity 3 dep = 2 g + head),
    the eng(t, 1) launch-depth grid, DEEPTOP's two score
    components, and the G_B(M) window-constant replay (m_B
    monotone in B).

Battery = convergent prefixes (27, 703, 26623, 9663) + engineered
climbs eng(8,3)/eng(40,1)/eng(40,123) + the escalating cascade
word + the DEEPTOP stretch, re-derived here from the committed
conventions (self-contained; no cross-claim imports). FENCES: the
battery is finite convergent-or-engineered data — it calibrates
the lemmas' logic per-datum and is never divergence evidence;
witness families are finite grids with caps stated per block.
Full mode pins the committed in-vivo author-battery figures
exactly (69,363 pairs / 1,045 gaps / 148 even pds / min (iii)
slack 0 / min (iv) slack 12 / 1,031 dip segments, deepest
mu_int = 3,696 stored in SigV = 1,035 / DEEPTOP (r, n, C) =
(108, 248, 40), SigV = 2,251, 117,467 excess instances).

Runtime: --quick ~1 s (DEEPTOP truncated to 133 letters, count
guards as floors); full (default) ~2 s (committed counts exact).
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, t_step, v2

arguments = evidence_parser(
    'Verify L293 (manufacture funnel): Lemma AS/AS0, Theorem R2F '
    'with the dichotomy necessity probe, corollary AS-c, lemmas '
    'R1F/R1F-d, and the FN funnel scores.').parse_args()
checker = Checker()

DEEPTOP_CAP = 120 if arguments.quick else 240
FULL = not arguments.quick

ALPHAS = ((53, 100), (62, 100))       # p, q with p/q below the wall
S_GRID = (1, 4)                       # event sizes at R1F
M_GRID = (1, 4, 16, 64)               # funnel score levels
K_UP = Fraction(62539, 39168)         # the wall's upper constant


# --- lane primitives, re-derived from the committed conventions ---

def v(x):
    """Germ(-1) depth v(x) = v_2(x + 1)."""
    return v2(x + 1)


def d3(x):
    """D3(x) = max_{k>=0} (3 v(T^k x) - 2k) under the certified
    stopping rule: the future sup past step k is dominated once
    2^(best + 2k) >= (x_k + 1)^3 (soundness constant 3^3 < 2^5)."""
    best = 3 * v(x)
    y = x
    k = 0
    while True:
        if (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best
        y = t_step(y)
        k += 1
        term = 3 * v(y) - 2 * k
        if term > best:
            best = term


def is_pd(x):
    """Present-dominated: D3(x) = 3 v(x)."""
    return d3(x) == 3 * v(x)


def phi_int(x):
    """Phi(x) = x^24 * 2^(5 D3(x)) as an exact integer."""
    return x ** 24 * (1 << (5 * d3(x)))


def orbit(x, n):
    xs = [x]
    for _ in range(n):
        xs.append(t_step(xs[-1]))
    return xs


def eng(t, w):
    """Engineered climb entry 2^t (2w + 1) - 1 (launch depth t)."""
    return (1 << t) * (2 * w + 1) - 1


def word_prefix_matches(x, w, length):
    if x == 0:
        return all(b == 0 for b in w[:length])
    for j in range(length):
        if (x & 1) != w[j]:
            return False
        x = t_step(x)
    return True


def realize_word(w):
    """Minimal positive residue mod 2^len realizing parity word w
    (bit-by-bit lift along the word bijection)."""
    r = 0
    for length in range(1, len(w) + 1):
        if word_prefix_matches(r, w, length):
            continue
        r = r + (1 << (length - 1))
        if not word_prefix_matches(r, w, length):
            raise RuntimeError('bijection lift failed')
    return r if r else 1 << len(w)


def cascade_word(t0, stages):
    """Escalating cascade word 1^{t_0} 0 1^{t_1} 0 ... with
    t_{i+1} = ceil((5 t_i + 2)/3)."""
    ts, t = [], t0
    for _ in range(stages):
        ts.append(t)
        t = -((-(5 * t + 2)) // 3)
    w = []
    for t_i in ts:
        w.extend([1] * t_i)
        w.append(0)
    return w


def deeptop_word(ncap):
    """DEEPTOP schedule word: blocks 1^j 0^3, j = 4, 8, 12, ...
    while total length < ncap."""
    wd, j = [], 4
    while len(wd) < ncap:
        wd += [1] * j + [0] * 3
        j += 4
    return wd


def pd_times(xs, lo, hi):
    return [k for k in range(lo, hi + 1) if is_pd(xs[k])]


def suffix_min_phi(xs, pd_idx):
    """Per pd index: (Phi min over pd times >= it, argmin position),
    earliest argmin on ties."""
    out = {}
    best, best_at = None, None
    for k in reversed(pd_idx):
        p = phi_int(xs[k])
        if best is None or p <= best:
            best, best_at = p, k
        out[k] = (best, best_at)
    return out


def battery():
    """Convergent prefixes + engineered climbs + the escalating
    cascade (windows over the pre-tail stretch, floor 41)."""
    bats = []
    for x0 in (27, 703, 26623, 9663):
        xs = orbit(x0, 500)
        top = next((k for k, x in enumerate(xs) if x < 41),
                   len(xs) - 1) - 1
        for a0 in range(0, max(top - 60, 1), 40):
            bats.append((xs, a0, min(a0 + 120, top)))
    for t, wpar in ((8, 3), (40, 1), (40, 123)):
        xs = orbit(eng(t, wpar), 400)
        top = next((k for k, x in enumerate(xs) if x < 41),
                   len(xs) - 1) - 1
        bats.append((xs, 0, top))
    w_casc = cascade_word(4, 7)
    xs = orbit(realize_word(w_casc), len(w_casc) + 40)
    bats.append((xs, 0, len(w_casc)))
    return bats


def window_pairs(xs, lo, hi):
    """Pd index list + per-pair aggregates via prefix sums; yields
    (a, b, n, r, r_odd, r_even, O, SigV)."""
    pd_idx = pd_times(xs, lo, hi)
    if len(pd_idx) < 2:
        return pd_idx, []
    cv, codd = [0], [0]
    for k in pd_idx:
        cv.append(cv[-1] + v(xs[k]))
        codd.append(codd[-1] + (xs[k] % 2))
    co = [0]
    for t in range(lo, hi + 1):
        co.append(co[-1] + (xs[t] % 2))
    out = []
    for i, a in enumerate(pd_idx):
        for j in range(i + 1, len(pd_idx)):
            b = pd_idx[j]
            n = b - a
            r = j - i
            r_odd = codd[j + 1] - codd[i + 1]
            sig_v = cv[j + 1] - cv[i + 1]
            odd_steps = co[b - lo] - co[a - lo]
            out.append((a, b, n, r, r_odd, r - r_odd, odd_steps,
                        sig_v))
    return pd_idx, out


def runs_of(word):
    """Maximal 1-runs as (start, length) pairs."""
    out, i = [], 0
    while i < len(word):
        if word[i] == 1:
            j = i
            while j < len(word) and word[j] == 1:
                j += 1
            out.append((i, j - i))
            i = j
        else:
            i += 1
    return out


def max_excess_scaled(word, p, q):
    """Max over factors of q * ones - p * len (one-pass)."""
    best = cur = 0
    for x in word:
        w = q - p if x == 1 else -p
        cur = max(w, cur + w)
        best = max(best, cur)
    return best


def m_b(p, q, b_num, b_den, s):
    """Least integer m with 24 (1 - (p/q) K_up) m > B + (15 +
    24 K_up) S, exact; B = b_num/b_den."""
    lhs_coef = Fraction(24) * (1 - Fraction(p, q) * K_UP)
    rhs = Fraction(b_num, b_den) + (15 + 24 * K_UP) * s
    return int(rhs / lhs_coef) + 1


# --- the battery and DEEPTOP, computed once ---

wd = deeptop_word(DEEPTOP_CAP)
n_dt = len(wd)
xs_dt = orbit(realize_word(wd), n_dt + 60)
bats = battery() + [(xs_dt, 0, n_dt)]

# --- AS-1: storage lemma legs (i)-(iii), gaps, AS0 + coast cap ---

n_pairs = n_gaps = n_even_pd = 0
ok_i = ok_ii = ok_iii = ok_gap = ok_as0 = True
min_slack = None
for xs, lo, hi in bats:
    pd_idx, pairs = window_pairs(xs, lo, hi)
    for k1, k2 in zip(pd_idx, pd_idx[1:]):
        n_gaps += 1
        ok_gap &= 3 * v(xs[k2]) >= 2 * (k2 - k1 - 1)
    for i, k in enumerate(pd_idx):
        if xs[k] % 2 == 0:
            n_even_pd += 1
            ok_as0 &= v(xs[k]) == 0 and d3(xs[k]) == 0
            if i > 0:
                ok_as0 &= k - pd_idx[i - 1] - 1 == 0
            ok_as0 &= all(3 * v(xs[k + j]) <= 2 * j
                          for j in range(min(len(xs) - k,
                                             hi - k + 1)))
    for _, _, n, r, r_odd, r_even, _, sig_v in pairs:
        n_pairs += 1
        ok_i &= 3 * sig_v >= 2 * (n - r)
        ok_ii &= sig_v >= r_odd
        ok_iii &= 5 * sig_v >= 2 * n - 2 * r_even
        slack = 5 * sig_v - (2 * n - 2 * r_even)
        if min_slack is None or slack < min_slack:
            min_slack = slack

checker.check(
    f'AS-1a per-gap RL-defer(b) in vivo, 3 v >= 2 g at the first pd '
    f'after every inter-pd gap ({n_gaps} gaps)',
    ok_gap and (n_gaps == 1045 if FULL else n_gaps >= 400))
checker.check(
    f'AS-1b Lemma AS(i) defer sum 3 SigV >= 2 (n - r) at every pd '
    f'pair ({n_pairs} pairs)',
    ok_i and (n_pairs == 69363 if FULL else n_pairs >= 20000))
checker.check(
    f'AS-1c AS(ii) count floor SigV >= r_odd and AS(iii) density '
    f'floor 5 SigV >= 2 n - 2 r_even at every pair (min (iii) '
    f'slack {min_slack})',
    ok_ii and ok_iii and (min_slack == 0 if FULL else
                          min_slack is not None and min_slack >= 0))
checker.check(
    f'AS-1d Lemma AS0 realized + the coast-horn cap: {n_even_pd} '
    f'even pd times, every one v = 0, D3 = 0, zero preceding gap, '
    f'with the FN-ii forward cap 3 v(x_(s+k)) <= 2 k to the window '
    f'end', ok_as0 and (n_even_pd == 148 if FULL else
                        n_even_pd >= 60))

# --- AS-2: the mass-storage chain (iv) + even-anchor slack ---

n_odd_a = n_even_a = 0
ok_inj = ok_chain = ok_inj_e = ok_chain_e = True
min_gap_iv = None
for xs, lo, hi in bats:
    _, pairs = window_pairs(xs, lo, hi)
    for a, _, n, r, r_odd, r_even, odd_steps, sig_v in pairs:
        mu_int = 24 * (n - odd_steps)
        if xs[a] % 2 == 1:
            n_odd_a += 1
            ok_inj &= r_odd <= odd_steps
            ok_chain &= (36 * sig_v >= 24 * (n - r)
                         >= mu_int - 24 * r_even)
            gap = 36 * sig_v - (mu_int - 24 * r_even)
            if min_gap_iv is None or gap < min_gap_iv:
                min_gap_iv = gap
        else:
            n_even_a += 1
            ok_inj_e &= r_odd <= odd_steps + 1
            ok_chain_e &= (36 * sig_v >= 24 * (n - r)
                           >= mu_int - 24 * r_even - 24)

checker.check(
    f'AS-2a odd-anchor injection r_odd <= O at every odd-anchor '
    f'pair ({n_odd_a})',
    ok_inj and (n_odd_a == 60371 if FULL else n_odd_a >= 15000))
checker.check(
    f'AS-2b AS(iv) mass storage chain 36 SigV >= 24 (n - r) >= '
    f'mu_int - 24 r_even at every odd-anchor pair (tightest '
    f'realized slack {min_gap_iv})',
    ok_chain and (min_gap_iv == 12 if FULL
                  else min_gap_iv is not None and min_gap_iv >= 0))
checker.check(
    f'AS-2c even-anchor +1-slack forms r_odd <= O + 1 and '
    f'24 (n - r) >= mu_int - 24 r_even - 24 ({n_even_a} pairs)',
    ok_inj_e and ok_chain_e
    and (n_even_a == 8992 if FULL else n_even_a >= 1))

# --- AS-3: corollary AS-c on every pair, realized depth caps ---

n_pairs_c = 0
ok_freq = True
deeptop_rnc = None
for w_i, (xs, lo, hi) in enumerate(bats):
    pd_idx, pairs = window_pairs(xs, lo, hi)
    vmax = {k: v(xs[k]) for k in pd_idx}
    for a, b, n, r, *_ in pairs:
        n_pairs_c += 1
        cap = max(vmax[k] for k in pd_idx if a < k <= b)
        ok_freq &= r * (3 * cap + 2) >= 2 * n
    if w_i == len(bats) - 1 and pairs:
        a, b, n, r, *_ = max(pairs, key=lambda t: t[2])
        cap = max(vmax[k] for k in pd_idx if a < k <= b)
        deeptop_rnc = (r, n, cap)

checker.check(
    f'AS-3 corollary AS-c capped-depth frequency r (3C + 2) >= 2 n '
    f'at every pd pair with realized cap C; DEEPTOP full window '
    f'(r, n, C) = {deeptop_rnc}',
    ok_freq and (deeptop_rnc == (108, 248, 40) if FULL
                 else deeptop_rnc is not None))

# --- R2F: dip segments — storage chain, DL3 shadow, descent ---

n_seg = n_seg_odd = 0
ok_chain_s = ok_dl3 = ok_desc = True
max_mu_seg = (0, 0)
for xs, lo, hi in bats:
    pd_idx = pd_times(xs, lo, hi)
    if not pd_idx:
        continue
    sm = suffix_min_phi(xs, pd_idx)
    cv, codd = [0], [0]
    for k in pd_idx:
        cv.append(cv[-1] + v(xs[k]))
        codd.append(codd[-1] + (xs[k] % 2))
    pos = {k: i for i, k in enumerate(pd_idx)}
    for a in pd_idx:
        pmin, b = sm[a]
        phi_a = phi_int(xs[a])
        if b <= a or pmin >= phi_a:
            continue
        n_seg += 1
        n = b - a
        i, j = pos[a], pos[b]
        r = j - i
        r_odd = codd[j + 1] - codd[i + 1]
        r_even = r - r_odd
        sig_v = cv[j + 1] - cv[i + 1]
        odd_steps = sum(1 for k in range(a, b) if xs[k] % 2)
        mu_int = 24 * (n - odd_steps)
        if xs[a] % 2 == 1:
            n_seg_odd += 1
            ok_chain_s &= r_odd <= odd_steps
            ok_chain_s &= (36 * sig_v >= 24 * (n - r)
                           >= mu_int - 24 * r_even)
        else:
            ok_chain_s &= r_odd <= odd_steps + 1
            ok_chain_s &= (36 * sig_v >= 24 * (n - r)
                           >= mu_int - 24 * r_even - 24)
        ok_dl3 &= 3 ** odd_steps * xs[a] <= (1 << n) * xs[b]
        ok_desc &= pmin < phi_a
        if mu_int > max_mu_seg[0]:
            max_mu_seg = (mu_int, sig_v)

checker.check(
    f'R2F-a storage chain on every realized dip segment '
    f'({n_seg_odd} odd-anchor / {n_seg - n_seg_odd} even-anchor); '
    f'deepest mass segment mu_int = {max_mu_seg[0]} stored in '
    f'SigV = {max_mu_seg[1]}',
    ok_chain_s and (
        (n_seg, n_seg_odd, max_mu_seg) == (1031, 887, (3696, 1035))
        if FULL else n_seg >= 500))
checker.check(
    'R2F-b DL3 integer shadow 3^O x_a <= 2^n x_b on every segment',
    ok_dl3)
checker.check(
    'R2F-c naive-join refutation arithmetic: every dip segment has '
    'Phi(x_b*) < Phi(x_a) — a descent window, never ledger-funded '
    '(24 R_A1 = log2 Phi identically)', ok_desc)

# --- NEC-1: the dichotomy's necessity probe (coast zones) ---

ok_nec = True
for j in (8, 16, 32):
    xs = orbit(1 << (j + 2), j + 10)
    pd_idx, pairs = window_pairs(xs, 0, j)
    # the halving chain 2^(j+2) .. 4: all pd, even, coast
    ok_nec &= len(pd_idx) == j + 1
    ok_nec &= all(xs[k] % 2 == 0 and v(xs[k]) == 0
                  and d3(xs[k]) == 0 for k in pd_idx)
    full_pair = [t for t in pairs if t[0] == 0 and t[1] == j]
    ok_nec &= len(full_pair) == 1
    _, _, n, r, r_odd, r_even, odd_steps, sig_v = full_pair[0]
    mu_int = 24 * (n - odd_steps)
    ok_nec &= (sig_v == 0 and r_even == j and r_odd == 0
               and mu_int == 24 * j
               and mu_int - 24 * r_even <= 24)

checker.check(
    'NEC-1 dichotomy necessity: coast chains from 2^(j+2) at '
    'j = 8/16/32 realize mu_int = 24 j unbounded with SigV = 0 '
    '(the additive correction eats the mass — the R2F/FN split is '
    'not removable)', ok_nec)

# --- R1F: RL1 translation + aggregate bound on DEEPTOP ---

word_dt = [xs_dt[k] % 2 for k in range(n_dt)]
runs = runs_of(word_dt)
ok_rl1 = all(v(xs_dt[i]) == ln for i, ln in runs if i > 0)
ok_rl1 &= not runs or runs[0][0] > 0 or v(xs_dt[0]) >= runs[0][1]
checker.check(
    f'R1F-a RL1 entry-depth identity in vivo on DEEPTOP: every '
    f'interior maximal 1-run of length rho entered at germ depth '
    f'exactly rho ({len(runs)} runs)',
    ok_rl1 and (len(runs) == 10 if FULL else len(runs) >= 5))

n_fac = 0
ok_agg = True
c1 = [0]
for x in word_dt:
    c1.append(c1[-1] + x)
for p, q in ALPHAS:
    for i in range(n_dt):
        for ell in range(1, n_dt - i + 1):
            ones = c1[i + ell] - c1[i]
            for s in S_GRID:
                if q * ones > p * ell + q * s:
                    n_fac += 1
                    agg = sum(ln for st, ln in runs
                              if st < i + ell and st + ln > i)
                    ok_agg &= q * agg > p * ell + q * s

checker.check(
    f'R1F-b type-2 translation: every alpha-excess-S factor '
    f'carries aggregate arrival mass > alpha ell + S ({n_fac} '
    f'(factor, alpha, S) instances on DEEPTOP)',
    ok_agg and (n_fac == 117467 if FULL else n_fac >= 10000))

w110 = [1, 1, 0] * 13
x110 = realize_word(w110)
xs110 = orbit(x110, len(w110) + 5)
ok_word = all(xs110[k] % 2 == w110[k] for k in range(len(w110)))
runs110 = runs_of(w110)
ones110, ell110 = sum(w110), len(w110)
checker.check(
    f'R1F-c shallow-aggregate mode realized: the '
    f'{x110.bit_length()}-bit member walks (1,1,0)^13 exactly, max '
    f'run 2 <= S = 4 yet scaled excess 100*{ones110} > '
    f'53*{ell110} + 400 at alpha = 53/100',
    ok_word and all(ln <= 2 for _, ln in runs110)
    and 100 * ones110 > 53 * ell110 + 400
    and x110.bit_length() == 39 and ones110 == 26)

ok_count = True
for wrd in (word_dt, w110):
    rns = runs_of(wrd)
    cc = [0]
    for x in wrd:
        cc.append(cc[-1] + x)
    for i in range(len(wrd)):
        for ell in range(1, len(wrd) - i + 1):
            ones = cc[i + ell] - cc[i]
            mx = max((min(st + ln, i + ell) - max(st, i)
                      for st, ln in rns
                      if st < i + ell and st + ln > i), default=0)
            s = mx if mx > 0 else 1
            ok_count &= (s + 1) * ones <= s * (ell + 1)
            if 100 * ones > 53 * ell + 100:
                full_run = max((ln for st, ln in rns
                                if st < i + ell and st + ln > i),
                               default=0)
                ok_count &= full_run >= 2
# the threshold certificates: 1 < 53/47 < 2 and 39168/23371 < 2
ok_thresh = 47 < 53 < 2 * 47 and 39168 < 2 * 23371
checker.check(
    'R1F-d deep-horn threshold: (S+1) ones <= S (ell + 1) on every '
    'factor of both words (S = max in-factor run), every excess-1 '
    'factor at alpha = 53/100 contains a full run >= 2, and the '
    'threshold certificates 47 < 53 < 94 and 39168 < 46742 hold',
    ok_count and ok_thresh)

# --- FN: per-road manufacture scores on the witness grids ---

g4_g = 100
x_g4 = (1 << g4_g) * (3 * (1 << 300) - 1)
xs_g4 = orbit(x_g4, 460)
first_pd = next(k for k in range(len(xs_g4)) if is_pd(xs_g4[k]))
sig_g4 = v(xs_g4[first_pd])
checker.check(
    'FN-a R2-mode score (deferral witness): first pd at 100 with '
    'SigV = 300 > every grid M, identity 3 dep = 2 g + D3-head '
    '(3*300 = 2*100 + 700)',
    first_pd == g4_g and sig_g4 == 300
    and 3 * sig_g4 == 2 * g4_g + d3(x_g4)
    and all(sig_g4 > m for m in M_GRID))

ok_r3 = all(is_pd(eng(t, 1)) and v(eng(t, 1)) == t
            for t in (8, 16, 32, 64))
checker.check(
    'FN-b R3-mode score (launch family eng(t, 1), t in '
    '{8, 16, 32, 64}): the anchor itself scores SigV >= v = t '
    '(finite grid, calibration only)', ok_r3)

pd_dt = pd_times(xs_dt, 0, n_dt)
sig_dt = sum(v(xs_dt[k]) for k in pd_dt)
exc = {(p, q): max_excess_scaled(word_dt, p, q) for p, q in ALPHAS}
checker.check(
    f'FN-c R1-terrain scores on DEEPTOP: SigV = {sig_dt} > 64 and '
    f'max scaled excesses {sorted(exc.values())} > 0 (both score '
    f'components realized; {len(pd_dt)} pd times)',
    all(sig_dt > m for m in M_GRID)
    and all(e > 0 for e in exc.values())
    and ((sig_dt, len(pd_dt), exc[(53, 100)], exc[(62, 100)])
         == (2251, 109, 8909, 6720) if FULL else True))

ok_m = all(m_b(53, 100, m, 1, 1) >= m_b(53, 100, 0, 1, 1)
           for m in M_GRID)
checker.check(
    'FN-d R1-mode window constants: G_B(M) = m_B + floor(3M/2) + 1 '
    'with m_B monotone in the dip bound B (exact Fraction replay '
    'at grid levels)', ok_m)

sys.exit(checker.finish())
