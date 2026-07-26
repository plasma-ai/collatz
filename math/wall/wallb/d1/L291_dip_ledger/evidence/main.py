#!/usr/bin/env python3
"""Evidence for L291 (the dip ledger, F2 round-2).

What this checks (exact integer / Fraction arithmetic in every verdict
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 by the certified-stopping forward evaluator, fail-loud at its cap;
Phi(x) = x^24 2^(5 D3(x)) as an exact integer; primitives re-derived
in-folder per the area's evidence self-containment law):

1. Constants: the N1/N2/N3 certificate replays with K_up = 62539/39168
   and the wall 39168/62539 (DL1 consumes them); the DL2 constant
   table exact on the (alpha, B, S) grid — m_B(alpha, S) = least m
   with 24 (1 - alpha K_up) m > B + (15 + 24 K_up) S, headline cells
   m_0(53/100, 1) = 15 with G = 17, m_64(53/100, 8) = 133 with
   G = 146, m_0(62/100, 8) = 1768; G = m_B + floor(3S/2) + 1 and
   P_C = m_B + floor(3C/2) + 1 printed per cell.
2. DL0 window form: in every pd-bearing battery window the forward
   argmin anchors are free (the last pd time always is), free-anchor
   Phi values ladder (non-decreasing); free counts and the
   anchor-position contrast (earliest free anchor sits near the
   window END on convergent data) printed as data.
3. DL1 PROOF-FORM at ALL settled horizons from ALL pd anchors of the
   battery (not just argmin anchors), both alphas {53/100, 62/100}:
   15 V + 24 K_up E > 24 (1 - alpha K_up) m - (realized settlement
   drop, floor + 1 upper cert) — the DL1 proof strictly dominates
   this form, so every cell must pass; all-integer compare scaled by
   q * 39168. Separately the Delta = 0 FACE (clean MF2 form) at every
   settled horizon of every window-free anchor. Penalty ordering:
   realized drop <= window dip <= true tail Delta — the proof-form is
   the strongest check; the window-dip form is reported as data.
4. DL2 in vivo: the disjunction (event of size > S within
   G = m_B + floor(3S/2) + 1 of the anchor, or the settlement point
   itself deep, v(x_{k'}) > S) plus the MF1 lag bound
   2 (k' - a - m_B - 1) <= 3 v(x_{k'}) at every settled
   (anchor, S, alpha) cell under the window's realized dip bound
   B_real (every realized drop <= B_real, so the chain is
   proof-guaranteed on these cells).
5. DL2c count floor on the DEEPTOP capped stretch (C = 40): events of
   size > S vs floor(n / P_C) — the floor is coarse by design; its
   regime is finite stretches (RL3a kills infinite capped divergent
   tails).
6. DL3 dip-density integer form 3^O x_a <= 2^n x_b on every realized
   dip segment (anchor -> window forward argmin), battery-wide; DL3c
   mass-or-depth dichotomy exact on the same segments: mass horn
   3^{48O} Phi_a <= 2^{48n} Phi_b when 15 dv >= -d/2, else depth horn
   Phi_b 2^{30 v_a} > Phi_a; the horn split printed as data.
7. Shape control: the G4 witness x_0 = 2^100 (3 2^300 - 1) is pd-free
   through k = 99 and the UNSETTLED dip-penalized demand at m = 99
   stays false for every dip penalty j <= 23 (log2-Phi units,
   alpha = 62/100) — the settlement point is load-bearing in DL1
   exactly as in MF2; the settlement pays depth exactly 300 at
   k = 100.
8. DEEPTOP replay (own stack): the 1^j 0^3 (j += 4, cap 240)
   schedule word of 250 letters, member by the bit-by-bit CRT lift;
   108 in-word consecutive-pd hops with EXACTLY 9 funded (Phi
   response >= 0) at a = (0, 9, 21, 38, 58, 83, 112, 144, 181); the
   9-row table reproduced column-for-column against the committed
   construction-lane figures; structure constants O = N - 3, Phi
   response strictly positive, v_b = block depth + 4, funded hops
   pairwise non-adjacent among the 108.

Full mode pins the battery-wide figures exactly (203,480 settled
horizons from 1,896 (anchor, alpha) runs, 54 window-free runs, 196
DL2 cells, 932 dip segments split 776/156, DEEPTOP B_real = 63 with
floor(250/93) = 2 at (53/100, S = 1)); --quick trims the battery and
asserts the same structural facts at reduced counts (DEEPTOP legs
run whole in both modes).

Runtime: --quick ~0.5 s, full (default) ~1 s — the heavy step is the
per-anchor settled-horizon sweep.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L291 (the dip ledger): DL0 free-anchor structure, the '
    'DL1 dip-penalized demand at every pd anchor, DL2 bounded-dip '
    'event recurrence with the DL2c floor, the DL3/DL3c dichotomy, '
    'the G4 dip control, and the DEEPTOP replay.'
).parse_args()
checker = Checker()

K_UP = Fraction(485, 306) + Fraction(3, 256)      # 62539/39168
WALL = 1 / K_UP                                   # 39168/62539
KUP_NUM, KUP_DEN = 62539, 39168
ALPHAS = ((53, 100), (62, 100))                   # p, q with p/q < wall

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


def m_b(p, q, big_b, big_s):
    """Least integer m with 24 (1 - alpha K_up) m > B + (15 + 24 K_up) S,
    exact."""
    lhs_coef = Fraction(24) * (1 - Fraction(p, q) * K_UP)
    rhs = big_b + (15 + 24 * K_UP) * big_s
    return int(rhs / lhs_coef) + 1


# 1. Constants -----------------------------------------------------------

checker.check(
    'N1/N2/N3 certificate replay: 2^84 < 3^53, 3^306 < 2^485, '
    '124^256 < 2^3 123^256; K_up = 62539/39168, wall = 39168/62539',
    (1 << 84) < 3 ** 53 and 3 ** 306 < (1 << 485)
    and 124 ** 256 < 8 * 123 ** 256
    and K_UP == Fraction(62539, 39168) and WALL == Fraction(39168, 62539))
print('  data DL2 constants (exact): alpha | B | S | m_B | '
      'G = m_B + floor(3S/2) + 1 | P_C (C = 40)')
for p, q in ALPHAS:
    for big_b in (0, 8, 64):
        for big_s in (1, 8):
            mb_ = m_b(p, q, big_b, big_s)
            print(f'    {p}/{q} | {big_b} | {big_s} | {mb_} | '
                  f'{mb_ + (3 * big_s) // 2 + 1} | '
                  f'{mb_ + (3 * 40) // 2 + 1}')
checker.check(
    'DL2 headline constants exact: m_0(53/100, 1) = 15 (G = 17), '
    'm_64(53/100, 8) = 133 (G = 146), m_0(62/100, 8) = 1768',
    m_b(53, 100, 0, 1) == 15 and m_b(53, 100, 0, 1) + 2 == 17
    and m_b(53, 100, 64, 8) == 133 and m_b(53, 100, 64, 8) + 13 == 146
    and m_b(62, 100, 0, 8) == 1768)

# Battery + per-window pd/Phi tables (shared by blocks 2-6) -------------

bats = battery()
tables = []                     # (xs, lo, hi, pd_idx, phis, sm)
for xs, lo, hi in bats:
    pd_idx = pd_times(xs, lo, hi)
    if not pd_idx:
        continue
    phis = {k: phi(xs[k]) for k in pd_idx}
    tables.append((xs, lo, hi, pd_idx, phis,
                   suffix_min_phi(pd_idx, phis)))

# 2. DL0 window form -----------------------------------------------------

ok_free, ok_ladder, n_free, n_pd, end_gaps = True, True, 0, 0, []
for xs, lo, hi, pd_idx, phis, sm in tables:
    free = [k for k in pd_idx if phis[k] == sm[k][0]]
    n_pd += len(pd_idx)
    n_free += len(free)
    ok_free &= bool(free) and free[-1] == pd_idx[-1]
    vals = [phis[k] for k in free]
    ok_ladder &= all(u <= w for u, w in zip(vals, vals[1:]))
    end_gaps.append(hi - free[0])
checker.check(
    'DL0 window form: free anchors exist in every pd-bearing window, '
    'the LAST pd time is always free, and free-anchor Phi values '
    'LADDER (non-decreasing)', ok_free and ok_ladder)
print(f'  data DL0 free pd times = {n_free} of {n_pd} battery-wide '
      f'(window-relative forward minima)')
print(f'  data DL0 anchor position: earliest window free anchor sits '
      f'{min(end_gaps)}..{max(end_gaps)} steps from the window end '
      f'across {len(end_gaps)} windows — free anchors on convergent '
      f'data are a late-window phenomenon; on a divergent tail DL0 '
      f'makes them cofinal with ladder -> infinity')


# 3. DL1 proof-form at every pd anchor ----------------------------------

def dl1_anchor_run(xs, pd_idx, phis, a, hi, p, q, window_dip):
    """Walk settled horizons from anchor a; all-integer, scaled by
    q * 39168. Returns (horizons, ok_proof, ok_free, window_passes,
    min proof-form margin)."""
    phi_a = phis[a]
    pd_after = [k for k in pd_idx if k > a]
    if not pd_after:
        return 0, True, True, 0, None
    w = word(xs[a:hi + 1])
    ones = [0]
    for b in w:
        ones.append(ones[-1] + b)
    scale = q * 39168
    coef_m = 24 * (q * 39168 - p * KUP_NUM)   # 24 (1 - alpha K_up) scaled
    n_ok, ok_proof, ok_clean, n_window = 0, True, True, 0
    min_margin = None
    ptr, big_v = 0, 0
    s_1 = q * ones[1] - p
    e_best, run_min, j_done = s_1, min(0, s_1), 1
    for m in range(1, hi - a):
        while ptr < len(pd_after) and pd_after[ptr] <= a + m:
            big_v = max(big_v, v(xs[pd_after[ptr]]))
            ptr += 1
        if ptr >= len(pd_after):
            break                             # unsettled: fence, stop
        kp = pd_after[ptr]
        v_m = max(big_v, v(xs[kp]))
        n_p = kp - a
        while j_done < n_p:                   # extend the excess walk
            j_done += 1
            s_j = q * ones[j_done] - p * j_done
            e_best = max(e_best, s_j - run_min)
            run_min = min(run_min, s_j)
        lhs = 15 * v_m * scale + 24 * KUP_NUM * e_best
        pen = (floor_log2_ratio(phi_a, phis[kp]) + 1
               if phi_a > phis[kp] else 0)
        ok_proof &= lhs > coef_m * m - pen * scale
        if window_dip == 0:
            ok_clean &= lhs > coef_m * m
        if lhs > coef_m * m - window_dip * scale:
            n_window += 1
        n_ok += 1
        margin = lhs - (coef_m * m - pen * scale)
        if min_margin is None or margin < min_margin:
            min_margin = margin
    return n_ok, ok_proof, ok_clean, n_window, min_margin


total, ok_proof, ok_clean = 0, True, True
n_runs, n_free_runs, n_window, n_dipped, dip_max = 0, 0, 0, 0, 0
worst = None
for p, q in ALPHAS:
    scale = q * 39168
    for xs, lo, hi, pd_idx, phis, sm in tables:
        for a in pd_idx:
            wdip = floor_log2_ratio(phis[a], sm[a][0])
            n_c, okp, okf, n_w, margin = dl1_anchor_run(
                xs, pd_idx, phis, a, hi, p, q, wdip)
            total += n_c
            ok_proof &= okp
            ok_clean &= okf
            n_window += n_w
            n_runs += 1
            if wdip > 0:
                n_dipped += 1
                dip_max = max(dip_max, wdip)
            else:
                n_free_runs += 1
            if margin is not None:
                fm = Fraction(margin, scale)
                if worst is None or fm < worst:
                    worst = fm
checker.check(
    f'DL1 PROOF-FORM at ALL {total} settled horizons from ALL '
    f'{n_runs} (anchor, alpha) runs — every pd anchor, not just '
    f'argmin: 15 V + 24 K_up E > 24 (1 - alpha K_up) m - (realized '
    f'settlement drop, floor + 1 upper cert)',
    ok_proof and total >= (20000 if arguments.quick else 200000)
    and (arguments.quick or (total == 203480 and n_runs == 1896)))
checker.check(
    f'DL1 Delta = 0 FACE: the clean un-penalized demand (MF2 form) '
    f'at every settled horizon from all {n_free_runs} window-free '
    f'(anchor, alpha) runs',
    ok_clean and n_free_runs >= (20 if arguments.quick else 54)
    and (arguments.quick or n_free_runs == 54))
wm = f'~{float(worst):.4f}' if worst is not None else 'n/a'
print(f'  data DL1 dipped anchors = {n_dipped // len(ALPHAS)} of '
      f'{n_runs // len(ALPHAS)} pd anchors; max window dip floor = '
      f'{dip_max} (log2-Phi units); min proof-form margin = {wm} '
      f'display (exact Fraction in the verdict path)')
print(f'  data DL1 window-form (window-truncated Delta as penalty; '
      f'within one log2 unit of the proof-form): {n_window}/{total} '
      f'horizons pass (data line; the theorem\'s own penalty, the '
      f'true tail Delta, is the largest of the three)')


# 4. DL2 disjunction + MF1 lag in vivo ----------------------------------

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


n_cells, ok_dl2 = 0, True
for p, q in ALPHAS:
    for xs, lo, hi, pd_idx, phis, sm in tables:
        b_real = max((floor_log2_ratio(phis[k], sm[k][0])
                      for k in pd_idx), default=0) + 1
        for big_s in (1, 2, 4, 8):
            mb_ = m_b(p, q, b_real, big_s)
            big_g = mb_ + (3 * big_s) // 2 + 1
            for a in pd_idx:
                kp = next((k for k in pd_idx if k > a + mb_), None)
                if kp is None:
                    continue                  # unsettled: fence
                ev = first_event_after(xs, pd_idx, a, hi, big_s, p, q)
                in_g = ev is not None and ev - a <= big_g
                deep_settle = v(xs[kp]) > big_s
                lag_ok = 2 * (kp - a - mb_ - 1) <= 3 * v(xs[kp])
                ok_dl2 &= (in_g or deep_settle) and lag_ok
                n_cells += 1
checker.check(
    f'DL2 disjunction (event within G, or the settlement point '
    f'itself deep) + MF1 self-pricing of the lag at ALL {n_cells} '
    f'settled (anchor, S, alpha) cells under realized per-window '
    f'dip bounds (every realized drop <= B_real: proof-guaranteed '
    f'cells)',
    ok_dl2 and n_cells >= (40 if arguments.quick else 196)
    and (arguments.quick or n_cells == 196))

# 5. DL2c floor on the DEEPTOP capped stretch ---------------------------

wd, sched = deeptop_word(240)
n_dt = len(wd)
dt_member = realize_word_crt(wd)
dt_xs = orbit(dt_member, n_dt + 60)
dt_pd = [k for k in range(n_dt + 1) if is_pd(dt_xs[k])]
dt_phis = {k: phi(dt_xs[k]) for k in dt_pd}
dt_sm = suffix_min_phi(dt_pd, dt_phis)
cap_c = max(v(dt_xs[k]) for k in dt_pd)
b_real_dt = max(floor_log2_ratio(dt_phis[k], dt_sm[k][0])
                for k in dt_pd) + 1
ok_floor, floors = True, []
for p, q in ALPHAS:
    for big_s in (1, 4):
        mb_ = m_b(p, q, b_real_dt, big_s)
        p_c = mb_ + (3 * cap_c) // 2 + 1
        events = sum(1 for k in dt_pd if v(dt_xs[k]) > big_s)
        floors.append((p, q, big_s, events, n_dt, p_c, n_dt // p_c))
        ok_floor &= events >= n_dt // p_c
        print(f'  data DL2c DEEPTOP (C = {cap_c}, B_real = '
              f'{b_real_dt}, alpha = {p}/{q}, S = {big_s}): events = '
              f'{events}, floor = floor({n_dt}/{p_c}) = {n_dt // p_c}')
checker.check(
    f'DL2c count floor on the DEEPTOP capped stretch (C = {cap_c}, '
    f'B_real = {b_real_dt}; headline cell floor(250/93) = 2 at '
    f'(53/100, S = 1)) — coarse by design, finite-stretch regime',
    ok_floor and cap_c == 40 and b_real_dt == 63
    and floors[0][5] == 93 and floors[0][6] == 2)

# 6. DL3 + DL3c on realized dip segments --------------------------------

n_dip, ok_id, ok_dich, mass_horn, depth_horn = 0, True, True, 0, 0
for xs, lo, hi, pd_idx, phis, sm in tables:
    for a in pd_idx:
        pmin, b = sm[a]
        if pmin >= phis[a] or b <= a:
            continue                          # no dip at a
        n_dip += 1
        n_seg = b - a
        big_o = sum(1 for k in range(a, b) if xs[k] % 2)
        phi_a, phi_b = phis[a], phis[b]
        ok_id &= 3 ** big_o * xs[a] <= (1 << n_seg) * xs[b]
        dv = v(xs[b]) - v(xs[a])
        if dv >= 0:
            case1 = phi_a << (30 * dv) >= phi_b
        else:
            case1 = phi_a >= phi_b << (30 * -dv)
        if case1:
            ok_dich &= (3 ** (48 * big_o) * phi_a
                        <= (1 << (48 * n_seg)) * phi_b)
            mass_horn += 1
        else:
            ok_dich &= (phi_b << (30 * v(xs[a]))) > phi_a
            depth_horn += 1
checker.check(
    f'DL3 dip-density integer form 3^O x_a <= 2^n x_b on all '
    f'{n_dip} realized dip segments (anchor -> window forward '
    f'argmin), battery-wide',
    ok_id and n_dip >= (100 if arguments.quick else 900)
    and (arguments.quick or n_dip == 932))
checker.check(
    f'DL3c mass-or-depth dichotomy exact on all {n_dip} dip '
    f'segments: mass horn 3^(48O) Phi_a <= 2^(48n) Phi_b when '
    f'15 dv >= -d/2, else depth horn Phi_b 2^(30 v_a) > Phi_a',
    ok_dich and (arguments.quick
                 or (mass_horn == 776 and depth_horn == 156)))
print(f'  data DL3 dip segments = {n_dip}; mass horn = {mass_horn}, '
      f'depth horn = {depth_horn} (the horn split is data, the '
      f'disjunction is the lemma)')

# 7. G4 shape control ----------------------------------------------------

g4_y = 3 * (1 << 300) - 1
g4_xs = orbit((1 << 100) * g4_y, 101)
no_pd = not any(is_pd(x) for x in g4_xs[:100])
p, q = 62, 100
coef = 24 * (q * 39168 - p * KUP_NUM)
j_thresh = coef * 99 // (q * 39168)
ok_unsettled = all(0 <= coef * 99 - j * q * 39168
                   for j in range(0, j_thresh + 1))
checker.check(
    f'G4 witness (2^100 (3 2^300 - 1)): 0^100 pd-free and the '
    f'UNSETTLED dip-penalized demand at m = 99 stays false for '
    f'every dip penalty j <= {j_thresh} (log2-Phi units) — the '
    f'settlement point is load-bearing in DL1 exactly as in MF2',
    no_pd and ok_unsettled and j_thresh == 23)
checker.check(
    'G4 settlement pays depth exactly 300 at k = 100 (the priced '
    'fd-deferral)', v(g4_xs[100]) == 300)

# 8. DEEPTOP 9-funded-hop replay ----------------------------------------

# Committed construction-lane table, columns: a, b, N, O, dv, v_a,
# v_b, bits_a, bits_b, min-point bits, block start, block depth.
DEEPTOP_TABLE = (
    (0, 7, 7, 4, 4, 4, 8, 250, 249, 249, 0, 4),
    (9, 18, 9, 6, 6, 6, 12, 251, 251, 251, 7, 8),
    (21, 33, 12, 9, 7, 9, 16, 253, 255, 253, 18, 12),
    (38, 52, 14, 11, 9, 11, 20, 258, 261, 258, 33, 16),
    (58, 75, 17, 14, 10, 14, 24, 265, 270, 265, 52, 20),
    (83, 102, 19, 16, 12, 16, 28, 275, 281, 275, 75, 24),
    (112, 133, 21, 18, 14, 18, 32, 287, 295, 287, 102, 28),
    (144, 168, 24, 21, 15, 21, 36, 301, 310, 301, 133, 32),
    (181, 207, 26, 23, 17, 23, 40, 318, 328, 318, 168, 36),
)

ok_wd = all((dt_xs[i] & 1) == wd[i] for i in range(n_dt))
dt_pd_all = [k for k in range(len(dt_xs)) if is_pd(dt_xs[k])]
hops = [(k1, k2) for k1, k2 in zip(dt_pd_all, dt_pd_all[1:])
        if k2 <= n_dt]
funded = [(k1, k2) for k1, k2 in hops
          if phi(dt_xs[k2]) >= phi(dt_xs[k1])]
checker.check(
    f'DEEPTOP replay, own stack (word 1^j 0^3 j += 4 cap 240 -> '
    f'{n_dt} letters; member by the bit-by-bit CRT lift, '
    f'{dt_member.bit_length()} bits): {len(hops)} in-word '
    f'consecutive-pd hops, {len(funded)} funded — the committed '
    f'counts 108/9',
    ok_wd and len(hops) == 108 and len(funded) == 9)
blocks = dict(sched)
ok_rows, ok_struct = True, True
for (a, b, n_col, o_col, dv, va, vb, ba, bb, mb_col, bs, bd), \
        (k1, k2) in zip(DEEPTOP_TABLE, funded):
    o_my = sum(1 for k in range(k1, k2) if dt_xs[k] % 2)
    row_my = (k1, k2, k2 - k1, o_my,
              v(dt_xs[k2]) - v(dt_xs[k1]), v(dt_xs[k1]), v(dt_xs[k2]),
              dt_xs[k1].bit_length(), dt_xs[k2].bit_length(),
              min(x.bit_length() for x in dt_xs[k1:k2 + 1]),
              max(s for s in blocks if s <= k1))
    ok_rows &= row_my == (a, b, n_col, o_col, dv, va, vb, ba, bb,
                          mb_col, bs)
    ok_struct &= (o_my == (k2 - k1) - 3
                  and phi(dt_xs[k2]) > phi(dt_xs[k1])
                  and blocks[row_my[10]] == bd
                  and v(dt_xs[k2]) == bd + 4)
fset = set(funded)
ok_iso = not any(h1[1] == h2[0] and h1 in fset and h2 in fset
                 for h1, h2 in zip(hops, hops[1:]))
checker.check(
    'DEEPTOP 9-funded-hop table reproduced column-for-column by this '
    'folder\'s own evaluator (a, b, N, O, dv, v_a, v_b, bits_a, '
    'bits_b, min-point bits, block start) — funded pd times a = '
    '(0, 9, 21, 38, 58, 83, 112, 144, 181)',
    ok_rows and [k1 for k1, _ in funded]
    == [0, 9, 21, 38, 58, 83, 112, 144, 181])
checker.check(
    'DEEPTOP structure constants: O = N - 3 on every funded row '
    '(one 0^3 separator each), Phi response strictly positive, '
    'v_b = block depth + 4, funded hops pairwise non-adjacent among '
    'the 108 (isolation)', ok_struct and ok_iso)
print(f'  data DEEPTOP member bits = {dt_member.bit_length()} '
      f'(word {n_dt}); funded-hop pd times a: '
      f'{[k1 for k1, _ in funded]}')

sys.exit(checker.finish())
