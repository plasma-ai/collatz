#!/usr/bin/env python3
"""Evidence for L381 (THEOREM PW-2 + COROLLARY K5 + LEMMA LOCK).

What this checks
----------------
1. The certified CF ladder of L3 (dual-bracket agreement on an exact
   enclosure): a_j <= 55 for j <= 217, q_217 has 107 digits and
   exceeds 10^100, and the ladder reaches index >= 250 (the BD
   battery consumes levels through 244).
2. The PW-2 constant: c* = min_{k <= 216} q_k theta_k / 2 certified
   in exact Fraction brackets; 112.788 < 1/c* < 112.789; c* > 1/114;
   the binding level is k = 13 (the a_14 = 55 slot), strictly
   separated from every other level.
3. LEMMA SEP + the PW-2 fence, exhaustively on low levels: for every
   target beta in the battery (beta = 0, u = 3, the non-3-smooth odd
   coprime ratios up to the mode's height cap, and the near-integer
   stress twins 33/31 and 17/15), every O in [1, q_{KL+1}) is either
   its own level's unique sub-threshold exception (at most one per
   window per level, every level k <= KL) or satisfies
   O ||O L3 - beta|| > 1/114. Borderline cases are decided in exact
   Fraction brackets.
4. The exception census from the same scan: beta = 0 has zero
   exceptions (L376's empty-exception instance); u = 3's exceptions
   are exactly O = 1 at every level; the census fiber is inhabited
   (at least one ratio has an exception at some level).
5. The window dictionary and carry ledger on harvested T-orbit
   windows: the exact pair identity 2^{N+d_B} m_B = 3^O 2^{d_A} m_A
   + E_int, v_2(E_int) = d_A, the gcd lock s | c', the E = 0
   classification (u = 3^O, nu = 0), and a corrupted-ledger negative
   control with teeth.
6. K5 / COROLLARY R / LEMMA Q on the harvest: the engine inequality
   |log2 u| + E/(Y_min ln2) >= ||O L3|| on every E >= 1 pair; every
   above-floor (Y_min ln2 >= 114 O E) u != 1 pair sits on its own
   ratio's exceptional fiber (O ||O L3 - beta_u|| <= 1/114 — the
   COROLLARY R chain); zero LEMMA Q violations
   (|log2 u| > 1/(114 O) on qualifying pairs).
7. LEMMA LOCK on the harvest: the 2-adic address c' == -3^O m_A
   (mod 2^nu) on every E >= 1 window; the exact integer equivalence
   c' < 2^nu <=> E_int (m_B - 1) < 3^O y_A; in the determinism
   regime 2 E m_B <= X_f (X_f = the window's even-step minimum,
   E <= X_f) the class candidate below 2^nu is unique and equals c';
   the fake address law +3^O m_A (mod 2^nu) fails on every window
   with nu >= 2.
8. The BD amplifier (FC3): the census of non-3-smooth odd coprime
   ratios of height <= 33 has exactly 226 members; every census
   ratio in the mode's battery carries a certified positive floor
   D_u(O) >= floor_j for every decade j <= 104 (coverage through
   O <= 10^104); worst-decade kappa_eff lands in the recorded range
   (>= 1000, <= 2e6); the BD floor is consistent with a direct
   exact-bracket scan at M = 3900 for the small ratios; the
   3-smooth negative controls u = 3 and u = 9 report zero usable
   levels at every decade j >= 1 (the amplifier self-reports the
   resonant reduction).
9. LEMMA EQ by exhaustive small-cell classification: over all cells
   (nu, O, a, b) with nu, O <= 10 and odd coprime a, b <= 11, equal
   window forms 2^nu b / (3^O a) occur only with nu_1 = nu_2,
   u_1/u_2 = 3^t and O_1 - O_2 = t (the 3^Z lattice), and at least
   one nontrivial coincidence class is realized.
10. The K5 benchmark: 114 * 10^12 / ln2 lies in (2^47.19, 2^47.23)
    (the 47.2-bit benchmark at O = E = 10^6), by exact powers
    against the ln2 series enclosure.

Exact integer/Fraction arithmetic for every load-bearing decision;
floats appear only as scan accelerators with exact borderline
fallback. Deterministic. Exit 0 iff all checks pass.

Runtime: ~46 s by default (levels 1..12 with O < q_13 = 190537, scan
heights <= 13 + stress twins, the full 226-ratio BD battery); ~6 s
with --quick (levels 1..7, heights <= 7, BD heights <= 9), reduced
coverage. --full is accepted and runs the default.
"""

