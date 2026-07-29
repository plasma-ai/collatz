#!/usr/bin/env python3
"""Evidence for L295 (the flat-return ledger).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 = certified forward sup; pd iff D3 = 3v; coast = pd with D3 = 0
= even pd; segment = window between consecutive coasts):

1.  FR0-a/b/c: the future-quiet certificate BOTH directions — the
    cone 3 v(x_{s+k}) <= 2k to array end at every orbit-deduped
    battery coast (128 in full mode), the CONVERSE violating-k
    witness at every windowed D3 > 0 point (1,517, zero horizon
    skips), and the boundary-tightness census (20 coasts attain
    3v = 2k at some k >= 1).
2.  FR1-a/b/c: D3 = 0 at both endpoints + the OL2 integer ledger
    identity at every realized segment (121); the funded-density
    integer form 41^O 2^N <= 124^O at every funded 41-fenced
    segment (5, zero fence skips); NEGATIVE CONTROL — all 116
    unfunded segments VIOLATE the form (the check can fail).
3.  FR2-a/b: RL1 replay on the segment machinery (run length =
    entry depth at all 221 interior runs) and the exact
    display-constant case tables (floor(2k/3) <= M <=>
    2k <= 3M + 2; 3v >= 2g and v <= M imply g <= floor(3M/2);
    exhaustive M < 60, k, g < 200).
4.  FR2-c: the RUN-ENTRY LEMMA — the cone algebra 5k - c <= 5i
    forbids any earlier in-run odd point, exhaustive k < 5000; in
    vivo the first pd after every chain exit (71) is an ODD RUN
    ENTRY with run length floor(2k/3) exactly, zero skips.
5.  FR3-a/b/c/d: the run-cap density O(M_seg + 1) <= M_seg N at
    all 121 segments; the corridor boundary certificates 124 < 164
    (M = 1 EMPTY) and 15376 > 13448 (M = 2 NONEMPTY); the in-vivo
    corridor (5 funded rows, min max-run 4 — the M = 2 aliveness
    is certificate-level, not claimed realized in natural data;
    ZERO funded rows with max run <= 1); the synthetic M = 1 kill
    124^O < 41^O 2^N for ALL O <= N/2, N <= 400 (word-level
    arithmetic, no realization claim).
6.  FR-c: the corollary certificate 62 < 82 = 2 * 41.

Executed legs: 14 strict PASS, exit 0. (A superseded earlier
display said "15 checks" by a sub-leg miscount; the executed-leg
count is primary.)

Battery = the same census battery as L293/L294 (re-derived here
from the committed conventions; self-contained, no cross-claim
imports). FENCES: the battery is finite convergent-or-engineered
data — calibration, never divergence evidence; converse witnesses
and segment scans are horizon-fenced with skips counted; synthetic
word legs are word-level arithmetic only. Full mode pins the
committed in-vivo author-battery figures exactly (128 coasts /
1,517 D3 > 0 points / 20 boundary hits / 121 segments / 5 funded /
116 violating unfunded / 221 interior runs / 71 chain exits).

The five realized (19, 30) witnesses of the claim page's addendum
are replayed by verify/main.py (independent leg, T + D3
only).

Runtime: --quick ~1 s (DEEPTOP truncated to 120 letters, count
guards as floors); full (default) ~1.2 s (committed counts exact).
"""

import sys

from tools import Checker, evidence_parser, t_step, v2

arguments = evidence_parser(
    'Verify L295 (flat-return ledger): FR0 both directions, the '
    'subsidy-free segment ledger with the funded-density form, the '
    'bounded-alphabet bookkeeping with the run-entry lemma, the '
    'density corridor with its integer certificates, and FR-c.'
).parse_args()
checker = Checker()

DEEPTOP_CAP = 120 if arguments.quick else 240
FULL = not arguments.quick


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


def dedup_orbits(bats):
    """(xs, top) per distinct orbit: top = last battery-window
    index seen for that orbit (the certified region)."""
    seen = {}
    for xs, _, hi in bats:
        key = id(xs)
        if key not in seen:
            seen[key] = [xs, hi]
        else:
            seen[key][1] = max(seen[key][1], hi)
    return [(xs, top) for xs, top in seen.values()]


# --- segment machinery under test ---

def pin_v(k):
    """CP1's closed form floor(2k/3)."""
    return (2 * k) // 3


def coast_times(xs, top):
    """Coast = even pd time (AS0: even pd <=> D3 = 0)."""
    return [k for k in range(0, top + 1)
            if xs[k] % 2 == 0 and is_pd(xs[k])]


def segments(xs, top):
    """Consecutive-coast windows [(s, e), ...] inside the
    certified region."""
    cs = coast_times(xs, top)
    return [(cs[i], cs[i + 1]) for i in range(len(cs) - 1)]


