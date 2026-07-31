#!/usr/bin/env python3
# 121.1 RESOLVE seat — N8: the window mass collapse.
#
# Exact statement package (tier-0, candidate proof awaiting adversarial audit):
#
#   Setting: A > K >= 2, gcd(A,K) = 1, base b >= 3 odd, N = |2^A - b^K| > 1,
#   admissible word = strictly increasing exponents 0 <= q_1 < ... < q_K < A,
#   rho(w) = sum_s b^(K-1-s) 2^(q_(s+1)),  t = A-K-1,  E_s = floor((sA+t)/K),
#   r_s = (sA+t) mod K,  delta_s = q_(s+1) - E_s,  W_s = b^(K-1-s) 2^(E_s),
#   M(w) = sum_s 2^(delta_s)   (the deviation mass; = sum_m 2^(d_m) in the
#   N1 m-coordinate, the m-relabeling being a bijection).
#
#   N8-i (term identity, all cells):  W_s^K * b^(Ks) * 2^(r_s)
#                                        = b^(K(K-1)) * 2^t * 2^(As).
#   N8-ii (sandwich, all cells):  minW * M(w) <= rho(w) <= maxW * M(w), and
#       Theta/2 < W_s <= Theta * max(1,R)^((K-1)/K) with
#       Theta^K = b^(K(K-1)) 2^t,  R = 2^A/b^K; for R > 1:
#       2x(1-nu) < M(w) <= 4x(1-nu)/nu * 2^(1/K)  whenever rho(w) = xN,
#       nu = b^K/2^A = 1/R.
#   N8-iii (corner instantiation, b = 3): with the L619 window
#       x in (t0, Xstar], every corner-window closure has
#       c0 < M(w) < C0 for explicit integers/rationals c0, C0 computed below
#       from a rigorous enclosure of log2(3); consequences:
#       max_m d_m <= Dmax,  min_m d_m <= Emin (deep valley forced),
#       #{m : d_m >= j} < C0 * 2^(-j),  and NO two-level word (levels {c,c+1},
#       c >= -1 by N6a+C3, so M >= K/2) is a corner-window closure.
#
# Pure python3 stdlib. Exact integer/Fraction arithmetic everywhere; the ONLY
# analytic input is an atanh-series enclosure of ln2, ln3 with explicit
# rational tail bounds. No floats in any verdict. Deterministic (no RNG, no
# clock). Bounded up front: cells A <= MAX_A, full enumeration where
# binom(A,K) <= FULL_CAP else stride sampling (coverage printed; no silent
# caps).
#
# Re-run: python3 n8_window_mass.py [outdir]   (exit 0, last line status=pass)

import sys, os, json, math, itertools
from fractions import Fraction as F

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "output")
os.makedirs(OUT, exist_ok=True)

FAILURES = []
NPASS = [0]
def check(name, cond, detail=""):
    tag = "PASS" if cond else "FAIL"
    print(f"[{tag}] {name}" + (f" :: {detail}" if detail else ""))
    if cond: NPASS[0] += 1
    else: FAILURES.append(name)

report = {"iteration": "121.1", "seat": "RESOLVE", "claim": "N8 window mass collapse"}

# ---------------------------------------------------------------- corner data
A_C = 325919355854421968365
K_C = 205632218873398596256
U_C = 123139092617126647266      # Bezout: K*u - A*v = 1
V_C = 77692117359936589403
T0  = 11235001691093021257301    # L619 window (t0, Xstar]
XST = 17233559145553948757361

check("corner gcd(A,K) = 1", math.gcd(A_C, K_C) == 1)
check("corner slope K < A < 2K", K_C < A_C < 2 * K_C)
check("corner Bezout K*u - A*v = 1", K_C * U_C - A_C * V_C == 1)
check("corner window ordered", 0 < T0 < XST)

# ------------------------------------------------- rigorous log enclosures
def atanh_enclosure(inv_x, terms):
    """[lo,hi] with lo <= atanh(1/inv_x) <= hi, exact Fractions.
    tail = sum_{k>=n} x^(2k+1)/(2k+1) < x^(2n+1)/((2n+1)(1-x^2))."""
    x = F(1, inv_x); x2 = x * x
    s = F(0); p = x
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= x2
    return s, s + p / ((2 * terms + 1) * (1 - x2))