from __future__ import annotations

import math
import sys
from fractions import Fraction

from tools import Checker, evidence_parser, v2
from tools.core.exactlog import log2_enclosure

parser = evidence_parser(
    'Verify L381: LEMMA SEP + THEOREM PW-2 with the certified c*, '
    'COROLLARY K5 / R and LEMMA Q on real orbits, LEMMA LOCK with '
    'teeth, the BD amplifier battery, and the equal-delta lattice.'
)
parser.add_argument(
    '--full',
    action='store_true',
    help='the default full battery (accepted for recorded commands)',
)
arguments = parser.parse_args()
checker = Checker()

if arguments.quick:
    SCAN_LEVELS, SCAN_H, BD_H, SEED_MAX, LAG = 7, 7, 9, 1001, 2
else:
    SCAN_LEVELS, SCAN_H, BD_H, SEED_MAX, LAG = 12, 13, 33, 4001, 4

# 1. certified CF ladder of L3 -------------------------------------------
lo3, hi3 = log2_enclosure(3, 2600)


def cf_digits(fr: Fraction, limit: int) -> list[int]:
    """Continued fraction digits of a positive Fraction (up to limit)."""
    out = []
    num, den = fr.numerator, fr.denominator
    while den and len(out) < limit:
        a, rem = divmod(num, den)
        out.append(a)
        num, den = den, rem
    return out


cf_lo = cf_digits(lo3, 300)
cf_hi = cf_digits(hi3, 300)
prefix = 0
while prefix < min(len(cf_lo), len(cf_hi)) and cf_lo[prefix] == cf_hi[prefix]:
    prefix += 1
CF = cf_lo[: prefix - 1]
checker.check(
    f'CF of L3 certified to index {len(CF) - 1} >= 250 by dual-bracket agreement',
    len(CF) - 1 >= 250,
)

P = [0, 1]
Q = [1, 0]
for a in CF:
    P.append(a * P[-1] + P[-2])
    Q.append(a * Q[-1] + Q[-2])
p_k = P[2:]
q_k = Q[2:]

checker.check(
    'fence data: a_j <= 55 for j <= 217; q_217 has 107 digits and exceeds 10^100',
    max(CF[1:218]) == 55 and len(str(q_k[217])) == 107 and q_k[217] > 10**100,
)

# theta_k brackets: theta_k = |q_k L3 - p_k| exactly (sign alternates)
theta_lo, theta_hi = [], []
for k in range(len(CF)):
    d1 = q_k[k] * lo3 - p_k[k]
    d2 = q_k[k] * hi3 - p_k[k]
    a1, a2 = abs(d1), abs(d2)
    if (d1 < 0) != (d2 < 0):
        checker.check(f'theta bracket at level {k} is signed', False)
    theta_lo.append(min(a1, a2))
    theta_hi.append(max(a1, a2))

# 2. the PW-2 constant c* -------------------------------------------------
c_lo = [q_k[k] * theta_lo[k] / 2 for k in range(217)]
c_hi = [q_k[k] * theta_hi[k] / 2 for k in range(217)]
binding = min(range(217), key=lambda k: c_lo[k])
separated = all(c_hi[binding] < c_lo[k] for k in range(217) if k != binding)
cstar_lo, cstar_hi = c_lo[binding], c_hi[binding]
checker.check(
    'c* binding level is k = 13 (the a_14 = 55 slot), strictly '
    'separated from every other level',
    binding == 13 and separated,
)
checker.check(
    '112.788 < 1/c* < 112.789 and c* > 1/114',
    Fraction(112788, 1000) < 1 / cstar_hi
    and 1 / cstar_lo < Fraction(112789, 1000)
    and cstar_lo > Fraction(1, 114),
)

