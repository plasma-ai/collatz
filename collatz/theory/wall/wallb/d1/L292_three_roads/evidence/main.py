#!/usr/bin/env python3
"""Evidence for L292 (the joint three-roads theorem, F2 round-3).

What this checks (exact integer / Fraction arithmetic in every verdict
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 by the certified-stopping forward evaluator, fail-loud at its cap;
Phi(x) = x^24 2^(5 D3(x)) as an exact integer; primitives re-derived
in-folder per the area's evidence self-containment law):

1. TR-0 constants: m_D(alpha, S) = least integer m with
   24 (1 - alpha K_up) m > D + (15 + 24 K_up) S replayed by definition
   (exact Fraction), monotone in D and in S; the committed headline
   pins m_0(53/100, 1) = 15 (G = 17), m_64(53/100, 8) = 133 (G = 146),
   m_0(62/100, 8) = 1768; the DL1c delay bracket
   m_D - m_0 in {floor(D/c), floor(D/c) + 1}, c = 24 (1 - alpha K_up).
2. TR-1 the pointwise trichotomy sweep on the battery plus the DEEPTOP
   window, D in {1, 4, 16, 64}: (a) the split is TOTAL and EXCLUSIVE
   at every (anchor, D) cell — one exact integer compare Phi(x_a) vs
   2^D Phi_min(a), boundary to clean; (b) every settled D-CLEAN
   (anchor, D, alpha, S) cell satisfies the per-anchor disjunction at
   B = D (event of size > S within G_D = m_D + floor(3S/2) + 1, or
   settlement depth > S) plus the MF1 lag bound (unsettled cells are
   a counted fence — window-CLEAN certifies only settled in-window
   checks); (c) every D-DIPPED cell has an attained pd argmin b* > a
   with d > D and passes the DL3c split WITH both D-refinements in
   exact integers (mass horn 3^{48O} Phi_a <= 2^{48n} Phi_b AND
   2^{48n} > 3^{48O} 2^D; depth horn Phi_b 2^{30 v_a} > Phi_a AND
   30 v_a > D). Window soundness: window-DIPPED cells are dipped
   outright (Delta(a) >= Delta_W(a) > D); window-CLEAN cells feed
   TR(i) checks soundly because the case-(i) proof needs only the
   realized settlement drop and d_real(a -> k') <= Delta_W(a) <= D
   whenever k' settles in-window.
3. TR-c pigeonhole arithmetic: on a rational (M0, V0) grid including
   the gap witness (1/3, 1/45), D0 := floor(max(2 M0, 30 V0)) + 1 is
   an INTEGER admitted by TR's D-quantifier with D0 > max(2 M0, 30 V0)
   strictly, D0/2 > M0, and D0/30 > V0 — while at the witness the
   un-repaired level max(2 M0, 30 V0) = 2/3 is NOT in Z_{>=1} (TR
   could not be applied there: the repair is necessary and sufficient).
4. TR-2 the R2 mechanism in pure form (G4 witness
   x_0 = 2^100 (3 2^300 - 1)): 0^100 pd-free all-even, first pd time
   = 100, settlement depth = 300 exactly; RL-defer floor in vivo
   (3*300 >= 2*100); the deferral-ledger identity EXACT in vivo:
   3 dep = 2 g + D3(x_0) with D3(x_0) = 700 (3*300 = 2*100 + 700);
   the interior Phi drop is EXACTLY 2^1400
   (Phi(x_0) = 2^1400 Phi(x_100), the x^24 factor cancelling).
5. TR-3 the R3 witness family eng(t, 1) = 3 2^t - 1,
   t in {8, 16, ..., 64}: every member is pd at index 0 with
   v = t exactly (launch depths unbounded along the family); the
   full-climb dip segment fires the DEPTH horn at every member
   (15 Delta_v < -d/2 and Phi_b 2^{30 t} > Phi_a in exact integers);
   the d-floor list under the PINNED segment-selector convention
   (b := the FIRST pd time k >= t with Phi(x_k) < Phi(x_0)) equals
   (16, 0, 15, 39, 47, 55, 62, 70), strictly increasing on t >= 24.
6. TR-4 the confrontation on the DEEPTOP stretch (word 1^j 0^3,
   j += 4, cap 240; member by the bit-by-bit CRT lift; the same
   9-funded-hop table this cluster's round-2 evidence replays
   column-for-column): clause 5 <-> R1 — the 9 funded hops are
   pairwise non-adjacent among the 108 and the between-cash paying
   counts are EXACTLY (2, 3, 5, 6, 8, 10, 11, 13), growing; clause 6
   <-> R2 — every funded hop carries exactly one 0^3 separator
   (O = N - 3) and satisfies OL1 (3 Delta_v <= 2 N); clause 7 <-> R3
   — funded-hop settlement depths strictly increase
   (8, 12, ..., 40 = block depth + 4).

Full mode pins the battery-wide trichotomy figures exactly (4,228
(anchor, D) cells split 506 clean / 3,722 dipped, horn split 3,047
mass / 675 depth, 910 settled TR(i) checks with 2,126 unsettled
fence cells); --quick trims the battery and asserts the same
structural facts at reduced counts (TR-2/TR-3/TR-4 legs run whole
in both modes).

Runtime: --quick ~0.5 s, full (default) ~1 s — the heavy step is the
per-anchor trichotomy sweep.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L292 (the joint three-roads theorem): the m_D constant '
    'grid, the pointwise clean-or-dipped trichotomy sweep with the '
    'per-anchor clean conclusions and both dipped D-refinements, the '
    'integer-D0 pigeonhole arithmetic, the G4 mass-road witness, the '
    'deep-launch depth-road family, and the construction-side '
    'confrontation on the DEEPTOP stretch.'
).parse_args()
checker = Checker()

K_UP = Fraction(485, 306) + Fraction(3, 256)      # 62539/39168
WALL = 1 / K_UP                                   # 39168/62539
ALPHAS = ((53, 100), (62, 100))                   # p, q with p/q < wall
D_GRID = (1, 4, 16, 64)                           # trichotomy levels
S_GRID = (0, 1, 4)                                # event sizes at TR(i)

# Scan fences (quick / full).
DIP_ORBITS = [(27, 500), (703, 500), (26623, 500)] if arguments.quick \
    else [(27, 500), (703, 500), (26623, 500), (9663, 500)]
DIP_ENG = [(8, 3), (40, 1)] if arguments.quick else \
    [(8, 3), (40, 1), (40, 123)]
WITH_CASCADE = not arguments.quick


def t_map(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def v(x):
    """Germ(-1) depth v(x) = v_2(x + 1)."""
    return v2(x + 1) if (x + 1) % 2 == 0 else 0


def d3_attain(x, cap=100000):
    """(D3(x), first attainment index), certified stopping.

    Every term past k is at most 3 log2(x_k + 1) - 2k (the odd-branch
    majorant 2^m (x_m + 1) <= 3^m (x + 1) decays at rate 5 - 3 L3 > 0,
    certificate 3^3 < 2^5), so once 2^(best + 2k) >= (x_k + 1)^3 the
    running max is final. Fails loud at the cap, never returns a
    capped value.
    """
    best, arg = 3 * v(x), 0
    y, k = x, 0
    while True:
        if (1 << (best + 2 * k)) >= (y + 1) ** 3:
            return best, arg
        y = t_map(y)
        k += 1
        if k > cap:
            raise RuntimeError('d3_attain cap exhausted')
        term = 3 * v(y) - 2 * k
        if term > best:
            best, arg = term, k


def d3(x):
    return d3_attain(x)[0]


def is_pd(x):
    return d3(x) == 3 * v(x)


def phi(x):
    """Phi(x) = x^24 2^(5 D3(x)) as an exact integer."""
    return x ** 24 * (1 << (5 * d3(x)))


def orbit(x, n):
    xs = [x]
    for _ in range(n):
        xs.append(t_map(xs[-1]))
    return xs


def word(xs):
    return [x % 2 for x in xs[:-1]]


def eng(t, w):
    return (1 << t) * (2 * w + 1) - 1


def cascade_word(t0, stages):
    """Escalation recipe t_{i+1} = ceil((5 t_i + 2)/3):
    word 1^{t_0} 0 1^{t_1} 0 ... 1^{t_last} 0."""
    ts, t = [], t0
    for _ in range(stages):
        ts.append(t)
        t = -((-(5 * t + 2)) // 3)
    w = []
    for t_i in ts:
        w.extend([1] * t_i)
        w.append(0)
    return ts, w


def word_prefix_matches(x, w, n_len):
    if x == 0:
        return all(b == 0 for b in w[:n_len])
    for j in range(n_len):
        if (x & 1) != w[j]:
            return False
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return True


def realize_word_crt(w):
    """Minimal positive residue mod 2^len realizing parity word w —
    the bit-by-bit lift (one seed bit decides each next letter)."""
    r = 0
    for n_len in range(1, len(w) + 1):
        if word_prefix_matches(r, w, n_len):
            continue
        r = r + (1 << (n_len - 1))
        if not word_prefix_matches(r, w, n_len):
            raise RuntimeError('bijection lift failed')
    return r if r else 1 << len(w)


def deeptop_word(ncap):
    """DEEPTOP schedule word: blocks 1^j 0^3, j = 4, 8, 12, ... while
    total length < ncap; returns (word, [(block start, block depth)])."""
    wd, j, sched = [], 4, []
    while len(wd) < ncap:
        sched.append((len(wd), j))
        wd += [1] * j + [0] * 3
        j += 4
    return wd, sched


def floor_log2_ratio(a_int, b_int):
    """Exact floor(log2(a/b)) for integers a >= b >= 1."""
    e = a_int.bit_length() - b_int.bit_length()
    if e < 0 or (b_int << e) > a_int:
        e -= 1
    return e


def pd_times(xs, lo, hi):
    return [k for k in range(lo, hi + 1) if is_pd(xs[k])]


def suffix_min_phi(pd_idx, phis):
    """Per pd index: (Phi_min over pd >= it, argmin position);
    earliest argmin on ties."""
    out = {}
    best, best_at = None, None
    for k in reversed(pd_idx):
        p = phis[k]
        if best is None or p <= best:
            best, best_at = p, k
        out[k] = (best, best_at)
    return out


def battery():
    """Convergent prefixes (windowed) + engineered climbs + the
    escalating cascade — one evaluator stack, own primitives."""
    bats = []
    for x0, steps in DIP_ORBITS:
        xs = orbit(x0, steps)
        top = next((k for k, x in enumerate(xs) if x < 41),
                   len(xs) - 1) - 1
        for a0 in range(0, max(top - 60, 1), 40):
            bats.append((xs, a0, min(a0 + 120, top)))
    for t, wpar in DIP_ENG:
        xs = orbit(eng(t, wpar), 400)
        top = next((k for k, x in enumerate(xs) if x < 41),
                   len(xs) - 1) - 1
        bats.append((xs, 0, top))
    if WITH_CASCADE:
        _, w_casc = cascade_word(4, 7)
        xs = orbit(realize_word_crt(w_casc), len(w_casc) + 40)
        bats.append((xs, 0, len(w_casc)))
    return bats


def m_d(p, q, big_d, big_s):
    """Least integer m with 24 (1 - alpha K_up) m > D + (15 + 24 K_up) S,
    exact."""
    lhs_coef = Fraction(24) * (1 - Fraction(p, q) * K_UP)
    rhs = big_d + (15 + 24 * K_UP) * big_s
    return int(rhs / lhs_coef) + 1


def first_event_after(xs, pd_idx, a, hi, big_s, p, q):
    """Position of the first size-> S event past a within the window:
    deep pd time (v > S) or word-factor excess > S (position = the
    factor's end index); None if none by hi."""
    deep = next((k for k in pd_idx if k > a and v(xs[k]) > big_s), None)
    w = word(xs[a:hi + 1])
    ones, run_min, exc_at = 0, 0, None
    for j in range(1, len(w) + 1):
        ones += w[j - 1]
        s_j = q * ones - p * j
        if s_j - run_min > big_s * q:
            exc_at = a + j
            break
        run_min = min(run_min, s_j)
    cands = [c for c in (deep, exc_at) if c is not None]
    return min(cands) if cands else None


# 1. TR-0 constants ------------------------------------------------------

ok_def, ok_mono = True, True
for p, q in ALPHAS:
    coef = Fraction(24) * (1 - Fraction(p, q) * K_UP)
    prev_by_s = {}
    for big_d in (0,) + D_GRID:
        prev_s = None
        for big_s in S_GRID:
            m = m_d(p, q, big_d, big_s)
            rhs = Fraction(big_d) + (15 + 24 * K_UP) * big_s
            ok_def &= coef * m > rhs and coef * (m - 1) <= rhs
            ok_mono &= prev_s is None or m >= prev_s
            ok_mono &= big_s not in prev_by_s or m >= prev_by_s[big_s]
            prev_s = m
            prev_by_s[big_s] = m
checker.check(
    'TR-0 m_D(alpha, S) definition replay (least integer m with '
    '24 (1 - alpha K_up) m > D + (15 + 24 K_up) S, exact Fraction) '
    'plus monotonicity in D and in S on the (alpha, D, S) grid',
    ok_def and ok_mono)
checker.check(
    'TR-0 committed headline pins: m_0(53/100, 1) = 15 (G = 17), '
    'm_64(53/100, 8) = 133 (G = 146), m_0(62/100, 8) = 1768',
    m_d(53, 100, 0, 1) == 15 and m_d(53, 100, 0, 1) + 2 == 17
    and m_d(53, 100, 64, 8) == 133 and m_d(53, 100, 64, 8) + 13 == 146
    and m_d(62, 100, 0, 8) == 1768)
ok_delay = True
for p, q in ALPHAS:
    coef = Fraction(24) * (1 - Fraction(p, q) * K_UP)
    for big_d in D_GRID:
        for big_s in S_GRID:
            shift = m_d(p, q, big_d, big_s) - m_d(p, q, 0, big_s)
            fl = int(Fraction(big_d) / coef)
            ok_delay &= shift in (fl, fl + 1)
checker.check(
    'TR-0 the DL1c delay bracket: m_D - m_0 in {floor(D/c), '
    'floor(D/c) + 1} with c = 24 (1 - alpha K_up) — the level D is a '
    'pure DELAY of the event schedule, integer-bracketed within 1',
    ok_delay)

# Battery + per-window pd/Phi tables (shared by TR-1) --------------------

wd, sched = deeptop_word(240)
n_dt = len(wd)
dt_member = realize_word_crt(wd)
dt_xs = orbit(dt_member, n_dt + 60)
bats = battery() + [(dt_xs, 0, n_dt)]
tables = []                     # (xs, lo, hi, pd_idx, phis, sm)
for xs, lo, hi in bats:
    pd_idx = pd_times(xs, lo, hi)
    if not pd_idx:
        continue
    phis = {k: phi(xs[k]) for k in pd_idx}
    tables.append((xs, lo, hi, pd_idx, phis,
                   suffix_min_phi(pd_idx, phis)))

# 2. TR-1 the pointwise trichotomy sweep ---------------------------------

n_cells = n_clean = n_dipped = 0
n_settled = n_unsettled = 0
ok_split = ok_clean = ok_dip = True
mass_horn = depth_horn = 0
for xs, lo, hi, pd_idx, phis, sm in tables:
    for a in pd_idx:
        phi_a = phis[a]
        pmin, b = sm[a]
        for big_d in D_GRID:
            n_cells += 1
            clean = phi_a <= (pmin << big_d)   # Delta_W(a) <= D exact
            dipped = phi_a > (pmin << big_d)
            ok_split &= clean != dipped        # exactly one fires
            if clean:
                n_clean += 1
                for p, q in ALPHAS:
                    for big_s in S_GRID:
                        m = m_d(p, q, big_d, big_s)
                        kp = next((k for k in pd_idx
                                   if k > a + m), None)
                        if kp is None:
                            n_unsettled += 1
                            continue           # fence: unsettled
                        n_settled += 1
                        ev = first_event_after(xs, pd_idx, a, hi,
                                               big_s, p, q)
                        g_d = m + (3 * big_s) // 2 + 1
                        in_g = ev is not None and ev - a <= g_d
                        deep_kp = v(xs[kp]) > big_s
                        lag_ok = 2 * (kp - a - m - 1) <= 3 * v(xs[kp])
                        ok_clean &= (in_g or deep_kp) and lag_ok
            else:
                n_dipped += 1
                ok_dip &= b > a and pmin < phi_a
                n_seg = b - a
                big_o = sum(1 for k in range(a, b) if xs[k] % 2)
                dv = v(xs[b]) - v(xs[a])
                if dv >= 0:
                    case1 = phi_a << (30 * dv) >= pmin
                else:
                    case1 = phi_a >= pmin << (30 * -dv)
                if case1:
                    mass_horn += 1
                    # mass >= d/2 (DL3c) and mass > D/2 (via d > D)
                    ok_dip &= (3 ** (48 * big_o) * phi_a
                               <= (1 << (48 * n_seg)) * pmin)
                    ok_dip &= (1 << (48 * n_seg)) \
                        > (3 ** (48 * big_o)) << big_d
                else:
                    depth_horn += 1
                    # v_a > d/30 (DL3c) and 30 v_a > D (via d > D)
                    ok_dip &= (pmin << (30 * v(xs[a]))) > phi_a
                    ok_dip &= 30 * v(xs[a]) > big_d
checker.check(
    f'TR-1a the trichotomy split is TOTAL and EXCLUSIVE at every '
    f'cell (one exact integer compare Phi(x_a) vs 2^D Phi_min(a), '
    f'boundary to clean): {n_cells} (anchor, D) cells battery-wide, '
    f'D in {{1, 4, 16, 64}}',
    ok_split and n_cells >= (1500 if arguments.quick else 4000)
    and (arguments.quick or n_cells == 4228))
checker.check(
    f'TR-1b every settled D-CLEAN cell satisfies the PER-ANCHOR '
    f'conclusions at B = D: event of size > S within '
    f'G_D = m_D + floor(3S/2) + 1 of a OR settlement depth > S, '
    f'plus the MF1 lag k\' - (a + m_D) <= (3/2) v(x_k\') + 1 — '
    f'{n_settled} settled (anchor, D, alpha, S) checks '
    f'({n_unsettled} unsettled, fence)',
    ok_clean and n_settled >= (300 if arguments.quick else 900)
    and (arguments.quick or n_settled == 910))
checker.check(
    f'TR-1c every D-DIPPED cell: argmin dip segment attained '
    f'(b* > a, pd) with d > D, DL3c split exact plus BOTH '
    f'D-refinements in exact integers (mass horn 3^(48O) Phi_a <= '
    f'2^(48n) Phi_b AND 2^(48n) > 3^(48O) 2^D; depth horn '
    f'Phi_b 2^(30 v_a) > Phi_a AND 30 v_a > D) — {n_dipped} dipped '
    f'cells',
    ok_dip and n_dipped >= (400 if arguments.quick else 3500)
    and (arguments.quick
         or (n_dipped == 3722 and mass_horn == 3047
             and depth_horn == 675)))
print(f'  data TR-1 cells = {n_cells}: clean = {n_clean}, dipped = '
      f'{n_dipped} (mass horn {mass_horn} / depth horn {depth_horn} '
      f'— the split is data, the disjunction is the lemma); settled '
      f'TR(i) checks = {n_settled}, unsettled fence = {n_unsettled}')

# 3. TR-c pigeonhole arithmetic ------------------------------------------

witness = (Fraction(1, 3), Fraction(1, 45))
grid = [witness, (Fraction(0), Fraction(0)), (Fraction(5), Fraction(1)),
        (Fraction(7, 2), Fraction(1, 6)), (Fraction(1, 5), Fraction(3))]
ok_d0 = True
for m0, v0 in grid:
    lvl = max(2 * m0, 30 * v0)
    d0 = int(lvl) + 1
    ok_d0 &= (d0 >= 1 and Fraction(d0) > lvl
              and Fraction(d0, 2) > m0 and Fraction(d0, 30) > v0)
w_lvl = max(2 * witness[0], 30 * witness[1])
checker.check(
    'TR-c integer-D0 pigeonhole: D0 = floor(max(2 M0, 30 V0)) + 1 '
    'is in Z_{>=1} with D0 > max(2 M0, 30 V0), D0/2 > M0, and '
    'D0/30 > V0 on the rational grid — while at the gap witness '
    '(M0, V0) = (1/3, 1/45) the un-repaired level max(2 M0, 30 V0) '
    '= 2/3 is NOT in Z_{>=1} (TR is inapplicable at it: the integer '
    'step is necessary)',
    ok_d0 and w_lvl == Fraction(2, 3)
    and w_lvl.denominator != 1 and int(w_lvl) + 1 == 1)

# 4. TR-2 the G4 witness: the R2 mechanism in pure form ------------------

g4_g = 100
g4_y = 3 * (1 << 300) - 1
g4_x0 = (1 << g4_g) * g4_y
g4_xs = orbit(g4_x0, 460)
first_pd = next(k for k in range(len(g4_xs)) if is_pd(g4_xs[k]))
dep = v(g4_xs[first_pd])
checker.check(
    'TR-2 G4 witness (x_0 = 2^100 (3 2^300 - 1)): the 0^100 stretch '
    'is pd-free and all-even, first pd time = 100, settlement depth '
    '= 300 exactly, RL-defer floor in vivo 3*300 >= 2*100',
    first_pd == g4_g and dep == 300 and 3 * dep >= 2 * g4_g
    and all(g4_xs[i] % 2 == 0 for i in range(g4_g)))
checker.check(
    'TR-2 the deferral-ledger identity EXACT in vivo: '
    '3 dep = 2 g + D3(x_0) with D3(x_0) = 700 (3*300 = 2*100 + 700) '
    '— the 2/3 exchange is an identity, not a bound',
    3 * dep == 2 * g4_g + d3(g4_x0) and d3(g4_x0) == 700)
checker.check(
    'TR-2 the interior Phi drop is EXACTLY 2^1400: '
    'Phi(x_0) = 2^1400 Phi(x_100) (the x^24 factor cancels — the '
    'deferral dips Phi transiently; DL1c prices the delay)',
    phi(g4_x0) == phi(g4_xs[g4_g]) << 1400)

# 5. TR-3 the deep-launch family: the R3 witness -------------------------

ENG_TS = (8, 16, 24, 32, 40, 48, 56, 64)
ok_fam, ok_horn = True, True
d_floors = []
for t in ENG_TS:
    x0 = eng(t, 1)
    xs = orbit(x0, 5 * t + 200)
    top = next((k for k, x in enumerate(xs) if x < 41),
               len(xs) - 1) - 1
    pd_idx = pd_times(xs, 0, top)
    a = pd_idx[0]
    ok_fam &= a == 0 and is_pd(x0) and v(x0) == t
    phi_a = phi(xs[a])
    # PINNED segment-selector convention: b = the FIRST pd time
    # k >= t with Phi(x_k) < Phi(x_0) (the full-climb dip segment).
    b = next(k for k in pd_idx if k >= t and phi(xs[k]) < phi_a)
    phi_b = phi(xs[b])
    dv = v(xs[b]) - v(xs[a])
    if dv >= 0:
        case1 = phi_a << (30 * dv) >= phi_b
    else:
        case1 = phi_a >= phi_b << (30 * -dv)
    ok_horn &= (not case1) and (phi_b << (30 * t)) > phi_a
    d_floors.append(floor_log2_ratio(phi_a, phi_b))
checker.check(
    'TR-3 deep-launch family eng(t, 1) = 3 2^t - 1, t in {8..64 '
    'step 8}: every member is pd at index 0 with germ depth v = t '
    'EXACTLY — launch depths unbounded along the family (finite '
    'engineered grid, calibration of the horn logic only)', ok_fam)
checker.check(
    'TR-3 the full-climb dip segment fires the DEPTH horn at EVERY '
    'member: 15 Delta_v < -d/2 and 30 v_a > d in exact integer form '
    '(Phi_b 2^(30 t) > Phi_a) — the R3 road realized with launch '
    'depth = t', ok_horn)
checker.check(
    f'TR-3 d-floor list under the PINNED selector (b = first pd '
    f'time >= t with Phi < Phi(x_0)): {d_floors} = '
    f'(16, 0, 15, 39, 47, 55, 62, 70), strictly increasing on '
    f't >= 24 (the climb is Phi-subcritical at 24 L3 - 39 < 0 per '
    f'odd step at depth, so d ~ (39 - 24 L3) t + O(1))',
    d_floors == [16, 0, 15, 39, 47, 55, 62, 70]
    and all(u < w for u, w in zip(d_floors[2:], d_floors[3:])))

# 6. TR-4 the confrontation on the DEEPTOP stretch -----------------------

dt_pd_all = [k for k in range(len(dt_xs)) if is_pd(dt_xs[k])]
hops = [(k1, k2) for k1, k2 in zip(dt_pd_all, dt_pd_all[1:])
        if k2 <= n_dt]
funded = [(k1, k2) for k1, k2 in hops
          if phi(dt_xs[k2]) >= phi(dt_xs[k1])]
idx_of = {h: i for i, h in enumerate(hops)}
fpos = [idx_of[h] for h in funded]
paying_between = [q2 - p2 - 1 for p2, q2 in zip(fpos, fpos[1:])]
checker.check(
    f'TR-4 clause 5 <-> R1 (alternation): the {len(funded)} funded '
    f'hops are pairwise non-adjacent among the {len(hops)} (every '
    f'consecutive funded pair separated by >= 1 PAYING hop) and the '
    f'between-cash paying counts GROW: {paying_between} = '
    f'(2, 3, 5, 6, 8, 10, 11, 13)',
    len(funded) == 9 and len(hops) == 108
    and all(q2 - p2 >= 2 for p2, q2 in zip(fpos, fpos[1:]))
    and paying_between == [2, 3, 5, 6, 8, 10, 11, 13])
ok6 = True
for k1, k2 in funded:
    big_o = sum(1 for k in range(k1, k2) if dt_xs[k] % 2)
    ok6 &= big_o == (k2 - k1) - 3
    ok6 &= 3 * (v(dt_xs[k2]) - v(dt_xs[k1])) <= 2 * (k2 - k1)
checker.check(
    'TR-4 clause 6 <-> R2 (deferral ledger): every funded hop '
    'carries EXACTLY one 0^3 separator (O = N - 3) and satisfies '
    'OL1 (3 Delta_v <= 2 N) — funded depth bought by deferral at '
    'the 2/3 exchange, the mass road at micro scale', ok6)
vbs = [v(dt_xs[k2]) for _, k2 in funded]
checker.check(
    f'TR-4 clause 7 <-> R3 (block-transition funding): funded-hop '
    f'settlement depths STRICTLY INCREASE along the stretch '
    f'(v_b = {vbs} = 8..40 step 4) — the construction manufactures '
    f'ever-deeper anchors at its transitions',
    vbs == list(range(8, 44, 4))
    and all(u < w for u, w in zip(vbs, vbs[1:])))
print(f'  data TR-4 funded pd gaps (a-to-a) = '
      f'{[k2 - k1 for (k1, _), (k2, _) in zip(funded, funded[1:])]} '
      f'(vs the DL2c coarse floor P_C = 93 at C = 40, '
      f'alpha = 53/100, S = 1 — the escalating schedule '
      f'out-performs the worst-case floor by an order of magnitude)')

sys.exit(checker.finish())