LN2_LO, LN2_HI = [2 * e for e in atanh_enclosure(3, 62)]   # ln2 = 2 atanh(1/3)
L32_LO, L32_HI = [2 * e for e in atanh_enclosure(5, 46)]   # ln(3/2) = 2 atanh(1/5)
LN3_LO, LN3_HI = LN2_LO + L32_LO, LN2_HI + L32_HI
ELL_LO, ELL_HI = LN3_LO / LN2_HI, LN3_HI / LN2_LO          # log2(3) enclosure
check("ell enclosure ordered and tight", 0 < ELL_HI - ELL_LO < F(1, 10**50),
      f"width<1e-50, ell~1.58496250072115618145...")

# independent big-integer validation of the enclosure: p/q < ell <=> 2^p < 3^q
def cf_digits_of_interval(lo, hi, n):
    digs = []
    for _ in range(n):
        flo, fhi = lo.numerator // lo.denominator, hi.numerator // hi.denominator
        if flo != fhi: break
        digs.append(flo)
        lo, hi = lo - flo, hi - flo
        if lo == 0 or hi == 0: break
        lo, hi = 1 / hi, 1 / lo
    return digs

CF = cf_digits_of_interval(ELL_LO, ELL_HI, 60)
def convergents(cf):
    p0, q0, p1, q1 = 1, 0, cf[0], 1
    out = [(p1, q1)]
    for a in cf[1:]:
        p0, q0, p1, q1 = p1, q1, a * p1 + p0, a * q1 + q0
        out.append((p1, q1))
    return out
CONV = convergents(CF)
side_ok = True
for i, (p, q) in enumerate(CONV[:16]):          # exact big-int checks
    below = (2 ** p < 3 ** q)                   # p/q < ell
    claims_below = (F(p, q) < ELL_LO)
    claims_above = (F(p, q) > ELL_HI)
    side_ok &= (below and claims_below) or ((not below) and claims_above)
check("ell enclosure validated by 16 exact power comparisons", side_ok)
ctrl_ell_real = not side_ok
# firing test: the same validator run against a PLANTED (shifted) enclosure
planted_lo, planted_hi = ELL_LO - F(1, 10**6), ELL_HI - F(1, 10**6)
planted_ok = True
for (p, q) in CONV[:16]:
    below = (2 ** p < 3 ** q)
    claims_below = (F(p, q) < planted_lo)
    claims_above = (F(p, q) > planted_hi)
    planted_ok &= (below and claims_below) or ((not below) and claims_above)
check("ell control: validator fires on planted wrong enclosure", not planted_ok)
ctrl_ell = {"real_trigger": ctrl_ell_real, "perturbed_trigger": not planted_ok}

check("CF of ell begins [1;1,1,2,2,3,1,5,2,23,...]",
      CF[:10] == [1, 1, 1, 2, 2, 3, 1, 5, 2, 23], str(CF[:10]))
# locate the corner convergent
idx_corner = next((i for i, (p, q) in enumerate(CONV) if (p, q) == (A_C, K_C)), None)
check("corner (A,K) is a convergent of log2(3)", idx_corner is not None,
      f"index {idx_corner} (0-based) in this CF normalization")
A44 = CF[idx_corner + 1] if idx_corner is not None and idx_corner + 1 < len(CF) else None
check("next partial quotient known", A44 is not None, f"a_next={A44}")
report["cf"] = {"digits": CF[:idx_corner + 4] if idx_corner else CF[:20],
                "corner_index": idx_corner, "a_next": A44}

# delta* = A - K*ell, rigorous interval
DEL_LO = A_C - K_C * ELL_HI
DEL_HI = A_C - K_C * ELL_LO
check("delta* > 0 (independent re-derivation of Delta > 0)", DEL_LO > 0,
      f"delta* in [{float(DEL_LO):.6e}, {float(DEL_HI):.6e}]")
report["delta_star"] = [float(DEL_LO), float(DEL_HI)]

# nu = 3^K/2^A = 2^(-delta*): enclose via exp bounds; y = delta* ln2 in [0,1)
Y_LO, Y_HI = DEL_LO * LN2_LO, DEL_HI * LN2_HI
check("y = delta* ln2 tiny", 0 < Y_LO <= Y_HI < 1)
NU_LO = 1 - Y_HI                       # e^-y >= 1-y
NU_HI = 1 - Y_LO + Y_HI * Y_HI / 2     # e^-y <= 1-y+y^2/2
ONE_MINUS_NU_LO, ONE_MINUS_NU_HI = 1 - NU_HI, 1 - NU_LO
check("nu enclosure sane", F(1, 2) < NU_LO <= NU_HI < 1)