# target battery: exact beta brackets and float values --------------------
log2_cache = {1: (Fraction(0), Fraction(0))}


def log2_bracket(n: int) -> tuple[Fraction, Fraction]:
    """Return cached exact rational enclosure of log2(n)."""
    if n not in log2_cache:
        log2_cache[n] = log2_enclosure(n, 500)
    return log2_cache[n]


def beta_bracket(b: int, a: int) -> tuple[Fraction, Fraction]:
    """Exact bracket of beta_u = log2(b/a)."""
    blo, bhi = log2_bracket(b)
    alo, ahi = log2_bracket(a)
    return blo - ahi, bhi - alo


def dist_bracket(vlo: Fraction, vhi: Fraction) -> tuple[Fraction, Fraction]:
    """Bracket of distance-to-nearest-integer over a narrow [vlo, vhi].

    Sound in all cases: 0 lower bound when an integer lies inside the
    interval, 1/2 upper bound when a half-integer does.
    """
    fl = math.floor(vlo)
    if fl + 1 <= vhi:
        return Fraction(0), max(fl + 1 - vlo, vhi - fl - 1)
    d1 = min(vlo - fl, fl + 1 - vlo)
    d2 = min(vhi - fl, fl + 1 - vhi)
    hi = max(d1, d2)
    if vlo - fl < Fraction(1, 2) < vhi - fl:
        hi = Fraction(1, 2)
    return min(d1, d2), hi


def is_pow3(n: int) -> bool:
    """Return True iff positive integer n is a power of 3."""
    while n % 3 == 0:
        n //= 3
    return n == 1


def census_ratios(hmax: int) -> list[tuple[int, int]]:
    """Non-3-smooth odd coprime ratios (b, a) = (num, den), height <= hmax."""
    out = []
    for a in range(1, hmax + 1, 2):
        for b in range(1, hmax + 1, 2):
            if a == b or math.gcd(a, b) != 1:
                continue
            if is_pow3(a) and is_pow3(b):
                continue  # u = 3^k or 1: the resonant C2 clause
            out.append((b, a))
    return out


targets = [('beta=0', 0, 1), ('u=3', 3, 1)]
targets += [(f'u={b}/{a}', b, a) for (b, a) in census_ratios(SCAN_H)]
if not arguments.quick:
    targets += [('u=33/31', 33, 31), ('u=17/15', 17, 15)]

# 3.-4. SEP + PW-2 exhaustive scan on low levels ---------------------------
# Certified fixed-point integer stepping with exact error envelope:
# scale = 2^60, so step_int = floor(lo3 * scale) & mask has zero rounding drift
# across additions; total error in d_int relative to ||O L3 - beta|| * scale
# is strictly < err_d = 2 * OMAX + 4 (certified by enclosure width < 1 / scale).
OMAX = q_k[SCAN_LEVELS + 1]
SCALE = 1 << 60
MASK = SCALE - 1
HALF_SCALE = SCALE >> 1
ERR_D = 2 * OMAX + 4
STEP_INT = math.floor(lo3 * SCALE) & MASK
thr_hi_int = [math.ceil((theta_hi[k] / 2) * SCALE) for k in range(SCAN_LEVELS + 1)]
thr_lo_int = [math.floor((theta_lo[k] / 2) * SCALE) for k in range(SCAN_LEVELS + 1)]
bounds = [q_k[k] for k in range(SCAN_LEVELS + 2)]

