#!/usr/bin/env python3
"""
s1_size_lemma_check.py — exact size-lemma package check (depth-collapse cell).

Exact-integer verification of the (S1)/(S2)/Delta size-lemma package
staged in tmp/resolve/promote/s1_size_lemma_draft.md. All objects are
built from the convergent ladder of log2 3 alone (L337(N1)'s continuant
coefficients, L618's depth continuant K); no seam, sign, or 3n+c input
enters anywhere (the c-scaling fence is structural for this lemma).

Claims checked (statement text in the draft beside this file):

  (S1) For 0 <= r <= j-2, m = j-r, P = prod_{n=r+2}^{j} a_n,
       eps_r = 4/q_{r+1} + 4/q_{r+2}:
       exact legs:
         (a) prod_{n=r+2}^{j} A_n <= K_{r,j}
         (b) K_{r,j} <= prod A_n * prod_{n=r+3}^{j} (1 + x_n),
             x_n = B_n/(A_{n-1}A_n)   [exact rational comparison]
         (c) x_n <= 8/(a_{n-1} a_n)   [exact cross-multiplication]
         (d) P <= q_j/q_{r+1} <= 2^{m-1} P   [exact]
       window (float-granularity confirmation of the symbolic form):
         p_j - p_{r+1} + log2(q_j/q_{r+1}) - (m-1) - eps_r
           <= log2 K_{r,j} <=
         p_j - p_{r+1} + log2(q_j/q_{r+1}) + log2(9)*(m-2) + eps_r
  (S2) p_j - log2(q_j+q_{j+1}) - 1.03 < log2|D_j| < p_j - log2 q_{j+1} - 0.03
  (D)  Delta(r,j) := log2|D_j| - log2 K_{r,j} - b/2   (b = p_{r+1}+p_r-2)
         >= (p_{r+1}-p_r)/2 - log2(q_j(q_j+q_{j+1})/q_{r+1})
            - log2(9)*(m-2) - eps_r - 0.03
       and Delta > 2 at the five proved-threshold pairs
       (6,8),(8,10),(8,11),(8,12),(8,13).

Sections:
  0. spot-checks inherited from the j=8 dossier: v3(K_{6,8}) = 53, the
     tie-slice identity X0+X1 = -2^84(3^53*2^401 + 3^306) with v2 = 84,
     and the m = 2 anchor K_{j-2,j} = A_j at every 2 <= j <= 13
  1. ladder + exact CF-digit certification (alternation + mediant
     crossing, big-integer comparisons — the digit list is pinned but
     certified, never trusted)
  2. exact integer legs (a)-(d) of (S1) at all 78 pairs, j <= 13
  3. window checks + true-residual report
  4. (S2) exact at j = 2..14
  5. Delta lower bound vs exact Delta at all pairs; the five pairs;
     the adaptive m = 2 row
  6. controls: the 3n-1 twin (7,11) is outside the convergent ladder

Deterministic, bounded, stdlib only. Exit 0 iff every check passes.
Report written beside this file as s1_size_lemma_output.json.
"""

import json
import math
import os
import sys

FAILURES = []
REPORT = {}


def check(name, ok, detail=""):
    tag = "PASS" if ok else "FAIL"
    print(f"  [{tag}] {name}" + (f" — {detail}" if detail else ""))
    if not ok:
        FAILURES.append(name)


def log2f(x):
    """log2 of a positive int, float-accurate on the top 64 bits."""
    L = x.bit_length()
    sh = max(0, L - 64)
    return sh + math.log2(x >> sh)


# ---------------------------------------------------------------- 1. ladder
print("== section 1: ladder + exact CF-digit certification ==")

# pinned prefix of the CF of log2 3 (certified below, never trusted)
DIGITS = [1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1, 55, 1]  # a_0..a_15
NMAX = 15
p = {-1: 1, 0: 1}
q = {-1: 0, 0: 1}
for n in range(1, NMAX + 1):
    p[n] = DIGITS[n] * p[n - 1] + p[n - 2]
    q[n] = DIGITS[n] * q[n - 1] + q[n - 2]

check("ladder anchor (q_8,p_8) = (665,1054)", (q[8], p[8]) == (665, 1054))
check("ladder anchor (q_13,p_13) = (190537,301994)",
      (q[13], p[13]) == (190537, 301994))

