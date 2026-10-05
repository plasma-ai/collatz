#!/usr/bin/env python3
"""Evidence for L296 (the re-certification quantum).

What this checks (exact integer arithmetic in every verdict path;
q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 = certified forward sup; pd iff D3 = 3v; coast = pd with D3 = 0
= even pd; segment = window between consecutive coasts):

1.  RC0-a: the pd cone 3 v(x_{p+k}) <= 3 v(x_p) + 2k at every
    windowed battery pd time (902 in full mode), full horizon.
    LABELED APPARATUS CROSS-CHECK: the cone is D3's attained-sup
    identity, so this leg validates the evaluator stack against the
    committed identity and cannot refute RC0(a) itself.
2.  RC0-bc: the hop quantum Q = 2g - 3 Delta v >= 0 at every
    realized consecutive-pd hop (509) and the telescope
    Sum Q = 2N EXACT at every realized segment (121).
3.  RC1-a: DP maximum over the cone constraint set == the closed
    form floor((2N - 3)/3), exhaustive N = 2..60.
4.  RC1-b: tightness at N == 0 mod 3 BY CONSTRUCTION — the extremal
    word 0 1 0 (110)^* built per N, verified legal against every
    constraint (offset-1 even, maximal runs <= 2, entries
    3L <= 2k), odd count == DP maximum == (2N - 3)/3 (failable on
    both sides).
5.  RC1-c: the unconditional cone-head facts in vivo — offset-1
    point EVEN at every realized segment (121); 3L <= 2k at every
    realized run entry (221).
6.  RC1-d: the ramp 3O <= 2N - 3 at every realized M_seg <= 2
    segment (36; all unfunded — the bound never uses fundedness;
    nonzero-count guard).
7.  RC2-a: the integer kill table — 41^O 2^N > 124^O for EVERY
    (O, N) with N <= 26, 0 <= O <= floor((2N - 3)/3) (O = 0 dead by
    FR1(b)'s own inequality).
8.  RC2-b: the first surviving cell (17, 27) — 124^17 >= 41^17 2^27
    exact, ramp TIGHT 51 = 51.
9.  RC2-c: exact near-miss margins — (15, 24) misses by
    894587120087883508034087944192, (16, 26) by
    1154537616164860343122899341672448 — and the FR3 (2, 3) cell
    funds (15376 > 13448) but is ramp-dead (6 > 3).
10. RC2-d: the O-floor — every O <= 16 fails funding at its minimal
    ramp-admissible N = ceil((3O + 3)/2) (monotone in N), so
    O >= 17 is forced.
11. RC2-e: the survivor ladder head — (17,27)/(19,30)/(21,33)
    alive, (18,29)/(20,32) dead (exact integers).
12. BF-1 (independent probe): brute force over ALL 2^(N-1) interior
    words, N = 4..14 (4..12 in quick mode) — the legal maximum
    equals the DP maximum, and DP maximum + 1 is attained by no
    legal word (hardens RC1-a against a mis-encoded constraint
    set).
13. CE-1 (exactness probe): a planted ramp 2N - 4 BREAKS at every
    tight cell N == 0 mod 3, N <= 60 — the constant 3 in 2N - 3 is
    exact, not slack.

Executed legs: 13 strict PASS, exit 0.

Battery = the same census battery as L293/L294/L295 (re-derived
here from the committed conventions; self-contained, no cross-claim
imports). FENCES: the battery is finite convergent-or-engineered
data — calibration, never divergence evidence; no funded battery
segment has M_seg <= 2 (L295's fence), so RC1-d runs on UNFUNDED
realized segments and RC2 is certificate-level arithmetic; extremal
and brute-forced words are word-level objects, no realization
claim. Full mode pins the committed in-vivo author-battery figures
exactly (902 pd times / 509 hops / 121 segments / 221 run entries /
36 M_seg <= 2 segments).

Runtime: --quick ~0.3 s (DEEPTOP truncated to 120 letters, count
guards as floors, brute force to N = 12); full (default) ~0.4 s
(committed counts exact, brute force to N = 14).
"""

import sys
from itertools import product

from tools import Checker, evidence_parser, t_step, v2

arguments = evidence_parser(
    'Verify L296 (re-certification quantum): the pd-cone ledger '
    'with the exact 2N telescope, the M = 2 ramp 3O <= 2N - 3 (DP '
    'exhaustive + constructed extremal word + brute-force '
    'cross-check), and the narrowed corridor O >= 17, N >= 27 with '
    'its exact integer certificates.'
).parse_args()
checker = Checker()

DEEPTOP_CAP = 120 if arguments.quick else 240
BRUTE_CAP = 12 if arguments.quick else 14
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
    """(N, O, runs) for the window [s, e); runs = maximal 1-runs as
    (entry_index, length)."""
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
    return n_steps, odd, runs


# --- the ramp constraint set: DP, extremal word, brute force ---