borderline_total = 0
scan_ok = (hi3 - lo3) * SCALE < 1
census_occupied = 0
exc_beta0 = exc_u3 = None
for name, bnum, bden in targets:
    if bnum == 0:
        blo = bhi = Fraction(0)
        beta_int = 0
    else:
        blo, bhi = beta_bracket(bnum, bden)
        if (bhi - blo) * SCALE >= 1:
            scan_ok = False
            break
        beta_int = math.floor(blo * SCALE) & MASK
    # per-level window exception registry
    per_level_windows: list[dict[int, list[int]]] = [{} for _ in range(SCAN_LEVELS + 1)]
    exceptions: set[tuple[int, int]] = set()
    x_int = (STEP_INT - beta_int) & MASK
    lev = 0
    for odd_count in range(1, OMAX):
        while lev + 1 <= SCAN_LEVELS + 1 and odd_count >= bounds[lev + 1]:
            lev += 1
        k = min(lev, SCAN_LEVELS)
        d_int = x_int if x_int < HALF_SCALE else SCALE - x_int
        if d_int <= thr_hi_int[k] + ERR_D:
            # candidate exception at its own level (or borderline)
            if d_int >= thr_lo_int[k] - ERR_D:
                borderline_total += 1
            # exact decision
            vlo, vhi = (
                (odd_count * lo3 - bhi, odd_count * hi3 - blo)
                if bnum
                else (odd_count * lo3, odd_count * hi3)
            )
            exact_d_lo, exact_d_hi = dist_bracket(vlo, vhi)
            half_lo = theta_lo[k] / 2
            half_hi = theta_hi[k] / 2
            if exact_d_hi < half_lo:
                is_exc = True
            elif exact_d_lo > half_hi:
                is_exc = False
            else:
                scan_ok = False
                break
            if is_exc:
                exceptions.add((k, odd_count))
                # SEP: register in every level's window where sub-threshold
                for kk in range(SCAN_LEVELS + 1):
                    if exact_d_hi < theta_lo[kk] / 2:
                        w = odd_count // q_k[kk + 1]
                        per_level_windows[kk].setdefault(w, []).append(odd_count)
            elif odd_count * exact_d_lo <= Fraction(1, 114):
                scan_ok = False
                break
        elif 114 * odd_count * (d_int - ERR_D) <= SCALE:
            # fence borderline: decide exactly
            borderline_total += 1
            vlo, vhi = (
                (odd_count * lo3 - bhi, odd_count * hi3 - blo)
                if bnum
                else (odd_count * lo3, odd_count * hi3)
            )
            exact_d_lo, _ = dist_bracket(vlo, vhi)
            if odd_count * exact_d_lo <= Fraction(1, 114):
                scan_ok = False
                break
        x_int = (x_int + STEP_INT) & MASK
    if not scan_ok:
        break
    # SEP: at most one exception per window per level
    for kk in range(SCAN_LEVELS + 1):
        for members in per_level_windows[kk].values():
            if len(members) > 1:
                scan_ok = False
    if name == 'beta=0':
        exc_beta0 = exceptions
    elif name == 'u=3':
        exc_u3 = exceptions
    elif exceptions:
        census_occupied += 1

checker.check(
    f'SEP + PW-2 fence exhaustive: {len(targets)} targets x '
    f'O in [1, {OMAX}) x levels 1..{SCAN_LEVELS}: at most one '
    'sub-threshold O per window per level; every '
    f'non-exceptional O has O ||O L3 - beta|| > 1/114 '
    f'({borderline_total} borderline cases decided exactly)',
    scan_ok,
)
checker.check(
    'exception census: beta = 0 empty; u = 3 exceptions are '
    'exactly O = 1 at every scanned level; the census fiber is '
    'inhabited',
    exc_beta0 == set()
    and {o for (_, o) in (exc_u3 or set())} == {1}
    and census_occupied >= 1,
)

# 5. the dictionary and carry ledger on harvested T-orbit windows ---------
ln2_lo = sum(Fraction(1, k * 2**k) for k in range(1, 121))
ln2_hi = ln2_lo + Fraction(1, 121 * 2**120)


def t_step(x: int) -> int:
    """Apply one accelerated Collatz step."""
    return (3 * x + 1) // 2 if x % 2 else x // 2