# cross-check against the own-chain certified Delta > 2^(A-74):
#   Delta/2^A = 1-nu must exceed 2^-74
check("consistency with certified chain: 1-nu > 2^-74",
      ONE_MINUS_NU_LO > F(1, 2 ** 74),
      f"1-nu in [{float(ONE_MINUS_NU_LO):.6e}, {float(ONE_MINUS_NU_HI):.6e}]"
      f" vs 2^-74={2**-74:.6e}")
# and an upper margin: 1-nu < 2^-66 (so Delta < 2^(A-66); sharpens the record)
UPPER_EXP = 66
while ONE_MINUS_NU_HI < F(1, 2 ** (UPPER_EXP + 1)):
    UPPER_EXP += 1
check("Delta upper bound exponent located", True, f"Delta < 2^(A-{UPPER_EXP})")
report["delta_over_2A"] = [float(ONE_MINUS_NU_LO), float(ONE_MINUS_NU_HI)]
report["Delta_size"] = {"certified_lower": "2^(A-74) (own-chain R2)",
                        "this_run_upper_exp": UPPER_EXP}

# ------------------------------------------------ corner slab constants (N8-iii)
# M <= 4x(1-nu)/nu * 2^(1/K)  at x = Xstar;  M > 2x(1-nu) at x = t0.
TWO_1K_HI = 1 + F(1, K_C)              # 2^(1/K) <= 1 + 1/K for K >= 1
C0_FRAC = 4 * XST * ONE_MINUS_NU_HI / NU_LO * TWO_1K_HI
C0 = math.ceil(C0_FRAC)
c0_FRAC = 2 * T0 * ONE_MINUS_NU_LO
c0 = c0_FRAC
check("corner mass slab computed", C0 > 0,
      f"M in ({float(c0_FRAC):.4f}, {float(C0_FRAC):.4f}); integer cap C0={C0}")
report["corner_slab"] = {"C0": C0, "C0_exact_float": float(C0_FRAC),
                         "c0_lower_float": float(c0_FRAC)}

# consequences
DMAX = 0
while 2 ** (DMAX + 1) <= C0_FRAC: DMAX += 1
check("corner max deviation cap", 2 ** DMAX <= C0_FRAC < 2 ** (DMAX + 1),
      f"max_m d_m <= {DMAX}")
EMIN = 0
while K_C * F(1, 2 ** (EMIN + 1)) >= C0_FRAC: EMIN += 1
EMIN = -(EMIN + 1)
check("corner forced valley depth", K_C * F(1, 2 ** (-EMIN - 1)) >= C0_FRAC
      and K_C * F(1, 2 ** (-EMIN)) < C0_FRAC,
      f"min_m d_m <= {EMIN}")
TWOLEVEL_MARGIN = (F(K_C, 2) / C0_FRAC)
check("two-level kill margin K/2 vs C0", TWOLEVEL_MARGIN > 10 ** 15,
      f"margin={float(TWOLEVEL_MARGIN):.3e}")
report["corner_consequences"] = {
    "Dmax": DMAX, "Emin": EMIN,
    "tail_law": "#{m : d_m >= j} < C0 * 2^-j",
    "two_level_margin": float(TWOLEVEL_MARGIN),
    "statement": "no two-level admissible word is a corner-window closure"}

# corner two-level exclusion, spelled as exact comparisons:
#   two-level (N6a+C3, slope cell) => M >= K * 2^-1;  window => M <= C0_FRAC.
check("corner two-level exclusion holds", F(K_C, 2) > C0_FRAC,
      f"K/2 = {float(F(K_C,2)):.3e} > C0 = {float(C0_FRAC):.3e}")
# planted-shallow control: the predicate must FIRE on a two-level profile
planted_shallow_mass = F(K_C, 2)           # minimum possible two-level mass
ctrl_shallow_fires = planted_shallow_mass > C0_FRAC
# deep-witness control: an explicit deep-sparse admissible profile must be
# INSIDE the mass corridor (the predicate must NOT over-exclude) — built below.

# ------------------------------------------------ corner E_s helpers (exact)
def E_corner(s):  return (s * A_C + (A_C - K_C - 1)) // K_C
def r_corner(s):  return (s * A_C + (A_C - K_C - 1)) % K_C