# alternation: theta_n = q_n*alpha - p_n > 0 iff n even  (exact compare)
alt_ok = True
for n in range(0, NMAX + 1):
    s = 1 if pow(3, q[n]) > (1 << p[n]) else -1
    if s != (1 if n % 2 == 0 else -1):
        alt_ok = False
check("alternation of theta_n, n = 0..15 (exact 3^q vs 2^p)", alt_ok)

# mediant crossing: sign(theta_n + theta_{n+1}) == sign(theta_n), i.e.
# 3^{q_n+q_{n+1}} vs 2^{p_n+p_{n+1}} lands on theta_n's side (exact).
# Together with alternation this certifies every pinned digit a_1..a_15.
med_ok = True
for n in range(0, NMAX):
    s = 1 if pow(3, q[n] + q[n + 1]) > (1 << (p[n] + p[n + 1])) else -1
    if s != (1 if n % 2 == 0 else -1):
        med_ok = False
check("mediant crossing, n = 0..14 (exact)", med_ok)

# continuant coefficients (L337(N1) / L618's statement)
JMAX = 13
A = {}
B = {}
H = {}
for n in range(2, JMAX + 1):
    a_n = DIGITS[n]
    H[n] = sum(3 ** ((a_n - 1 - t) * q[n - 1]) * 2 ** (t * p[n - 1])
               for t in range(a_n))
    A[n] = 3 ** q[n - 2] * H[n]
    B[n] = 2 ** (a_n * p[n - 1])

# depth continuants K[r][n] on the shared recurrence
K = {}
for r in range(0, JMAX - 1):
    K[r] = {r: 0, r + 1: 1}
    for n in range(r + 2, JMAX + 1):
        K[r][n] = A[n] * K[r][n - 1] + B[n] * K[r][n - 2]

D = {j: (1 << p[j]) - 3 ** q[j] for j in range(0, JMAX + 2)}

# ---------------------------------------------------------------- 0. spots
print("== section 0: spot-checks against the j = 8 dossier ==")

K68 = K[6][8]
v3 = 0
t = K68
while t % 3 == 0:
    v3 += 1
    t //= 3
check("v3(K_{6,8}) = 53 exactly", v3 == 53, f"v3={v3}")
check("K_{6,8} = A_8 = 3^53(3^306 + 2^485)",
      K68 == A[8] == 3 ** 53 * (3 ** 306 + 2 ** 485))

X0 = -(3 ** 53) * (3 ** 306 + 2 ** 485)          # -K, tie slice m_2 = b
X1 = (3 ** 53 - 2 ** 84) * 3 ** 306              # (S_1,d_1) = (358,-1) term
rhs = -(2 ** 84) * (3 ** 53 * 2 ** 401 + 3 ** 306)
check("tie-slice identity X0 + X1 = -2^84(3^53*2^401 + 3^306)",
      X0 + X1 == rhs)
v2 = 0
t = abs(X0 + X1)
while t % 2 == 0:
    v2 += 1
    t //= 2
check("v2(X0 + X1) = 84 exactly", v2 == 84, f"v2={v2}")

anchor_ok = all(K[j - 2][j] == A[j] for j in range(2, JMAX + 1))
check("m = 2 anchor K_{j-2,j} = A_j, all 2 <= j <= 13 (W2S base object)",
      anchor_ok)

# ------------------------------------------------------- 2. exact S1 legs
print("== section 2: exact integer legs of (S1), all pairs j <= 13 ==")

# cumulative products for prod A_n and the (1 + x_n) fraction
cumA = {1: 1}
for n in range(2, JMAX + 1):
    cumA[n] = cumA[n - 1] * A[n]
cumWn = {2: 1}
cumWd = {2: 1}
for n in range(3, JMAX + 1):
    cumWn[n] = cumWn[n - 1] * (A[n - 1] * A[n] + B[n])
    cumWd[n] = cumWd[n - 1] * (A[n - 1] * A[n])

xbound_ok = True
for n in range(3, JMAX + 1):
    if 8 * A[n - 1] * A[n] < DIGITS[n - 1] * DIGITS[n] * B[n]:
        xbound_ok = False
check("x_n <= 8/(a_{n-1}a_n), n = 3..13 (exact cross-mult)", xbound_ok)