seeds = list(range(3, SEED_MAX, 2)) + [2**k - 1 for k in range(5, 21)]
windows = []  # (O, E, nu, mA, mB, dA, dB, E_int, Y_min, yA)
for seed in seeds:
    # collect anchors (odd points) with step trace
    x = seed
    trace = []  # (x, odd?) per step point
    for _ in range(160):
        trace.append(x)
        x = t_step(x)
        if x == 1:
            trace.append(x)
            break
    anchors = [i for i, z in enumerate(trace) if z % 2 and z != 1]
    for ai in range(len(anchors) - 1):
        for lag in range(1, LAG + 1):
            if ai + lag >= len(anchors):
                break
            i0, i1 = anchors[ai], anchors[ai + lag]
            seg = trace[i0:i1]
            odd_cnt = sum(1 for z in seg if z % 2)
            E = len(seg) - odd_cnt
            xA, xB = trace[i0], trace[i1]
            yA, yB = xA + 1, xB + 1
            dA, dB = v2(yA), v2(yB)
            mA, mB = yA >> dA, yB >> dB
            N = len(seg)
            odds_after = [0] * (N + 1)
            for i in range(N - 1, -1, -1):
                odds_after[i] = odds_after[i + 1] + (1 if seg[i] % 2 else 0)
            E_int = sum(
                3 ** odds_after[i + 1] * 2**i for i, z in enumerate(seg) if z % 2 == 0
            )
            Y_min = min((z + 1 for z in seg if z % 2 == 0), default=None)
            windows.append((odd_cnt, E, N + dB - dA, mA, mB, dA, dB, E_int, Y_min, yA))

ledger_ok = True
e0_ok = True
gcd_ok = True
for odd_cnt, E, nu, mA, mB, dA, dB, E_int, _Y_min, _yA in windows:
    N = odd_cnt + E
    if 2 ** (N + dB) * mB != 3**odd_cnt * 2**dA * mA + E_int:
        ledger_ok = False
    if E >= 1 and v2(E_int) != dA:
        ledger_ok = False
    if E == 0 and not (mB == 3**odd_cnt * mA and nu == 0 and E_int == 0):
        e0_ok = False
    if E >= 1:
        s = math.gcd(mA, mB)
        if (E_int >> dA) % s:
            gcd_ok = False
n_e1 = sum(1 for w in windows if w[1] >= 1)
checker.check(
    f'dictionary + ledger on {len(windows)} harvested windows '
    f'({n_e1} with E >= 1): pair identity, v_2(E_int) = d_A, '
    'gcd lock, and E = 0 classification all exact',
    ledger_ok and e0_ok and gcd_ok and len(windows) > 3000,
)

control_fired = False
for odd_cnt, E, _nu, mA, mB, dA, dB, E_int, _Y_min, _yA in windows[:400]:
    if E >= 1 and 2 ** (odd_cnt + E + dB) * mB == 3**odd_cnt * 2**dA * mA + (E_int + 1):
        break
else:
    control_fired = True
checker.check(
    'negative control: a corrupted carry ledger breaks the '
    'identity on every tested window',
    control_fired,
)

# 6. K5 / COROLLARY R / LEMMA Q on the harvest ----------------------------
engine_ok = True
fiber_ok = True
quantum_ok = True
above_floor = 0
for odd_cnt, E, _nu, mA, mB, _dA, _dB, _E_int, Y_min, _yA in windows:
    if E < 1:
        continue
    # exact bracket of |log2 u| and D_u(O) = ||O L3 - beta_u||
    blo, bhi = beta_bracket(mB, mA)
    D_lo, D_hi = dist_bracket(odd_cnt * lo3 - bhi, odd_cnt * hi3 - blo)
    # engine: |log2 u| + E/(Y_min ln2) >= ||O L3||
    H_lo, _ = dist_bracket(odd_cnt * lo3, odd_cnt * hi3)
    abs_u_hi = max(abs(blo), abs(bhi))
    if abs_u_hi + Fraction(E) / (Y_min * ln2_lo) < H_lo:
        engine_ok = False
    # above-floor pairs: Y_min ln2 >= 114 O E
    if Y_min * ln2_lo >= 114 * odd_cnt * E and mB != mA:
        above_floor += 1
        if odd_cnt * D_lo > Fraction(1, 114):
            fiber_ok = False  # COROLLARY R: must be its own exception
        abs_u_lo = min(abs(blo), abs(bhi))
        if blo <= 0 <= bhi:
            abs_u_lo = Fraction(0)
        if abs_u_lo * 114 * odd_cnt <= 1:
            quantum_ok = False  # LEMMA Q
