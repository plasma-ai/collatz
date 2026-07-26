#!/usr/bin/env python3
"""Evidence for L266 (the every-horizon demand, F2 round-1).

What this checks (exact integer / Fraction arithmetic in every verdict
path; q = 3, T(x) = (3x+1)/2 for odd x, x/2 for even x; v(x) = v_2(x+1);
D3 by the certified-stopping forward evaluator, fail-loud at its cap;
Phi(x) = x^24 2^(5 D3(x)) as an exact integer; primitives re-derived
in-folder per the area's evidence self-containment law):

1. Constants: the N1/N2/N3 certificate replays (2^84 < 3^53,
   3^306 < 2^485, 124^256 < 2^3 123^256), K_up = 62539/39168 and the
   wall 39168/62539; the corollary rate c(alpha) =
   24 (1 - alpha K_up)/(15 + 24 K_up) exactly 602233/8701900 at
   53/100 and 19691/4350950 at 62/100; the cap-specialization
   identity (15 CAP + 24 K_up D)/(24 (1 - alpha K_up)) ==
   N*(alpha, D) Fraction-identical on an 8-cell (alpha, D) grid; the
   demand coefficient's sign flip above the wall (alpha = 663/1000).
2. MF1 pd-advance: on sampled (s, p(s)) pairs across the battery,
   the exact fd-ledger equality D3(x_p) = D3(x_s) + 2 (p - s) on the
   pd-free stretch AND the advance bound 3 v(x_p) >= 2 (p - s);
   tightest slack printed as data.
3. MF2 in vivo: the assembled inequality 15 V + 24 K_up E >
   24 (1 - alpha K_up) m at EVERY settled horizon of every battery
   window (per-window argmin-Phi pd anchor, points >= 41), alphas
   {53/100, 62/100}, exact Fractions; minimum margin printed.
4. Shape control: the G4 witness x_0 = 2^100 (3 2^300 - 1) is
   pd-free through k = 99, the naive UNSETTLED demand at m = 99 is
   false (0 upper-bounds the true left side — the sound direction),
   and the settlement pays depth exactly 300 at k = 100.
5. Settlement self-pricing: 2 (k' - s* - m - 1) <= 3 V at every
   settled horizon (the exact-integer form of lag <= (3/2) V + 1);
   the -1-stressed bound FAILS at the orbit of 8 (a = 0, m = 1) —
   the +1 is exactly load-bearing.
6. Word-side crossing exhibit: N*(5/8, 1) = 1022552/649 exactly,
   strictly bracketed by (1575, 1576) with margins 377/649 and
   272/649; the slope-5/8 mechanical word to length 1876 has max
   factor excess exactly 7/8 and max 1-run 2.
7. Cascade replay (own lift, independent of the construction lane's
   artifact): recipe t_{i+1} = ceil((5 t_i + 2)/3) from t_0 = 4
   gives stages [4, 8, 14, 24, 41, 69, 116] and a 283-letter word;
   the bit-by-bit CRT lift realizes it with member bit length 282
   (class rep < 2^283); stage entries arrive at depths v = t_i
   exactly; PD-SHADOW: 115 in-word consecutive-pd hops, ZERO funded.
8. MF3 alternation instrument: OL1 (3 dv <= 2 N) on every
   consecutive-pd hop of the battery and OL7 horn membership
   (tail-loud step or ladder mode O <= 1, dv >= +1) on every funded
   hop, points >= 41; pay-quantum and funded-fraction DATA lines
   printed, fenced (convergent prefixes).

Runtime: --quick ~2 s (trimmed battery), full (default) ~10 s — the
heavy step is the exact-Fraction horizon sweep over all windows.
"""

import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2

arguments = evidence_parser(
    'Verify L266 (the every-horizon demand): MF1, MF2 with its four '
    'corollaries, the crossing exhibit, the cascade replay, and the '
    'MF3 instrument.'
).parse_args()
checker = Checker()