pairs = [(r, j) for j in range(2, JMAX + 1) for r in range(0, j - 1)]
lower_ok = upper_ok = ratio_ok = True
for r, j in pairs:
    prodA = cumA[j] // cumA[r + 1]
    assert cumA[j] == prodA * cumA[r + 1]
    if K[r][j] < prodA:
        lower_ok = False
    # K <= prodA * Wn/Wd  <=>  K*Wd <= prodA*Wn   (empty product at m = 2)
    if j >= r + 3:
        Wn = cumWn[j] // cumWn[r + 2]
        Wd = cumWd[j] // cumWd[r + 2]
        assert cumWn[j] == Wn * cumWn[r + 2] and cumWd[j] == Wd * cumWd[r + 2]
        if K[r][j] * Wd > prodA * Wn:
            upper_ok = False
    else:
        if K[r][j] != prodA:
            upper_ok = False
    P = 1
    for n in range(r + 2, j + 1):
        P *= DIGITS[n]
    m = j - r
    if not (P * q[r + 1] <= q[j] <= (1 << (m - 1)) * P * q[r + 1]):
        ratio_ok = False
check("(a) prod A_n <= K_{r,j} at all 78 pairs (exact)", lower_ok)
check("(b) K_{r,j} <= prod A_n * prod(1+x_n) at all 78 pairs (exact)",
      upper_ok)
check("(d) P <= q_j/q_{r+1} <= 2^{m-1} P at all 78 pairs (exact)", ratio_ok)

# ------------------------------------------------------------ 3. windows
print("== section 3: the (S1) window + true residuals ==")

LOG2_9 = math.log2(9)
EPS = 1e-6
win_ok = True
max_resid = -1.0
worst_pair = None
for r, j in pairs:
    m = j - r
    eps_r = 4 / q[r + 1] + 4 / q[r + 2]
    base = p[j] - p[r + 1] + math.log2(q[j] / q[r + 1])
    lo = base - (m - 1) - eps_r
    hi = base + LOG2_9 * max(0, m - 2) + eps_r
    lk = log2f(K[r][j])
    if not (lo - EPS <= lk <= hi + EPS):
        win_ok = False
        print(f"    window MISS at (r,j)=({r},{j}): "
              f"lo={lo:.3f} lk={lk:.3f} hi={hi:.3f}")
    resid = abs(lk - base)
    if resid > max_resid:
        max_resid, worst_pair = resid, (r, j)
check("(S1) window holds at all 78 pairs", win_ok)
print(f"    true residual |log2 K - (p_j - p_(r+1)) - log2(q_j/q_(r+1))|: "
      f"max {max_resid:.4f} bits at (r,j)={worst_pair}")
REPORT["s1_max_residual_bits"] = round(max_resid, 4)
REPORT["s1_max_residual_pair"] = list(worst_pair)

# ------------------------------------------------- 3b. E_s discrepancy
print("== section 3b: standard-word height discrepancy (glue item 1) ==")

# the committed instrument's construction (combined_frame.standard_words):
# w_0 = (1,), w_1 = (2,), w_j = w_{j-1}*a_j + w_{j-2}; E = prefix sums.
words = {0: (1,), 1: (2,)}
for j in range(2, JMAX + 1):
    words[j] = words[j - 1] * DIGITS[j] + words[j - 2]
wordlen_ok = all(len(words[j]) == q[j] for j in range(0, JMAX + 1))
check("|s_j| = q_j and E_{q_j} = p_j, j <= 13",
      wordlen_ok and all(sum(words[j]) == p[j] for j in range(0, JMAX + 1)))
prefix_ok = all(words[j][:q[j - 1]] == words[j - 1]
                for j in range(2, JMAX + 1))
check("prefix property s_{j-1} = s_j[:q_{j-1}] (level-independence of E)",
      prefix_ok)

ALPHA = math.log2(3)
disc = {}
disc_ok = True
for j in range(2, JMAX + 1):
    E = 0
    mx, mn = -10.0, 10.0
    for s, e in enumerate(words[j][:-1], start=1):
        E += e
        d = E - ALPHA * s
        if d > mx:
            mx = d
        if d < mn:
            mn = d
    disc[j] = (round(mn, 4), round(mx, 4))
    if not (-1.0 < mn and mx < 1.0):
        disc_ok = False
check("|E_s - alpha*s| < 1 at every interior s, every j = 2..13", disc_ok,
      f"j=13 window [{disc[13][0]}, {disc[13][1]}]")
REPORT["height_discrepancy_by_level"] = {str(j): list(v)
                                         for j, v in disc.items()}

# ---------------------------------------------------------------- 4. (S2)
print("== section 4: (S2) exact, j = 2..14 ==")

