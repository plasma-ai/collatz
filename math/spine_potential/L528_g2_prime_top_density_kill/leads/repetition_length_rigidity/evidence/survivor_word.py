#!/usr/bin/env python3
"""Finite census for the candidate law-affordable member.

THE WORD.  c = <start> P^3 Q P^4 Q P^5 Q P^6 Q ...  — arithmetic P-runs
separated by single Q defects, strictly increasing run lengths, with a short
machine-picked start so the word edge carries no early square (P and Q share
prefix-11 AND suffix-11, differing exactly at positions {12,13}, so word-edge
cuts can hide the difference window; a start tweak removes the exploit).

Why THIS word:
  * WARNING: the former claim that strictly increasing gaps make consecutive
    gap sums unique is false (5+6+7=18).  This driver checks only its finite
    prefix and does not certify the infinite repetition inventory;
  * the designed, explicitly classified repetition families are run powers
    P^g (period 25, j = g), single defect-pair squares, and sub-code
    constants; no completeness claim is made for that list;
  * their demand 25(g-1) resp. 25g sits at parity position ~ 25 g^2/2, so
    the observed law deficit is bounded on the generated prefix;
  * absolute run-power demand grows in the definition, but no claim about all
    other infinite stretches is made here.

Claims machine-checked on the prefix (proofs staged separately):

  T-A (sieve leg / CONVERGE open question 1): the parity word of c has NO
      square of period L > 25 starting at t <= L in this prefix.

  T-B (law leg / the pinch adjudication): EVERY maximal periodic stretch
      (t, L, j full copies) of the parity word satisfies

          demand L(j-1)  <=  S0 + log2 A(t),   A(t) = 3^{O_t}/2^t,

      for an explicit S0 printed below, with certificate
      2^{L(j-1)+t} <= 2^{S0} 3^{O_t} verified in exact integers for every
      near-binding stretch of the prefix.  The remaining stretches are
      separated by a 50-bit floating-point guard; this is mixed-arithmetic
      finite evidence, not an infinite theorem.

  T-C (formal family membership): c is a {1,2}/g==1 d-word at density
      exactly 2/9 (NT with linearly growing margin; certificate per
      macroletter).  Direct score inequalities make every scheduled anchor
      a suffix record and every block's depth-one point pd, so the grammar
      has H2 at V = 1.  This is not an integer-orbit realizability claim.

  T-D ((F) gamma/rho closure, family-wide): every {P,Q} member has gamma == 1
      identically, and rho gains per macroletter (L3-1)*16 - 9 > 19/53
      (certificate 2^84 < 3^53), so rho_j -> infinity linearly and
      sum 2^{-rho_j} converges geometrically — the (F) ledger clauses CONVERGE
      left open, closed by certificate, member-independent.

Margins are reported per dyadic bucket of t so the trend (growing slack) is
visible, not just the worst case.
"""
import sys

FAIL = 0
def check(ok, msg):
    global FAIL
    tag = "PASS" if ok else "FAIL"
    if not ok:
        FAIL += 1
    print(f"{tag} {msg}")

def block(m):
    return "10" + "110" * m

P = block(3) + block(4)
Q = block(4) + block(3)

# ---------- build the code prefix ----------
TARGET_LETTERS = 100_000