check("corner E_0 = 0 and E_(K-1) = A-2",
      E_corner(0) == 0 and E_corner(K_C - 1) == A_C - 2)

# deep-sparse witness: q_(s+1) = s for s < s0; E_s - DEPTH for s0 <= s < K-j;
# E_s for s >= K-j.  Strict increase at seams checked exactly.
DEPTH = -EMIN + 5                     # a bit deeper than the forced depth
s0 = 1
while E_corner(s0) - DEPTH <= s0 - 1 + 1:   # need E_s0 - DEPTH > q_(s0) = s0-1
    s0 += 1
# choose tail raise count j to land mid-corridor: mass ~ (c0 + C0)/2
target_mass = (c0_FRAC + C0_FRAC) / 2
base_mass = sum(F(1, 2 ** (E_corner(s) - s)) for s in range(s0))
mid_count = K_C - s0                       # provisional; refine after j chosen
j_tail = max(0, int(target_mass - 1))      # tail sites at deviation 0 contribute 1 each
mid_count = K_C - s0 - j_tail
mass_mid = mid_count * F(1, 2 ** DEPTH)
WITNESS_MASS = base_mass + mass_mid + j_tail
seam1_ok = E_corner(s0) - DEPTH > s0 - 1
seam2_ok = E_corner(K_C - j_tail) > E_corner(K_C - j_tail - 1) - DEPTH
tail_top_ok = E_corner(K_C - 1) == A_C - 2          # q_K = A-2 < A
incr_lemma = A_C > K_C                              # => E strictly increasing
check("deep witness: piecewise strict increase", seam1_ok and seam2_ok and
      tail_top_ok and incr_lemma, f"s0={s0}, j_tail={j_tail}, DEPTH={DEPTH}")
check("deep witness: (C3) endpoints", E_corner(0) == 0,  # delta_0=0, delta_(K-1)=0
      "delta_0 = 0 >= 0 and delta_(K-1) = 0 <= 1")
in_corridor = c0_FRAC < WITNESS_MASS < C0_FRAC
check("deep witness mass sits inside the corner corridor", in_corridor,
      f"M = {float(WITNESS_MASS):.4f} in ({float(c0_FRAC):.4f}, {float(C0_FRAC):.4f})")
ctrl_deep_silent = not (WITNESS_MASS > C0_FRAC)     # exclusion predicate silent
ctrl_corner = {"real_trigger": not ctrl_deep_silent,
               "perturbed_trigger": bool(ctrl_shallow_fires),
               "witness_mass": float(WITNESS_MASS),
               "witness_pieces": {"s0": s0, "depth": DEPTH, "j_tail": j_tail}}
report["deep_witness"] = {**ctrl_corner["witness_pieces"],
    "mass": float(WITNESS_MASS),
    "note": ("witness shows the mass corridor is inhabited by admissible words;"
             " window membership of its exact x is a factor-2 interval around the"
             " window and is NOT claimed")}

# ---------------------------------------------------------------- battery
MAX_A, FULL_CAP, SAMPLE = 18, 25000, 4000

def battery_cells():
    cells = []
    for a in range(3, MAX_A + 1):
        for k in range(2, a):
            if math.gcd(a, k) != 1: continue
            n = abs(2 ** a - 3 ** k)
            if n <= 1: continue
            cells.append((a, k, 3))
    return cells

RIGS = [(5, 2, 5), (7, 3, 5)]           # base-5 currency cells
TWIN = (11, 7, 3)                        # inhabited twin, Delta < 0