checker.check(
    f'engine inequality |log2 u| + E/(Y_min ln2) >= ||O L3|| on '
    f'all {n_e1} E >= 1 windows',
    engine_ok,
)
checker.check(
    f'COROLLARY R chain on all {above_floor} above-floor u != 1 '
    "pairs: each sits on its own ratio's exceptional fiber "
    '(O ||O L3 - beta_u|| <= 1/114)',
    fiber_ok and above_floor > 100,
)
checker.check(
    'LEMMA Q: |log2 u| > 1/(114 O) on every qualifying pair, zero violations',
    quantum_ok,
)

# 7. LEMMA LOCK -----------------------------------------------------------
lock_ok = True
equiv_ok = True
regime = 0
teeth_ok = True
teeth_n = 0
for odd_cnt, E, nu, mA, mB, dA, _dB, E_int, Y_min, yA in windows:
    if E < 1:
        continue
    cp = E_int >> dA
    if nu < 1 or cp % 2 == 0:
        lock_ok = False
    if (cp + 3**odd_cnt * mA) % 2**nu:
        lock_ok = False  # the address law
    if (cp < 2**nu) != (E_int * (mB - 1) < 3**odd_cnt * yA):
        equiv_ok = False
    X_f = Y_min
    if 2 * E * mB <= X_f and X_f >= E:
        regime += 1
        cand = (-(3**odd_cnt) * mA) % 2**nu
        if cand == 0 or cand != cp or cp >= 2**nu:
            lock_ok = False
    if nu >= 2:
        teeth_n += 1
        if (3**odd_cnt * mA) % 2**nu == cp:
            teeth_ok = False
checker.check(
    f'LEMMA LOCK on all {n_e1} E >= 1 windows: address law '
    f"exact; c' < 2^nu equivalence exact; {regime} in-regime "
    "windows each pin c' as the unique class member below 2^nu",
    lock_ok and equiv_ok and regime > 50,
)
checker.check(
    f'teeth: the fake address law +3^O m_A (mod 2^nu) fails on '
    f'all {teeth_n} windows with nu >= 2',
    teeth_ok and teeth_n > 500,
)

# 8. the BD amplifier (FC3) ----------------------------------------------
full_census = census_ratios(33)
checker.check(
    'the height <= 33 non-3-smooth census has exactly 226 ratios',
    len(full_census) == 226,
)

bd_ratios = census_ratios(BD_H) if arguments.quick else full_census
K_TOP = 245
coverage_ok = True
kappa_worst = []
for b, a in bd_ratios:
    blo, bhi = beta_bracket(b, a)
    dlo_by_level = {}
    for k in range(3, min(K_TOP, len(q_k) - 1)):
        lo, hi = dist_bracket(q_k[k] * blo, q_k[k] * bhi)
        if lo == 0 or hi - lo > Fraction(1, 10**20):
            continue  # resonant or bracket too wide: level not usable
        dlo_by_level[k] = lo
    worst_kappa = Fraction(0)
    for j in range(1, 105):
        M = 10**j
        best_floor = Fraction(0)
        for k, dlo in dlo_by_level.items():
            if q_k[k + 1] <= 4 * M:
                continue
            fl = (dlo - Fraction(M, q_k[k + 1])) / q_k[k]
            if fl > best_floor:
                best_floor = fl
        if best_floor <= 0:
            coverage_ok = False
            break
        kappa_j = 1 / (Fraction(10 ** (j - 1)) * best_floor)
        if kappa_j > worst_kappa:
            worst_kappa = kappa_j
    kappa_worst.append(worst_kappa)
    if not coverage_ok:
        break
kmin = min(kappa_worst)
kmax = max(kappa_worst)
checker.check(
    f'BD coverage: all {len(bd_ratios)} battery ratios carry '
    'certified positive floors at every decade j <= 104 '
    '(O <= 10^104)',
    coverage_ok,
)
checker.check(
    f'BD quality: worst-decade kappa_eff in [1000, 2e6] across '
    f'the battery (min {float(kmin):.0f}, max {float(kmax):.3g})',
    kmin >= 1000 and kmax <= Fraction(2 * 10**6),
)