s2_ok = True
for j in range(2, 15):
    d = abs(D[j])
    ld = log2f(d)
    lo = p[j] - math.log2(q[j] + q[j + 1]) - 1.03
    hi = p[j] - math.log2(q[j + 1]) - 0.03
    if not (lo < ld < hi):
        s2_ok = False
        print(f"    S2 MISS at j={j}: lo={lo:.3f} ld={ld:.3f} hi={hi:.3f}")
check("(S2) window holds at every j = 2..14 (|D_j| exact)", s2_ok)
REPORT["s2_j14_log2D_minus_pj"] = round(log2f(abs(D[14])) - p[14], 4)

# --------------------------------------------------------------- 5. Delta
print("== section 5: the Delta feasibility corollary ==")

delta_ok = True
delta_hi_ok = True
five = {(6, 8): None, (8, 10): None, (8, 11): None, (8, 12): None,
        (8, 13): None}
for r, j in pairs:
    m = j - r
    b = p[r + 1] + p[r] - 2
    eps_r = 4 / q[r + 1] + 4 / q[r + 2]
    delta_true = log2f(abs(D[j])) - log2f(K[r][j]) - b / 2
    bound = ((p[r + 1] - p[r]) / 2
             - math.log2(q[j] * (q[j] + q[j + 1]) / q[r + 1])
             - LOG2_9 * max(0, m - 2) - eps_r - 0.03)
    bound_hi = ((p[r + 1] - p[r]) / 2
                - math.log2(q[j] * q[j + 1] / q[r + 1])
                + (m - 1) + eps_r + 0.97)
    if bound > delta_true + EPS:
        delta_ok = False
        print(f"    Delta MISS at (r,j)=({r},{j}): "
              f"bound={bound:.2f} > true={delta_true:.2f}")
    if bound_hi < delta_true - EPS:
        delta_hi_ok = False
        print(f"    Delta upper MISS at (r,j)=({r},{j}): "
              f"bound_hi={bound_hi:.2f} < true={delta_true:.2f}")
    if (r, j) in five:
        five[(r, j)] = (round(bound, 2), round(delta_true, 2))
check("Delta lower bound <= exact Delta at all 78 pairs", delta_ok)
check("Delta upper form >= exact Delta at all 78 pairs", delta_hi_ok)
five_ok = True
for (r, j), (bnd, tru) in five.items():
    ok = tru > 2
    five_ok &= ok
    print(f"    (r,j)=({r},{j}): bound {bnd:>10.2f}  exact {tru:>10.2f}"
          f"  window ~ {round(2*tru/math.log2(3)):>6} seams")
check("Delta > 2 at the five proved-threshold pairs", five_ok)
REPORT["delta_five_pairs"] = {f"{r},{j}": v for (r, j), v in five.items()}

print("    adaptive m = 2 row (r = j-2), bound sign per level:")
m2_row = {}
for j in range(4, JMAX + 1):
    r = j - 2
    eps_r = 4 / q[r + 1] + 4 / q[r + 2]
    bound = ((p[r + 1] - p[r]) / 2
             - math.log2(q[j] * (q[j] + q[j + 1]) / q[r + 1])
             - eps_r - 0.03)
    m2_row[j] = round(bound, 2)
    print(f"      j={j:>2}: m=2 Delta bound {bound:>10.2f}"
          f"  ({'feasible' if bound > 2 else 'not by this bound'})")
REPORT["adaptive_m2_bound"] = m2_row

# ------------------------------------------------------------ 6. controls
print("== section 6: controls ==")

check("3n-1 twin: 2^11 - 3^7 = -139 and 2363 = 17*139",
      (1 << 11) - 3 ** 7 == -139 and 2363 == 17 * 139)
check("twin (q,p) = (7,11) is not a convergent pair of the ladder",
      all((q[n], p[n]) != (7, 11) for n in range(0, NMAX + 1)))
print("    c-freeness (structural): every object here is built from the")
print("    ladder alone — no seam, sign, or 3n+c input exists in this")
print("    module; the lemma is c-covariant by construction.")

# ----------------------------------------------------------------- close
REPORT["pairs_checked"] = len(pairs)
REPORT["failures"] = FAILURES
out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                   "output", "s1_size_lemma_output.json")
with open(out, "w") as fh:
    json.dump(REPORT, fh, indent=1, sort_keys=True)
print(f"report written: {out}")
print("=" * 70)
if FAILURES:
    print(f"FAILURES: {FAILURES}")
    sys.exit(1)
print("ALL SECTIONS PASSED")