def dp_max_odds(m):
    """Max odds over interior offsets 1..m subject to the cone
    constraints: offset 1 even; maximal runs of length L in {1, 2}
    entering at offset k >= 2 with 3L <= 2k, each run preceded by a
    separating even offset (offset 0 = the coast serves for entry
    2); trailing runs need no in-window closing even (offset N =
    the next coast, even)."""
    f = [0] * (m + 1)
    for k in range(1, m + 1):
        best = f[k - 1]                       # even at offset k
        for length in (1, 2):
            entry = k - length + 1
            if entry >= 2 and 3 * length <= 2 * entry:
                prev = entry - 2              # entry-1 = separating even
                best = max(best, f[prev] + length if prev >= 0
                           else length)
        f[k] = best
    return f[m]


def extremal_word(n_steps):
    """Interior word 0 1 0 (1 1 0)^* as w[1..m], m = N - 1."""
    m = n_steps - 1
    w = [0] * (m + 1)                         # w[0] unused
    if m >= 2:
        w[2] = 1                              # isolated entry, k = 2
    k = 4                                     # then (1 1 0)^* from 4
    while k + 1 <= m:
        w[k], w[k + 1] = 1, 1
        k += 3
    if k <= m:                                # trailing partial run
        w[k] = 1
    return w


def word_legal_and_odds(w):
    """Check w[1..m] against every cone constraint; return
    (legal, odd count)."""
    m = len(w) - 1
    if m >= 1 and w[1] == 1:
        return False, 0
    runs, j = [], 1
    while j <= m:
        if w[j] == 1:
            a = j
            while j <= m and w[j] == 1:
                j += 1
            runs.append((a, j - a))
        else:
            j += 1
    legal = all(length <= 2 and 3 * length <= 2 * a
                for a, length in runs)
    return legal, sum(w[1:])


# --- the battery and DEEPTOP, computed once ---

wd = deeptop_word(DEEPTOP_CAP)
n_dt = len(wd)
xs_dt = orbit(realize_word(wd), n_dt + 60)
bats = battery() + [(xs_dt, 0, n_dt)]
orbs = dedup_orbits(bats)

# --- RC0: the pd-cone ledger in vivo ---

n_pd = 0
ok_cone = True
for xs, top in orbs:
    for p in range(0, top + 1):
        if not is_pd(xs[p]):
            continue
        n_pd += 1
        base = 3 * v(xs[p])
        ok_cone &= all(3 * v(xs[p + k]) <= base + 2 * k
                       for k in range(0, len(xs) - p))
checker.check(
    f'RC0-a pd cone 3 v(x_(p+k)) <= 3 v(x_p) + 2k at every windowed '
    f'battery pd time ({n_pd}), full horizon — APPARATUS '
    f'CROSS-CHECK: validates the evaluator against D3\'s '
    f'attained-sup identity, cannot refute RC0(a) itself',
    ok_cone and (n_pd == 902 if FULL else n_pd >= 300))

n_seg = n_hop = 0
ok_q = ok_tel = True
for xs, top in orbs:
    for s, e in segments(xs, top):
        n_seg += 1
        pds = [p for p in range(s, e + 1) if is_pd(xs[p])]
        total = 0
        for a, b in zip(pds, pds[1:]):
            n_hop += 1
            q = 2 * (b - a) - 3 * (v(xs[b]) - v(xs[a]))
            ok_q &= q >= 0
            total += q
        ok_tel &= total == 2 * (e - s)
checker.check(
    f'RC0-bc hop quantum Q = 2g - 3 Delta v >= 0 at all {n_hop} '
    f'realized consecutive-pd hops and telescope Sum Q = 2N EXACT '
    f'at all {n_seg} realized segments',
    ok_q and ok_tel
    and (n_seg == 121 and n_hop == 509 if FULL else n_seg >= 50))

# --- RC1: the ramp — DP exhaustive, construction, in vivo ---

ok_dp = all(dp_max_odds(n_steps - 1) == (2 * n_steps - 3) // 3
            for n_steps in range(2, 61))
checker.check(
    'RC1-a ramp DP maximum == floor((2N - 3)/3) for N = 2..60, '
    'exhaustive over the cone constraint set', ok_dp)

ok_tight = True
for n_steps in range(3, 61, 3):
    legal, odds = word_legal_and_odds(extremal_word(n_steps))
    ok_tight &= (legal and 3 * odds == 2 * n_steps - 3
                 and odds == dp_max_odds(n_steps - 1))
checker.check(
    'RC1-b tightness at N == 0 mod 3 BY CONSTRUCTION: the word '
    '0 1 0 (110)^* is constraint-legal, its odd count attains the '
    'DP maximum, and 3O = 2N - 3 exactly (N <= 60; failable on '
    'both sides)', ok_tight)

n_seg1 = n_run = 0
ok_even1 = ok_entry = True
for xs, top in orbs:
    for s, e in segments(xs, top):
        n_seg1 += 1
        if e - s >= 1:
            ok_even1 &= xs[s + 1] % 2 == 0
        for a, run_len in seg_stats(xs, s, e)[2]:
            n_run += 1
            ok_entry &= 3 * run_len <= 2 * (a - s)