# CONS: BD floor <= direct scan minimum at M = 3900, small ratios
cons_ok = True
for b, a in census_ratios(7):
    blo, bhi = beta_bracket(b, a)
    # best BD floor covering M = 3900
    best_floor = Fraction(0)
    for k in range(3, 40):
        if q_k[k + 1] <= 4 * 3900:
            continue
        dlo, _ = dist_bracket(q_k[k] * blo, q_k[k] * bhi)
        fl = (dlo - Fraction(3900, q_k[k + 1])) / q_k[k]
        best_floor = max(best_floor, fl)
    scan_min = Fraction(1)
    for odd_cnt in range(1, 3901):
        _, d_hi = dist_bracket(odd_cnt * lo3 - bhi, odd_cnt * hi3 - blo)
        scan_min = min(scan_min, d_hi)
    if best_floor > scan_min:
        cons_ok = False
checker.check(
    'BD consistency: the amplified floor never exceeds the '
    'direct exact-bracket scan minimum at M = 3900 '
    '(height <= 7 ratios)',
    cons_ok,
)

controls_ok = True
for b, a in [(3, 1), (9, 1)]:
    blo, bhi = beta_bracket(b, a)
    usable = 0
    for j in range(1, 105):
        M = 10**j
        for k in range(3, min(K_TOP, len(q_k) - 1)):
            if q_k[k + 1] <= 4 * M:
                continue
            dlo, _ = dist_bracket(q_k[k] * blo, q_k[k] * bhi)
            if dlo - Fraction(M, q_k[k + 1]) > 0:
                usable += 1
                break
    if usable:
        controls_ok = False
checker.check(
    'negative controls: u = 3 and u = 9 report zero usable BD '
    'levels at every decade (the amplifier self-reports the '
    'resonant C2 reduction)',
    controls_ok,
)

# 9. LEMMA EQ: exhaustive small-cell classification -----------------------
groups = {}
for a in range(1, 12, 2):
    for b in range(1, 12, 2):
        if math.gcd(a, b) != 1:
            continue
        for nu in range(1, 11):
            for odd_cnt in range(1, 11):
                key = Fraction(2**nu * b, 3**odd_cnt * a)
                groups.setdefault(key, []).append((nu, odd_cnt, a, b))
eq_ok = True
nontrivial = 0
for cells in groups.values():
    if len(cells) < 2:
        continue
    nontrivial += 1
    for i in range(len(cells)):
        for j in range(i + 1, len(cells)):
            nu1, O1, a1, b1 = cells[i]
            nu2, O2, a2, b2 = cells[j]
            if nu1 != nu2:
                eq_ok = False
            # u1/u2 = (b1 a2)/(a1 b2) must be 3^t with t = O1 - O2
            t = O1 - O2
            if t >= 0:
                lattice = b1 * a2 == 3**t * a1 * b2
            else:
                lattice = 3 ** (-t) * b1 * a2 == a1 * b2
            if not lattice:
                eq_ok = False
checker.check(
    f'LEMMA EQ exhaustive on nu, O <= 10 x odd coprime heights '
    f'<= 11: all {nontrivial} coincidence classes sit on the '
    '3^Z lattice (equal nu, u_1/u_2 = 3^{O_1 - O_2}), none '
    'elsewhere',
    eq_ok and nontrivial >= 10,
)

# 10. the K5 benchmark bracket --------------------------------------------
V_lo = Fraction(114 * 10**12) / ln2_hi
V_hi = Fraction(114 * 10**12) / ln2_lo
# 47.19 < log2 V < 47.23  <=>  2^4719 < V^100 < 2^4723
ok_bench = (V_lo**100 > 2**4719) and (V_hi**100 < 2**4723)
checker.check(
    'K5 benchmark at O = E = 10^6: 114 * 10^12 / ln2 in '
    '(2^47.19, 2^47.23) — the 47.2-bit kill line',
    ok_bench,
)

sys.exit(checker.finish())