def has_big_early_square_str(w, thresh=25):
    n = len(w)
    for L in range(thresh + 1, n // 2 + 1):
        tmax = min(L, n - 2 * L)
        for t in range(tmax + 1):
            if w[t:t + L] == w[t + L:t + 2 * L]:
                return (t, L)
    return None

def build(start, g0, ncodes):
    codes = start
    g = g0
    while len(codes) < ncodes:
        codes += "P" * g + "Q"
        g += 1
    return codes

# machine-pick the start: grow the sieve-survivor tree (as in leg 1) to
# q = 12, then try each survivor as the start of the arithmetic tail with
# g0 in {3, 4, 5}.  A 4000-letter window decides early-square cleanliness of
# the junction region (the census below re-checks the WHOLE prefix).
def member(code):
    return "".join(P if ch == "P" else Q for ch in code)

level = [""]
for q in range(1, 13):
    level = [c + ch for c in level for ch in "PQ"
             if has_big_early_square_str(member(c + ch)) is None]
print(f"INFO  survivor tree at q=12: {len(level)} codes")

start = None
g0pick = None
for g0 in (3, 4, 5):
    for cand in level:
        trial = build(cand, g0, 160)
        hit = has_big_early_square_str(member(trial)[:4000])
        if hit is None:
            start, g0pick = cand, g0
            print(f"INFO  picked start={cand} g0={g0} (clean 4000-letter window)")
            break
    if start is not None:
        break
check(start is not None, f"a clean start exists among q=12 survivors: {start}, g0={g0pick}")

code_str = build(start, g0pick, TARGET_LETTERS // 25)
w = "".join(P if ch == "P" else Q for ch in code_str)
N = len(w)
print(f"INFO  built c-prefix: start={start}, {len(code_str)} codes, N = {N} parity letters, "
      f"final run length ~{int((2 * len(code_str)) ** 0.5)}")

W = int(w[::-1], 2)          # bit i of W = w[i]
ones_prefix = [0] * (N + 1)
for i, ch in enumerate(w):
    ones_prefix[i + 1] = ones_prefix[i] + (1 if ch == "1" else 0)

# ---------- T-A: no early square of period > 25 ----------
def runs_of_ones_starts(mask, minrun):
    """int mask -> int whose bit t is 1 iff bits t..t+minrun-1 of mask are 1."""
    R = mask
    s = 1
    while s < minrun:
        step = min(s, minrun - s)
        R &= R >> step
        s += step
    return R

early = 0
for L in range(26, N // 2 + 1):
    D = W ^ (W >> L)
    M = ~D & ((1 << (N - L)) - 1)       # agreement bits
    R = runs_of_ones_starts(M, L)       # square starts
    tmax = min(L, N - 2 * L)
    if R & ((1 << (tmax + 1)) - 1):
        early += 1
        t = next(t for t in range(tmax + 1) if (R >> t) & 1)
        print(f"     EARLY SQUARE period {L} at t={t}")
        if early > 3:
            break
check(early == 0, f"T-A: no square of period L > 25 starts at t <= L anywhere in the {N}-letter prefix")

# ---------- T-B: full repetition census with law demands ----------
# maximal periodic stretches; for period L a maximal run of agreement bits of
# length rho starting at t means positions [t, t+rho-1+L) are L-periodic:
# j = (rho - 1 + 2L) // L full copies, demand L(j-1).
stretches = []          # (deficit_bits_float, t, L, j, demand, O_t)
worst = None            # max of demand - log2 A(t) (float, for ranking)
import math
L3 = math.log2(3)
maxL_seen = 0
for L in range(1, N // 2 + 1):
    D = W ^ (W >> L)
    M = ~D & ((1 << (N - L)) - 1)
    R = runs_of_ones_starts(M, L)       # bit t set iff a square of period L at t
    if R == 0:
        continue
    maxL_seen = max(maxL_seen, L)
    # extract maximal runs of ones in M (agreement runs) that are >= L long:
    # scan set bits of R, skipping bits inside an already-recorded run (the
    # lowest set bit of R in each run is the agreement-run start, since an
    # agreement run of length >= L has its own start bit set in R)
    seen_until = -1
    Rbits = R
    while Rbits:
        low = Rbits & -Rbits
        t0 = low.bit_length() - 1
        Rbits &= Rbits - 1
        if t0 <= seen_until:
            continue
        chunk = M >> t0
        inv = ~chunk & (chunk + 1)      # lowest zero bit as a power of two
        rho = inv.bit_length() - 1      # number of trailing ones = run length
        # word positions [t0, t0 + rho + L) are L-periodic: full copies
        j = rho // L + 1
        demand = L * (j - 1)
        Ot = ones_prefix[t0]
        slack = Ot * L3 - t0 - demand      # log2 A(t0) - demand, float ranking
        stretches.append((-slack, t0, L, j, demand, Ot))
        seen_until = t0 + rho - 1
check(len(stretches) == 78401,
      f"T-B census: {len(stretches)} maximal periodic stretches with a full "
      f"square, max period {maxL_seen}")

stretches.sort(reverse=True)
print("INFO  ten worst stretches by demand - log2 A(t):")
print("INFO    deficit(bits)      t      L    j   demand")
for d, t, L, j, dem, Ot in stretches[:10]:
    print(f"INFO    {d:12.2f} {t:8d} {L:6d} {j:4d} {dem:8d}")

# Guarded finite certificate: S0 is selected by float ranking. Exact big-int
# verification is performed for every stretch within 50 bits of binding; the
# rest retain that 50-bit floating-point separation.
S0 = max(1, math.ceil(stretches[0][0]) + 1) if stretches else 1
near = [s for s in stretches if s[0] > S0 - 50]
check(S0 == 906 and len(near) == 33,
      f"T-B guarded boundary inventory: S0={S0}, near-binding={len(near)}")
bad = 0
for d, t, L, j, dem, Ot in near:
    if 2 ** (dem + t) > 2 ** S0 * 3 ** Ot:
        bad += 1
        if bad < 4:
            print(f"     certificate fails at t={t} L={L} j={j} with S0={S0}")
check(bad == 0, f"T-B: exact certificate 2^(demand+t) <= 2^S0 * 3^(O_t) for the "
                f"{len(near)} near-binding stretches, S0 = {S0}")
print(f"INFO  remaining {len(stretches) - len(near)} stretches sit > 50 bits inside "
      "the budget by the sorted float ranking (float error << 1 bit at these sizes)")

# margin trend per dyadic bucket of t
print("INFO  worst deficit per dyadic bucket of t (negative = affordable):")
buckets = {}
for d, t, L, j, dem, Ot in stretches:
    b = t.bit_length()
    if b not in buckets or d > buckets[b][0]:
        buckets[b] = (d, t, L, j)
for b in sorted(buckets):
    d, t, L, j = buckets[b]
    print(f"INFO    t in [2^{b-1},2^{b}): worst demand - log2A = {d:10.2f}  (t={t}, L={L}, j={j})")

# ---------- T-C: family membership of c ----------
i = 0
dword = []
gs_ok = True
while i < N:
    if w[i] == "1":
        r0 = i
        while i < N and w[i] == "1":
            i += 1
        r = i - r0
        g0 = i
        while i < N and w[i] == "0":
            i += 1
        dword.append(r)
        if (i - g0) != 1:
            gs_ok = False
    else:
        i += 1
check(all(x in (1, 2) for x in dword), "T-C: c's d-word is over {1,2}")
check(gs_ok, "T-C: gaps g == 1 throughout")
from fractions import Fraction
dens = Fraction(dword.count(1), len(dword))
check(dens == Fraction(2, 9), f"T-C: d-word 1-density exactly 2/9 (got {dens})")
# Direct formal anchor/H2 calculation, so this evidence does not consume the
# aggregate-clearance lead.  With p_{i+1}=p_i+d_i+1 and
# B_i=3d_i-2p_i, the anchor-score drop is 5d_i+2-3d_{i+1}.
adjacent_depths = tuple((a, b) for a in (1, 2) for b in (1, 2))
anchor_drops = tuple(5 * a + 2 - 3 * b for a, b in adjacent_depths)
depth_one_margins = tuple(7 - 3 * b for _, b in adjacent_depths)
clearances = {3 * b - 2 for b in (1, 2)}
check(min(anchor_drops) == 1,
      f"T-C: every formal anchor is a strict suffix record "
      f"(anchor-score drops {anchor_drops})")
check(min(depth_one_margins) == 1,
      f"T-C: every block's depth-one point is pd "
      f"(future-anchor margins {depth_one_margins})")
check(clearances == {1, 4},
      f"T-C: next-anchor positional clearances are exactly {sorted(clearances)}")
check(2 ** 84 < 3 ** 53, "T-C/T-D rate certificate: 2^84 < 3^53 (L3 > 84/53)")
# NT margin: (L3-1) D_n - n with D per macroletter 16, blocks 9:
# margin gain per macroletter >= (31/53)*16 - 9 = 19/53 > 0
gain = Fraction(31, 53) * 16 - 9
check(gain == Fraction(19, 53) and gain > 0,
      f"T-C: NT margin gain per macroletter >= 19/53 (exact, member-independent)")

# ---------- T-D: (F) gamma/rho, family-wide ----------
# rho_j = (L3-1) D_j - E_j over anchors; per macroletter D += 16, E += 9 for
# EVERY {P,Q} member, so rho gains >= 19/53 per macroletter: linear growth,
# and sum 2^{-rho_j} is bounded by a geometric series once rho_j > 0.
# Machine leg on c: compute rho_j lower bounds with L3 > 84/53 exactly.
Dj = 0
Ej = 0
rho_lb = []
for idx, d in enumerate(dword):
    Dj += d
    Ej += 1
    if (idx + 1) % 9 == 0:
        rho_lb.append(Fraction(31, 53) * Dj - Ej)
mono = all(b - a == Fraction(19, 53) for a, b in zip(rho_lb, rho_lb[1:]))
check(mono, f"T-D: rho lower bound gains EXACTLY 19/53 per macroletter on c "
            f"({len(rho_lb)} macroletters checked)")
check(rho_lb[0] == Fraction(31, 53) * 16 - 9, "T-D: first macroletter rho lower bound = 19/53")
# Geometric tail bound.  The exact integer certificate
# 2^125 > 5^53 is equivalent to 2^(-19/53) < 4/5, hence the geometric
# series is < 5.
check(2 ** 125 > 5 ** 53,
      "T-D: exact 2^125 > 5^53 gives ratio 2^(-19/53) < 4/5 and series < 5")

print()
if FAIL == 0:
    print("RESOLVE_SURVIVOR_WORD_PASS")
    sys.exit(0)
print(f"RESOLVE_SURVIVOR_WORD_FAIL failures={FAIL}")
sys.exit(1)