checker.check(
    f'RC1-c cone head in vivo: offset-1 point EVEN at all {n_seg1} '
    f'realized segments; 3L <= 2k at all {n_run} realized run '
    f'entries (unconditional — FR0 at the starting coast + RL1)',
    ok_even1 and ok_entry
    and (n_seg1 == 121 and n_run == 221 if FULL else n_seg1 >= 50))

n_m2 = 0
ok_ramp = ok_unfunded = True
for xs, top in orbs:
    for s, e in segments(xs, top):
        n_steps, odd, runs = seg_stats(xs, s, e)
        if n_steps >= 2 and runs \
                and max(run_len for _, run_len in runs) <= 2:
            n_m2 += 1
            ok_ramp &= 3 * odd <= 2 * n_steps - 3
            ok_unfunded &= xs[e] < xs[s]
checker.check(
    f'RC1-d ramp 3O <= 2N - 3 at all {n_m2} realized M_seg <= 2 '
    f'segments (every one unfunded — the fence datum; the bound '
    f'never uses fundedness; nonzero-count guard)',
    ok_ramp and ok_unfunded
    and (n_m2 == 36 if FULL else n_m2 >= 15))

# --- RC2: the narrowed corridor — exact integer certificates ---

ok_kill = all(41 ** odd * 2 ** n_steps > 124 ** odd
              for n_steps in range(2, 27)
              for odd in range(0, (2 * n_steps - 3) // 3 + 1))
checker.check(
    'RC2-a integer kill table: 41^O 2^N > 124^O for EVERY (O, N) '
    'with N <= 26, 0 <= O <= floor((2N - 3)/3) — funded + ramp '
    'impossible below N = 27 (O = 0 dead by FR1(b) itself)',
    ok_kill)

checker.check(
    'RC2-b first surviving cell (O, N) = (17, 27): '
    '124^17 >= 41^17 2^27 exact, ramp TIGHT 51 = 51',
    124 ** 17 >= 41 ** 17 * 2 ** 27 and 3 * 17 == 2 * 27 - 3)

m24 = 41 ** 15 * 2 ** 24 - 124 ** 15
m16 = 41 ** 16 * 2 ** 26 - 124 ** 16
checker.check(
    f'RC2-c exact near-miss margins: (15, 24) misses by '
    f'{m24} == 894587120087883508034087944192; (16, 26) misses by '
    f'{m16} == 1154537616164860343122899341672448; FR3 cell (2, 3) '
    f'funds (15376 > 13448) but is ramp-dead (6 > 3)',
    m24 == 894587120087883508034087944192
    and m16 == 1154537616164860343122899341672448
    and 124 ** 2 > 41 ** 2 * 2 ** 3 and 3 * 2 > 2 * 3 - 3)

ok_ofloor = all(
    41 ** odd * 2 ** ((3 * odd + 3 + 1) // 2) > 124 ** odd
    for odd in range(1, 17))
checker.check(
    'RC2-d O-floor: every O <= 16 fails funding at its minimal '
    'ramp-admissible N = ceil((3O + 3)/2) (exact; monotone in N) — '
    'O >= 17 forced', ok_ofloor)

alive = [(17, 27), (19, 30), (21, 33)]
dead = [(18, 29), (20, 32)]
ok_ladder = (all(124 ** odd >= 41 ** odd * 2 ** n_steps
                 and 3 * odd <= 2 * n_steps - 3
                 for odd, n_steps in alive)
             and all(41 ** odd * 2 ** n_steps > 124 ** odd
                     for odd, n_steps in dead))
checker.check(
    'RC2-e survivor ladder head: (17,27)/(19,30)/(21,33) alive, '
    '(18,29)/(20,32) dead at their minimal admissible N (exact '
    'integers)', ok_ladder)

# --- carried probes: brute force + exactness of the constant 3 ---

ok_brute = True
for n_steps in range(4, BRUTE_CAP + 1):
    m = n_steps - 1
    best = 0
    for bits in product((0, 1), repeat=m):
        legal, odds = word_legal_and_odds([0] + list(bits))
        if legal:
            best = max(best, odds)
    ok_brute &= best == dp_max_odds(m)
checker.check(
    f'BF-1 brute force over ALL 2^(N-1) interior words, '
    f'N = 4..{BRUTE_CAP}: legal maximum == DP maximum (and DP '
    f'maximum + 1 is attained by no legal word)', ok_brute)

ok_ce = all(3 * ((2 * n_steps - 3) // 3) > 2 * n_steps - 4
            for n_steps in range(3, 61, 3))
checker.check(
    'CE-1 exactness of the constant: a planted ramp 3O <= 2N - 4 '
    'BREAKS at every tight cell N == 0 mod 3, N <= 60 (the DP '
    'maximum violates it) — the 3 in 2N - 3 is exact, not slack',
    ok_ce)

sys.exit(checker.finish())