def seg_stats(xs, s, e):
    """(N, O, runs, minodd) for the window [s, e); runs = maximal
    1-runs as (entry_index, length)."""
    n_steps = e - s
    odd = sum(1 for j in range(s, e) if xs[j] % 2 == 1)
    runs, j = [], s
    while j < e:
        if xs[j] % 2 == 1:
            a = j
            while j < e and xs[j] % 2 == 1:
                j += 1
            runs.append((a, j - a))
        else:
            j += 1
    minodd = min((xs[j] for j in range(s, e) if xs[j] % 2 == 1),
                 default=None)
    return n_steps, odd, runs, minodd


# --- the battery and DEEPTOP, computed once ---

wd = deeptop_word(DEEPTOP_CAP)
n_dt = len(wd)
xs_dt = orbit(realize_word(wd), n_dt + 60)
bats = battery() + [(xs_dt, 0, n_dt)]
orbs = dedup_orbits(bats)

# --- FR0: the certificate, both directions + boundary census ---

n_coast = n_pos = n_skip0 = eq_wit = 0
ok_cone = True
for xs, top in orbs:
    for t in range(0, top + 1):
        if xs[t] % 2 == 0 and is_pd(xs[t]):
            n_coast += 1
            ok_cone &= all(3 * v(xs[t + k]) <= 2 * k
                           for k in range(0, len(xs) - t))
            eq_wit += any(k >= 1 and 3 * v(xs[t + k]) == 2 * k
                          for k in range(0, len(xs) - t))
        elif d3(xs[t]) > 0:
            n_pos += 1
            if not any(3 * v(xs[t + k]) > 2 * k
                       for k in range(0, len(xs) - t)):
                n_skip0 += 1
checker.check(
    f'FR0-a certificate cone at every orbit-deduped battery coast '
    f'({n_coast}): 3 v(x_(s+k)) <= 2k to array end',
    ok_cone and (n_coast == 128 if FULL else n_coast >= 50))
checker.check(
    f'FR0-b CONVERSE: every windowed D3 > 0 point exhibits a '
    f'violating k in-array ({n_pos} points, {n_skip0} horizon '
    f'skips — skips are fence data, pinned)',
    n_skip0 == 0 and (n_pos == 1517 if FULL else n_pos >= 500))
checker.check(
    f'FR0-c boundary tightness realized: {eq_wit} coasts attain '
    f'3v = 2k at some k >= 1 (the k == 0 mod 3 pin face in vivo)',
    eq_wit == 20 if FULL else eq_wit >= 5)

# --- FR1: subsidy-free ledger + funded density + control ---

n_seg = n_funded = n_skip41 = n_ctrl = 0
ok_flat = ok_led = ok_dens = True
for xs, top in orbs:
    for s, e in segments(xs, top):
        n_seg += 1
        ok_flat &= d3(xs[s]) == 0 and d3(xs[e]) == 0
        n_steps, odd, _, minodd = seg_stats(xs, s, e)
        lhs = xs[e] * 2 ** n_steps
        rhs = xs[s] * 3 ** odd
        for j in range(s, e):
            if xs[j] % 2 == 1:
                lhs *= 3 * xs[j]
                rhs *= 3 * xs[j] + 1
        ok_led &= lhs == rhs
        if xs[e] >= xs[s]:
            n_funded += 1
            if minodd is not None and minodd < 41:
                n_skip41 += 1
            else:
                ok_dens &= 41 ** odd * 2 ** n_steps <= 124 ** odd
        else:
            n_ctrl += (41 ** odd * 2 ** n_steps > 124 ** odd)
checker.check(
    f'FR1-a subsidy-free segments: D3 = 0 at both endpoints + the '
    f'OL2 integer ledger identity at all {n_seg} realized '
    f'consecutive-coast segments',
    ok_flat and ok_led
    and (n_seg == 121 if FULL else n_seg >= 50))
checker.check(
    f'FR1-b funded density integer form 41^O 2^N <= 124^O at '
    f'every funded segment with odd points >= 41 ({n_funded} '
    f'funded, {n_skip41} below the 41-fence — skips counted)',
    ok_dens and n_skip41 == 0
    and (n_funded == 5 if FULL else n_funded >= 1))
checker.check(
    f'FR1-c NEGATIVE CONTROL: {n_ctrl} of the {n_seg - n_funded} '
    f'unfunded segments VIOLATE the density form (the check can '
    f'fail; descent side realized)',
    n_ctrl == n_seg - n_funded
    and (n_ctrl == 116 if FULL else n_ctrl >= 40))

# --- FR2: RL1 replay + exact display constants ---

n_runs = 0
ok_rl1 = True
for xs, top in orbs:
    for s, e in segments(xs, top):
        for a, run_len in seg_stats(xs, s, e)[2]:
            n_runs += 1
            ok_rl1 &= v(xs[a]) == run_len
checker.check(
    f'FR2-a RL1 replay on the segment machinery: run length = '
    f'entry depth at all {n_runs} interior runs',
    ok_rl1 and (n_runs == 221 if FULL else n_runs >= 80))

ok_pin_tbl = all((pin_v(k) <= m) == (2 * k <= 3 * m + 2)
                 for m in range(1, 60) for k in range(1, 200))