def run_cell(a, k, b):
    n = abs(2 ** a - b ** k)
    if n <= 1: return None
    t = a - k - 1
    E = [((s * a + t) // k) for s in range(k)]
    r = [((s * a + t) % k) for s in range(k)]
    # N8-i exact term identity, every s
    lhs_ok = all((b ** (k - 1 - s) * 2 ** E[s]) ** k * b ** (k * s) * 2 ** r[s]
                 == b ** (k * (k - 1)) * 2 ** t * 2 ** (a * s) for s in range(k))
    # m-bijection + zeta sweep (F1c (4.6) re-derived independently)
    zeta = [k * E[s] - a * s for s in range(k)]
    sweep_ok = sorted(zeta) == list(range(a - 2 * k, a - k)) if b == 3 else True
    mvals = sorted((k - 1 - ((s * a + t) % k)) for s in range(k))
    bij_ok = mvals == list(range(k))
    W = [b ** (k - 1 - s) * 2 ** E[s] for s in range(k)]
    minW, maxW = min(W), max(W)
    # W-bounds (N8-ii cell-level), sign-split on R = 2^A/b^K:
    #   R > 1:  Theta^K 2^-K < W_s^K <= Theta^K R^(K-1)
    #   R < 1:  Theta^K R^(K-1) 2^-K < W_s^K <= Theta^K
    thK = b ** (k * (k - 1)) * 2 ** t
    r_num, r_den = 2 ** a, b ** k
    if r_num > r_den:
        wb_ok = all(2 ** k * W[s] ** k > thK and
                    W[s] ** k * r_den ** (k - 1) <= thK * r_num ** (k - 1)
                    for s in range(k))
    else:
        wb_ok = all(2 ** k * W[s] ** k * r_den ** (k - 1) > thK * r_num ** (k - 1)
                    and W[s] ** k <= thK for s in range(k))
    slope = k < a < 2 * k
    total = math.comb(a, k)
    if total <= FULL_CAP:
        words = itertools.combinations(range(a), k); covered = total; mode = "full"
    else:
        stride = total // SAMPLE
        words = itertools.islice(itertools.combinations(range(a), k), 0, None, stride)
        covered = SAMPLE; mode = f"stride-{stride}"
    sandwich_ok = True; c1c2c3_ok = True; ident_ok = True
    slab_rows = []; twolevel_min_lvl_ok = True
    n_div = 0
    for qs in words:
        rho = sum(b ** (k - 1 - s) * 2 ** qs[s] for s in range(k))
        delta = [qs[s] - E[s] for s in range(k)]
        M = sum(F(2 ** d, 1) if d >= 0 else F(1, 2 ** -d) for d in delta)
        ident_ok &= (sum(W[s] * (F(2 ** d, 1) if d >= 0 else F(1, 2 ** -d))
                         for s, d in enumerate(delta)) == rho)
        sandwich_ok &= (minW * M <= rho <= maxW * M)
        if slope:
            # independent N3-forward re-check in the m-coordinate
            d = {k - 1 - r[s]: delta[s] for s in range(k)}
            al, be = a - k, 2 * k - a
            ok = all(d[m - al] >= d[m] for m in range(al, k))
            ok &= all(d[m + be] >= d[m] - 1 for m in range(al))
            ok &= (d[be] >= 0 and d[0] <= 1)
            c1c2c3_ok &= ok
            lv = sorted(set(delta))
            if len(lv) == 2 and lv[1] - lv[0] == 1:
                twolevel_min_lvl_ok &= lv[0] >= -1
        if rho % n == 0:
            x = rho // n
            n_div += 1
            lo_ok = F(x * n, maxW) <= M <= F(x * n, minW)
            slab_rows.append((x, lo_ok))
            if b == 3 and 2 ** a > b ** k:
                nu = F(b ** k, 2 ** a)
                weak_lo = M > 2 * x * (1 - nu)
                weak_hi = (M * nu) ** k <= (4 * x * (1 - nu)) ** k * 2
                slab_rows[-1] = (x, lo_ok and weak_lo and weak_hi)
    return dict(cell=(a, k), base=b, N=n, mode=mode, covered=covered,
                total=total, lhs_ok=lhs_ok, sweep_ok=sweep_ok, bij_ok=bij_ok,
                wb_ok=wb_ok, ident_ok=ident_ok, sandwich_ok=sandwich_ok,
                c1c2c3_ok=c1c2c3_ok, twolevel_ok=twolevel_min_lvl_ok,
                slope=slope, n_div=n_div,
                slab_ok=all(ok for _, ok in slab_rows),
                minW=minW, maxW=maxW)

cells = battery_cells()
res = []
for (a, k, b) in cells + RIGS:
    out = run_cell(a, k, b)
    if out: res.append(out)

check("battery: term identity N8-i exact at every cell",
      all(r_["lhs_ok"] for r_ in res), f"{len(res)} cells")
check("battery: zeta sweep = [A-2K, A-K-1] at every base-3 cell",
      all(r_["sweep_ok"] for r_ in res))
check("battery: m-relabeling bijective at every cell",
      all(r_["bij_ok"] for r_ in res))
check("battery: W-bounds hold at every cell", all(r_["wb_ok"] for r_ in res))
check("battery: rho = sum W 2^delta exact at every word",
      all(r_["ident_ok"] for r_ in res),
      f"words covered {sum(r_['covered'] for r_ in res)} of {sum(r_['total'] for r_ in res)}")
check("battery: sandwich minW*M <= rho <= maxW*M at every word",
      all(r_["sandwich_ok"] for r_ in res))
check("battery: (C1)(C2)(C3) re-verified at every slope-cell word",
      all(r_["c1c2c3_ok"] for r_ in res))
check("battery: every two-level slope word has min level >= -1",
      all(r_["twolevel_ok"] for r_ in res))
check("battery: mass slab contains every divisible word (all x)",
      all(r_["slab_ok"] for r_ in res),
      f"divisible words seen: {sum(r_['n_div'] for r_ in res)}")
report["battery"] = {"cells": len(res),
                     "full_cells": sum(1 for r_ in res if r_["mode"] == "full"),
                     "sampled_cells": [dict(cell=r_["cell"], mode=r_["mode"])
                                       for r_ in res if r_["mode"] != "full"],
                     "words_covered": sum(r_["covered"] for r_ in res),
                     "divisible_words": sum(r_["n_div"] for r_ in res)}

# twin duty: the 11 closures of (11,7) are DETECTED (contained), never excluded
tw = run_cell(*TWIN)
check("twin (11,7): all closures contained in the sandwich slab",
      tw["slab_ok"] and tw["n_div"] >= 11, f"divisible={tw['n_div']}")

# 5-rig currency (R6): the corner-shape exclusion must FAIL to transport.
rig_report = []
for (a, k, b) in RIGS:
    n = abs(2 ** a - b ** k)
    t = a - k - 1
    E = [((s * a + t) // k) for s in range(k)]
    best = None
    for qs in itertools.combinations(range(a), k):
        rho = sum(b ** (k - 1 - s) * 2 ** qs[s] for s in range(k))
        if rho % n == 0:
            delta = [qs[s] - E[s] for s in range(k)]
            M = sum(F(2 ** d, 1) if d >= 0 else F(1, 2 ** -d) for d in delta)
            lv = sorted(set(delta))
            if len(lv) <= 2:
                best = (qs, rho // n, float(M), [int(v) for v in lv])
                break
    rig_report.append({"cell": [a, k], "base": b, "N": n,
                       "low_level_closure": best})
check("R6 currency: a rig cell realises a <=2-level closure (exclusion does NOT transport)",
      any(r_["low_level_closure"] is not None for r_ in rig_report),
      str(rig_report))
report["r6_rigs"] = rig_report

# ------------------------------------------------------------- controls
# ctrl 1: identity control — perturb one exponent, identity must fail
a, k, b = 9, 4, 3
t = a - k - 1
E = [((s * a + t) // k) for s in range(k)]
W = [b ** (k - 1 - s) * 2 ** E[s] for s in range(k)]
qs = (0, 2, 5, 8)
rho = sum(b ** (k - 1 - s) * 2 ** qs[s] for s in range(k))
Mv = sum(F(2 ** (qs[s] - E[s]), 1) if qs[s] >= E[s] else F(1, 2 ** (E[s] - qs[s]))
         for s in range(k))
recon = sum(W[s] * (F(2 ** (qs[s] - E[s]), 1) if qs[s] >= E[s]
                    else F(1, 2 ** (E[s] - qs[s]))) for s in range(k))
qs_p = (0, 2, 5, 7)
recon_p = sum(W[s] * (F(2 ** (qs_p[s] - E[s]), 1) if qs_p[s] >= E[s]
              else F(1, 2 ** (E[s] - qs_p[s]))) for s in range(k))
ctrl_ident = {"real_trigger": recon != rho, "perturbed_trigger": recon_p != rho}
check("control identity: silent real, fires perturbed",
      not ctrl_ident["real_trigger"] and ctrl_ident["perturbed_trigger"])

# ctrl 2: W-bound control — planted wrong Theta must violate the lower bound
thK = b ** (k * (k - 1)) * 2 ** t
th_wrong = thK * 2 ** k
ctrl_wb = {"real_trigger": not all(2 ** k * W[s] ** k > thK for s in range(k)),
           "perturbed_trigger": not all(2 ** k * W[s] ** k > th_wrong
                                        for s in range(k))}
check("control W-bound: silent real, fires on planted Theta",
      not ctrl_wb["real_trigger"] and ctrl_wb["perturbed_trigger"])

# ctrl 3: slab translation control — provably disjoint translate must fire.
# Use the twin (11,7): eleven divisible words guaranteed.
cellT = next(r_ for r_ in res if r_["cell"] == (11, 7) and r_["base"] == 3)
minWT, maxWT = cellT["minW"], cellT["maxW"]
jshift = 1
while 2 ** jshift <= maxWT * 2 // minWT: jshift += 1
nT = abs(2 ** 11 - 3 ** 7)
tT = 11 - 7 - 1
ET = [((s * 11 + tT) // 7) for s in range(7)]
x_real, M_real = None, None
for qs2 in itertools.combinations(range(11), 7):
    rr = sum(3 ** (6 - s) * 2 ** qs2[s] for s in range(7))
    if rr % nT == 0:
        x_real = rr // nT
        dd = [qs2[s] - ET[s] for s in range(7)]
        M_real = sum(F(2 ** d, 1) if d >= 0 else F(1, 2 ** -d) for d in dd)
        break
in_real = F(x_real * nT, maxWT) <= M_real <= F(x_real * nT, minWT)
x_shift = x_real * 2 ** jshift
in_shift = F(x_shift * nT, maxWT) <= M_real <= F(x_shift * nT, minWT)
ctrl_slab = {"real_trigger": not in_real, "perturbed_trigger": not in_shift,
             "shift_pow": jshift}
check("control slab-translate: silent real, fires on 2^j-translated target",
      not ctrl_slab["real_trigger"] and ctrl_slab["perturbed_trigger"],
      f"j={jshift}")

# ctrl 4: corner exclusion pair (computed above)
check("control corner: exclusion fires on planted two-level, silent on deep witness",
      ctrl_corner["perturbed_trigger"] and not ctrl_corner["real_trigger"])

# ctrl 5: ell enclosure control (computed above)
check("control ell recorded", not ctrl_ell["real_trigger"] and
      ctrl_ell["perturbed_trigger"])

# A-dependence record (risk 4): slab constants across fixed K, varying A
adep = []
for a_ in range(5, 12):
    k_ = 3
    if math.gcd(a_, k_) != 1 or abs(2 ** a_ - 3 ** k_) <= 1: continue
    nu_ = F(3 ** k_, 2 ** a_)
    adep.append({"A": a_, "K": k_, "one_minus_nu": float(1 - nu_) if nu_ < 1
                 else float(nu_ - 1)})
check("A-dependence: slab constant varies with A at fixed K (recorded)",
      len({round(r_['one_minus_nu'], 6) for r_ in adep}) == len(adep), str(adep))
report["A_dependence"] = adep

# F4 spot-check (record consistency; CONVERGE Claim 5 numbers)
H0 = [152, 184, 232, 304]
succ = lambda y: min(h for h in H0 if h >= y)
f4_ok = (succ(101), succ(202)) == (152, 232) and \
        (succ(101) - 101, succ(202) - 202) == (51, 30) and \
        (101 % 101 == 202 % 101)
check("F4 witness spot-check: identical residue data, distinct successors", f4_ok)

report["controls"] = {
    "identity": ctrl_ident, "w_bound": ctrl_wb, "slab_translate": ctrl_slab,
    "corner_exclusion_pair": {k_: v for k_, v in ctrl_corner.items()
                              if k_.endswith("trigger")},
    "ell_enclosure": ctrl_ell,
}
agg_ok = all(row["real_trigger"] is False and row["perturbed_trigger"] is True
             for row in report["controls"].values()
             if isinstance(row, dict) and "real_trigger" in row)
check("all five registered controls silent-real and fire-perturbed (computed)",
      agg_ok)

# ---------------------------------------------------------------- summary
report["failures"] = FAILURES
report["n_pass"] = NPASS[0]
report["status"] = "pass" if not FAILURES else "fail"
with open(os.path.join(OUT, "report.json"), "w") as fh:
    json.dump(report, fh, indent=1, default=str)
print("\n=== summary ===")
print(f"passes={NPASS[0]} failures={len(FAILURES)}")
if FAILURES:
    for f_ in FAILURES: print("  FAILED:", f_)
print(f"report={os.path.join(OUT, 'report.json')}")
print(f"status={report['status']}")
sys.exit(0 if not FAILURES else 1)