K_UP = Fraction(485, 306) + Fraction(3, 256)      # 62539/39168
WALL = 1 / K_UP                                   # 39168/62539
ALPHAS = (Fraction(53, 100), Fraction(62, 100))

# Scan fences (quick / full).
DEMAND_ORBITS = [(27, 300), (703, 300)] if arguments.quick else \
    [(27, 500), (703, 500), (26623, 500), (9663, 500)]
DEMAND_ENG = [(8, 3)] if arguments.quick else [(8, 3), (40, 1), (40, 123)]
MF1_STARTS = [27, 703] if arguments.quick else [27, 31, 127, 703, 26623]
HOP_SEEDS = [27, 703] if arguments.quick else \
    [27, 703, 26623, 9663, (1 << 8) * 7 - 1, (1 << 40) * 3 - 1]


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


def mech_word(p, q, n):
    """Mechanical (lower Sturmian) word of slope p/q."""
    return [((i + 1) * p) // q - (i * p) // q for i in range(n)]


def eng(t, w):
    return (1 << t) * (2 * w + 1) - 1


def n_star(a, big_d):
    cap = Fraction(big_d) / (1 - a)
    return (15 * cap + 24 * K_UP * big_d) / (24 * (1 - a * K_UP))


def c_rate(a):
    return 24 * (1 - a * K_UP) / (15 + 24 * K_UP)


def first_pd_at_or_after(xs, s):
    for k in range(s, len(xs)):
        if is_pd(xs[k]):
            return k
    return None


# 1. Constants -----------------------------------------------------------

checker.check(
    'N1/N2/N3 certificate replay: 2^84 < 3^53, 3^306 < 2^485, '
    '124^256 < 2^3 123^256',
    (1 << 84) < 3 ** 53 and 3 ** 306 < (1 << 485)
    and 124 ** 256 < 8 * 123 ** 256)
checker.check(
    'K_up = 62539/39168 exactly; wall = 39168/62539',
    K_UP == Fraction(62539, 39168) and WALL == Fraction(39168, 62539))
checker.check(
    'corollary rate exact: c(53/100) = 602233/8701900 and '
    'c(62/100) = 19691/4350950, both > 0',
    c_rate(Fraction(53, 100)) == Fraction(602233, 8701900)
    and c_rate(Fraction(62, 100)) == Fraction(19691, 4350950))
grid_ok = True
for a in (Fraction(53, 100), Fraction(5, 8), Fraction(62, 100),
          Fraction(306, 485)):
    for big_d in (1, 8):
        cap = Fraction(big_d) / (1 - a)
        lhs = (15 * cap + 24 * K_UP * big_d) / (24 * (1 - a * K_UP))
        grid_ok &= lhs == n_star(a, big_d)
checker.check(
    'cap specialization identity Fraction-identical to N*(alpha, D) '
    'on the 8-cell grid (alphas {53/100, 5/8, 62/100, 306/485} x '
    'D {1, 8})', grid_ok)
checker.check(
    'direction control: the demand coefficient 24 (1 - alpha K_up) '
    'is positive below the wall and negative at alpha = 663/1000',
    all(24 * (1 - a * K_UP) > 0 for a in ALPHAS)
    and 24 * (1 - Fraction(663, 1000) * K_UP) < 0)

# 2. MF1 pd-advance ------------------------------------------------------

ok_adv, ok_ledger, n_mf1, worst = True, True, 0, None
for x0 in MF1_STARTS:
    xs = orbit(x0, 420)
    for s in range(0, 380, 7):
        p = first_pd_at_or_after(xs, s)
        if p is None:
            continue
        ok_ledger &= d3(xs[p]) == d3(xs[s]) + 2 * (p - s)
        slack = 3 * v(xs[p]) - 2 * (p - s)
        ok_adv &= slack >= 0
        n_mf1 += 1
        if p > s and (worst is None or slack < worst):
            worst = slack
checker.check(
    f'MF1 exact fd-ledger equality D3(x_p) = D3(x_s) + 2 (p - s) at '
    f'all {n_mf1} sampled (s, p(s)) pairs', ok_ledger and n_mf1 > 100)
checker.check(
    f'MF1 pd-advance 3 v(x_p) >= 2 (p - s) at all {n_mf1} samples',
    ok_adv)
print(f'  data MF1 tightest advance slack 3v - 2(p-s) = {worst} '
      f'(the RL-defer rate 2/3 realized near-exactly)')


# 3. MF2 at every settled horizon ---------------------------------------

def window_demand(xs, lo, hi, alpha):
    """(settled horizons checked, all ok, min margin, self-pricing ok)
    on the window [lo, hi] (caller guarantees points >= 41);
    s* = argmin-Phi pd time in the window, earliest on ties."""
    pd_idx = [k for k in range(lo, hi + 1) if is_pd(xs[k])]
    if not pd_idx:
        return 0, True, None, True
    s_star = min(pd_idx, key=lambda k: phi(xs[k]))
    w = word(xs[s_star:hi + 1])
    pd_after = [k for k in pd_idx if k > s_star]
    ones = [0]
    for b in w:
        ones.append(ones[-1] + b)

    def factor_excess_max(n_len):
        best, run_min = None, Fraction(0)
        for j in range(1, n_len + 1):
            s_j = ones[j] - alpha * j
            e = s_j - run_min
            if best is None or e > best:
                best = e
            if s_j < run_min:
                run_min = s_j
        return best if best is not None else Fraction(0)

    n_ok, all_ok, margin_min, sp_ok = 0, True, None, True
    for m in range(1, hi - s_star):
        kp = next((k for k in pd_after if k > s_star + m), None)
        if kp is None:
            break                             # unsettled: fence, stop
        big_v = max(v(xs[k]) for k in pd_after if k <= kp)
        big_e = factor_excess_max(kp - s_star)
        margin = 15 * big_v + 24 * K_UP * big_e \
            - 24 * (1 - alpha * K_UP) * m
        all_ok &= margin > 0
        sp_ok &= 2 * (kp - s_star - m - 1) <= 3 * big_v
        n_ok += 1
        if margin_min is None or margin < margin_min:
            margin_min = margin
    return n_ok, all_ok, margin_min, sp_ok


batteries = []
for x0, top_n in DEMAND_ORBITS:
    xs = orbit(x0, top_n)
    top = next((k for k, x in enumerate(xs) if x < 41), len(xs) - 1) - 1
    for a0 in range(0, max(top - 60, 1), 40):
        batteries.append((xs, a0, min(a0 + 120, top)))
for t, wpar in DEMAND_ENG:
    xs = orbit(eng(t, wpar), 400)
    top = next((k for k, x in enumerate(xs) if x < 41), len(xs) - 1) - 1
    batteries.append((xs, 0, top))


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


cascade_ts, cascade_w = cascade_word(4, 7)
cascade_member = realize_word_crt(cascade_w)
cascade_xs = orbit(cascade_member, len(cascade_w) + 40)
batteries.append((cascade_xs, 0, len(cascade_w)))

total, ok_all, worst_margin, ok_sp, n_windows = 0, True, None, True, 0
for a in ALPHAS:
    for xs, lo, hi in batteries:
        n_c, ok, margin, sp = window_demand(xs, lo, hi, a)
        total += n_c
        ok_all &= ok
        ok_sp &= sp
        if margin is not None and (worst_margin is None
                                   or margin < worst_margin):
            worst_margin = margin
n_windows = len(batteries)
checker.check(
    f'MF2 every-horizon demand 15 V + 24 K_up E > 24 (1 - alpha '
    f'K_up) m at ALL {total} settled horizons ({n_windows} windows x '
    f'2 alphas, per-window argmin-Phi anchor, points >= 41)',
    ok_all and total >= (5 if arguments.quick else 50)
    and worst_margin is not None)
print(f'  data MF2 minimum demand margin ~{float(worst_margin):.4f} '
      f'display (exact Fraction in memory); settled horizons = {total}')
print('  data MF2 anchor position: on convergent windows the '
      'argmin-Phi anchor sits at/near the window END — settled '
      'horizons are structurally few; long-horizon demand pressure '
      'is a divergent-tail signature')

# 4. Shape control (G4 witness) -----------------------------------------

g4 = orbit((1 << 100) * (3 * (1 << 300) - 1), 101)
a62 = Fraction(62, 100)
checker.check(
    'G4 shape control: 0^100 window is pd-free and the naive '
    'UNSETTLED demand at m = 99 is FALSE (0 soundly upper-bounds '
    'the empty-window left side)',
    not any(is_pd(x) for x in g4[:100])
    and Fraction(0) <= 24 * (1 - a62 * K_UP) * 99)
checker.check(
    'G4 settlement pays: the arrival at k = 100 has depth exactly '
    '300 (the priced fd-deferral)', v(g4[100]) == 300)

# 5. Settlement self-pricing --------------------------------------------

checker.check(
    f'settlement self-pricing k\' - (s* + m) <= (3/2) V + 1 (exact '
    f'integer form 2 (k\' - s* - m - 1) <= 3 V) at all {total} '
    f'settled horizons', ok_sp)
xs8 = orbit(8, 6)
p8 = first_pd_at_or_after(xs8, 2)             # first pd > 0 + 1
lag8 = p8 - 1
checker.check(
    'the +1 is exactly load-bearing: at the orbit of 8 (anchor 0, '
    'm = 1) the -1-stressed bound 2 (k\' - a - m + 1) <= 3 V FAILS '
    'while the true bound holds',
    is_pd(xs8[0]) and 2 * (lag8 + 1) > 3 * v(xs8[p8])
    and 2 * (lag8 - 1) <= 3 * v(xs8[p8]))

# 6. Word-side crossing exhibit -----------------------------------------

a58 = Fraction(5, 8)
nstar58 = n_star(a58, 1)
cap58 = Fraction(1) / (1 - a58)
ceiling = 15 * cap58 + 24 * K_UP * 1
checker.check(
    'crossing exhibit: N*(5/8, 1) = 1022552/649 exactly, strictly '
    'bracketed by (1575, 1576) with margins 377/649 and 272/649',
    nstar58 == Fraction(1022552, 649)
    and nstar58 - 1575 == Fraction(377, 649)
    and 1576 - nstar58 == Fraction(272, 649)
    and 24 * (1 - a58 * K_UP) * 1575 <= ceiling
    < 24 * (1 - a58 * K_UP) * 1576)
w58 = mech_word(5, 8, 1876)
ones58 = [0]
for b in w58:
    ones58.append(ones58[-1] + b)
run_min, e_max = Fraction(0), Fraction(0)
for j in range(1, len(w58) + 1):
    s_j = ones58[j] - a58 * j
    e_max = max(e_max, s_j - run_min)
    run_min = min(run_min, s_j)
max_run = max(len(r) for r in
              ''.join(str(b) for b in w58).split('0') if r)
checker.check(
    'the real slope-5/8 mechanical word to length 1876 has max '
    'factor excess exactly 7/8 and max 1-run 2',
    e_max == Fraction(7, 8) and max_run == 2)

# 7. Cascade replay (own lift) ------------------------------------------

checker.check(
    'cascade recipe replay: t_0 = 4 escalation = '
    '[4, 8, 14, 24, 41, 69, 116], word length 283',
    cascade_ts == [4, 8, 14, 24, 41, 69, 116] and len(cascade_w) == 283)
checker.check(
    'own CRT leg realizes the 283-letter word; 1-seed-bit-per-step '
    'law: member bit length 282, class rep < 2^283',
    word_prefix_matches(cascade_member, cascade_w, len(cascade_w))
    and cascade_member.bit_length() == 282
    and cascade_member < (1 << 283))
entries, pos = [], 0
for t_i in cascade_ts:
    entries.append((pos, t_i))
    pos += t_i + 1
checker.check(
    'stage entries arrive at engineered depths exactly (v = t_i at '
    'all 7 entries)',
    all(v(cascade_xs[p]) == t_i for p, t_i in entries))
casc_pd = [k for k in range(len(cascade_w)) if is_pd(cascade_xs[k])]
casc_hops = list(zip(casc_pd, casc_pd[1:]))
casc_funded = [h for h in casc_hops
               if phi(cascade_xs[h[1]]) >= phi(cascade_xs[h[0]])]
checker.check(
    f'pd-shadow replication (independent stack): the t_0 = 4 cascade '
    f'carries 115 in-word consecutive-pd hops with ZERO funded '
    f'(every hop pays)',
    len(casc_hops) == 115 and len(casc_funded) == 0)

# 8. MF3 alternation instrument -----------------------------------------


def hop_table(xs, lo, hi):
    """Consecutive-pd hops (k1, k2, O, N, dv, funded) on [lo, hi]."""
    pd_idx = [k for k in range(lo, hi + 1) if is_pd(xs[k])]
    out = []
    for k1, k2 in zip(pd_idx, pd_idx[1:]):
        seg = xs[k1:k2]
        big_o = sum(1 for x in seg if x % 2)
        out.append((k1, k2, big_o, k2 - k1, v(xs[k2]) - v(xs[k1]),
                    phi(xs[k2]) >= phi(xs[k1])))
    return out


def tail_loud_step(xs, j):
    return xs[j] % 2 == 1 and d3(xs[j + 1]) - 2 >= 3 * v(xs[j])


all_hops = []
for x0 in HOP_SEEDS:
    xs = orbit(x0, 420)
    hi = next((k for k, x in enumerate(xs) if x < 41), len(xs) - 1) - 1
    if hi > 10:
        all_hops.append((xs, hop_table(xs, 0, hi)))
n_hops = sum(len(h) for _, h in all_hops)
checker.check(
    f'OL1 per hop (3 dv <= 2 N) on all {n_hops} consecutive-pd hops '
    f'of the battery, points >= 41 (committed lemma in vivo)',
    all(3 * dv <= 2 * n for _, hops in all_hops
        for _, _, _, n, dv, _ in hops)
    and n_hops > (40 if arguments.quick else 100))
funded = [(xs, k1, k2, big_o, dv)
          for xs, hops in all_hops
          for k1, k2, big_o, n, dv, f in hops if f]
ok_ol7 = True
for xs, k1, k2, big_o, dv in funded:
    loud = any(tail_loud_step(xs, j) for j in range(k1, k2)
               if xs[j] % 2 == 1)
    ok_ol7 &= loud or (big_o <= 1 and dv >= 1)
checker.check(
    f'OL7 horns on all {len(funded)} funded hops (tail-loud step or '
    f'ladder mode O <= 1, dv >= +1; committed dichotomy in vivo)',
    ok_ol7)
pays = []
for xs, hops in all_hops:
    for k1, k2, big_o, n, dv, f in hops:
        if not f and n <= 12:
            pa, pb = phi(xs[k2]), phi(xs[k1])
            pays.append(Fraction(pb - pa, pb))
if pays:
    print(f'  data MF3 short-hop (N <= 12) pay quantum: min relative '
          f'pay ~{float(min(pays)):.3f}, {len(pays)} paying short '
          f'hops (DATA, fenced)')
print(f'  data MF3 funded fraction = {len(funded)}/{n_hops} '
      f'battery-wide (convergent prefixes, points >= 41; FENCE)')

sys.exit(checker.finish())