ok_gap_tbl = all((3 * vv >= 2 * g and vv <= m) <= (g <= (3 * m) // 2)
                 for m in range(1, 60) for g in range(1, 200)
                 for vv in range(0, 3 * m + 2))
checker.check(
    'FR2-b display constants exact: floor(2k/3) <= M <=> '
    '2k <= 3M + 2 (coast-gap cap), and 3v >= 2g & v <= M => '
    'g <= floor(3M/2) (pd-free gap cap); exhaustive M < 60, '
    'k, g < 200', ok_pin_tbl and ok_gap_tbl)

# --- FR2-c: the run-entry lemma, exhaustive + in vivo ---

ok_alg = True
for k in range(1, 5000):
    vp = pin_v(k)
    # an in-run odd point at distance i < k would carry
    # v = vp + (k - i) against the cone 3v <= 2i: impossible
    ok_alg &= not any(3 * (vp + (k - i)) <= 2 * i
                      for i in range(1, k))
n_exit = n_skip = 0
ok_vivo = True
for xs, top in orbs:
    for t in coast_times(xs, top):
        # chain exit = coast whose successor is not a coast
        if t + 1 < len(xs) and (xs[t + 1] % 2 == 0
                                and is_pd(xs[t + 1])):
            continue
        hit = next((p for p in range(t + 1, len(xs))
                    if is_pd(xs[p])), None)
        if hit is None:
            n_skip += 1
            continue
        k = hit - t
        run_len = 0
        j = hit
        while j < len(xs) and xs[j] % 2 == 1:
            run_len += 1
            j += 1
        if j >= len(xs):
            n_skip += 1        # run truncated by array: fence
            continue
        n_exit += 1
        ok_vivo &= xs[hit] % 2 == 1 and xs[hit - 1] % 2 == 0
        ok_vivo &= run_len == pin_v(k)
checker.check(
    f'FR2-c RUN-ENTRY LEMMA: the cone algebra 5k - c <= 5i '
    f'forbids any earlier in-run odd point, exhaustive k < 5000; '
    f'in vivo the first pd after all {n_exit} chain exits is an '
    f'ODD RUN ENTRY with run length = floor(2k/3) exactly '
    f'({n_skip} horizon skips, counted)',
    ok_alg and ok_vivo and n_skip == 0
    and (n_exit == 71 if FULL else n_exit >= 30))

# --- FR3: run cap, corridor certificates, extremes, M = 1 kill ---

n_seg3 = 0
ok_cap = True
funded_rows = []
for xs, top in orbs:
    for s, e in segments(xs, top):
        n_seg3 += 1
        n_steps, odd, runs, minodd = seg_stats(xs, s, e)
        if runs:
            m_seg = max(run_len for _, run_len in runs)
            ok_cap &= odd * (m_seg + 1) <= m_seg * n_steps
        if xs[e] >= xs[s] and (minodd is None or minodd >= 41):
            funded_rows.append(max((run_len for _, run_len in runs),
                                   default=0))
checker.check(
    f'FR3-a run-cap density O(M_seg + 1) <= M_seg N at all '
    f'{n_seg3} realized segments',
    ok_cap and (n_seg3 == 121 if FULL else n_seg3 >= 50))
checker.check(
    'FR3-b corridor certificates: M = 1 EMPTY by 124 < 164; '
    'M = 2 NONEMPTY by 15376 > 13448 (exact integers)',
    124 < 4 * 41 and 124 ** 2 > 8 * 41 ** 2
    and 124 ** 2 == 15376 and 8 * 41 ** 2 == 13448)
m_min = min(funded_rows, default=None)
checker.check(
    f'FR3-c in-vivo corridor: {len(funded_rows)} funded 41-fenced '
    f'segments, min max-run {m_min} (realized natural floor; the '
    f'M = 2 aliveness is certificate-level, FR3-b — realized '
    f'engineered witnesses live in verify), ZERO with max '
    f'run <= 1 (the M = 1 kill in vivo)',
    sum(1 for m in funded_rows if m <= 1) == 0
    and (len(funded_rows) == 5 and m_min == 4 if FULL
         else len(funded_rows) >= 1))
n_syn = 400 if FULL else 150
ok_syn = all(124 ** odd < 41 ** odd * 2 ** n_steps
             for n_steps in range(1, n_syn + 1)
             for odd in range(0, n_steps // 2 + 1))
checker.check(
    f'FR3-d synthetic M = 1 kill: 124^O < 41^O 2^N for ALL '
    f'O <= N/2, N <= {n_syn} (isolated-1 words never fund; '
    f'word-level arithmetic, no realization claim)', ok_syn)

# --- FR-c: the corollary certificate ---

checker.check(
    'FR-c certificate 62 < 82 = 2 * 41 (runs <= 1 give strict '
    'per-pair decay at x >= 41)', 62 < 82 and 82 == 2 * 41)

sys.exit(checker.finish())
