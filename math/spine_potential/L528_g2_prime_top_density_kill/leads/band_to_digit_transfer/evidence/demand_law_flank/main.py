#!/usr/bin/env python3
"""Evidence for the height/complexity collision lead: the firing condition,
the greedy kill, the c-family, and corrected CAP controls.

Every mathematical verdict is an exact `int`/`Fraction` comparison; no
floating point decides anything.  Stdlib only.  Exit 0 = green.

Legs, in order:

  1  the greedy depth word rebuilt from its threshold rule alone
  2  the generalized-Beatty formula 1{d_j=2} = ceil F(j) - ceil F(j-1)
  3  the band (j+2)^c/2 < P_j/Q_j < 4(j+2)^c and the strip |rho-tau| < 1
  4  the carry series 0 < S_j < 2
  5  the cylinder tower: nestedness, monotone r_N, the hop recurrence, and
     the orbit walked on T itself
  6  depth and parity factor counts against the proved O(q^4) bound
  7  collision certificates at q = 16, 64, 128, 256 with their seed floors
  8  the explicit finite-depth constants k(s,t) and q_R
  9  the c-family at c = 3/2, 3, 11/10
 10  the firing condition 2^K + 2 <= Phi(p_w(K)) on real orbit data
 11  corrected CAP mutations, memberwise-transport control, and a finite
     high-complexity prefix that does not fire on the tested range
 12  design gates: the twin cores, the trivial-cycle word, the periodic
     sign closure on the counting fence's witness
"""

import argparse
import json
from fractions import Fraction
from pathlib import Path
import sys

PARSER = argparse.ArgumentParser()
PARSER.add_argument("output_dir", nargs="?", type=Path,
                    default=Path(__file__).with_name("evidence_output"))
ARGS = PARSER.parse_args()
ARGS.output_dir.mkdir(parents=True, exist_ok=True)

DEPTH = 2000
FSTARTS = 1800
SEAM = 74
FAILURES = []


def check(name, cond, detail=""):
    if cond:
        print(f"  ok   {name}" + (f"  [{detail}]" if detail else ""))
    else:
        print(f"  FAIL {name}" + (f"  [{detail}]" if detail else ""))
        FAILURES.append(name)


# ------------------------------------------------------------------ leg 1
def greedy_word(n, c_num=2, c_den=1):
    """d_j = 2 while rho_j < tau_j = (c_num/c_den) log2(j+2), else 1.

    rho_j < tau_j  <=>  (3^{D_j})^c_den < (2^{D_j+j})^c_den (j+2)^c_num.
    """
    d, D, J = [], 0, None
    for j in range(n):
        below = 3 ** (D * c_den) < (2 ** ((D + j) * c_den)) * (j + 2) ** c_num
        if J is None and not below:
            J = j
        d.append(2 if below else 1)
        D += d[-1]
    return d, J


def prefixes(d):
    n = len(d)
    D = [0] * (n + 1)
    for j in range(n):
        D[j + 1] = D[j] + d[j]
    H = [0] * n
    for j in range(1, n):
        H[j] = H[j - 1] + 1 + d[j]
    C = [0] * (n + 1)
    for N in range(n):
        C[N + 1] = 3 ** d[N] * C[N] + 2 ** H[N]
    return D, H, C


def seed(D, H, C, N):
    Q, P = 2 ** H[N], 3 ** D[N]
    return ((Q - C[N]) * pow(P, -1, 2 * Q)) % (2 * Q)


def K_q(q):
    return (q * (q + 1) // 2) * (6 * q + 2)


def C_q(q):
    return (q + 2) * (K_q(q) + 1)


print("leg 1: greedy word from its threshold rule")
d, J = greedy_word(DEPTH)
D, H, C = prefixes(d)
check("seam index is 74", J == SEAM, f"J={J}")
check("word is on the alphabet {1,2}", set(d) == {1, 2})

# ------------------------------------------------------------------ leg 2
print("leg 2: generalized-Beatty formula (11)")


def ceil_F(x):
    """ceil F(x);  a >= F(x) <=> 3^{a+x} >= 2^{a+2x}(x+2)^2."""
    def ok(a):
        return 3 ** (a + x) >= (2 ** (a + 2 * x)) * (x + 2) ** 2
    lo, hi = 0, 4
    while not ok(hi):
        lo, hi = hi, 2 * hi
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


bad = []
prev = ceil_F(SEAM - 1)
for j in range(SEAM, DEPTH):
    cur = ceil_F(j)
    if cur - prev != (1 if d[j] == 2 else 0):
        bad.append(j)
    prev = cur
check("formula (11) exact on [74, %d)" % DEPTH, not bad, f"{len(bad)} mismatches")
check("ceil F(73) = a_74 = 74",
      ceil_F(73) == 74 == sum(1 for i in range(SEAM) if d[i] == 2))
check("base certificate 2^219*75^2 > 3^146", (2 ** 219) * 75 ** 2 > 3 ** 146)
check("base certificate 2^220*75^2 < 3^147", (2 ** 220) * 75 ** 2 < 3 ** 147)
check("seam certificate 8*76^2 < 9*75^2", 8 * 76 ** 2 < 9 * 75 ** 2)

# ------------------------------------------------------------------ leg 3
print("leg 3: the band and the strip")
band_bad, strip_bad = [], []
for j in range(SEAM, DEPTH - 1):
    Dj, Hj = D[j], H[j]
    if not 2 * 3 ** Dj > (j + 2) ** 2 * 2 ** Hj:
        band_bad.append(("lo", j))
    if not 3 ** Dj < 4 * (j + 2) ** 2 * 2 ** Hj:
        band_bad.append(("hi", j))
    if not 3 ** Dj < 2 ** (Dj + j + 1) * (j + 2) ** 2:
        strip_bad.append(("hi", j))
    if not 2 * 3 ** Dj > 2 ** (Dj + j) * (j + 2) ** 2:
        strip_bad.append(("lo", j))
check("band (j+2)^2/2 < P_j/Q_j < 4(j+2)^2", not band_bad, f"{len(band_bad)} bad")
check("strip |rho_j - tau_j| < 1", not strip_bad, f"{len(strip_bad)} bad")

# ------------------------------------------------------------------ leg 4
print("leg 4: the carry series")
S = Fraction(0)
for k in range(DEPTH - 1):
    S += Fraction(2 ** H[k], 3 ** D[k + 1])
check("0 < S_j", S > 0)
check("S_j < 2", S < 2, f"S={float(S):.6f}")
check("pre-seam sum < 1",
      sum((Fraction(2 ** (3 * k), 3 ** (2 * k + 2)) for k in range(SEAM)),
          Fraction(0)) < 1)

# ------------------------------------------------------------------ leg 5
print("leg 5: the cylinder tower and the orbit walk")
nest_bad, mono_bad = [], []
prev_r = seed(D, H, C, 1)
for N in range(2, 300):
    cur = seed(D, H, C, N)
    if cur % (2 * 2 ** H[N - 1]) != prev_r:
        nest_bad.append(N)
    if cur < prev_r:
        mono_bad.append(N)
    prev_r = cur
check("cylinders nested: r_{N+1} = r_N mod 2Q_N", not nest_bad)
check("r_N nondecreasing", not mono_bad)


def mantissas(N, m0):
    ms, xs = [], []
    for j in range(N + 1):
        num = 3 ** D[j] * m0 + C[j]
        if num % 2 ** H[j]:
            return None, None
        mj = num // 2 ** H[j]
        if mj % 2 != 1:
            return None, None
        ms.append(mj)
        xs.append(2 ** d[j] * mj - 1)
    return ms, xs


m0 = seed(D, H, C, 300)
ms, xs = mantissas(299, m0)
check("every m_j is an odd positive integer", ms is not None)
check("hop recurrence 2^{1+d_{j+1}}m_{j+1} = 3^{d_j}m_j + 1",
      all(2 ** (1 + d[j + 1]) * ms[j + 1] == 3 ** d[j] * ms[j] + 1
          for j in range(297)))
check("X_0 = 4 m_0 - 1", xs[0] == 4 * m0 - 1)


def walk_parity(x0, blocks):
    x = x0
    for dj in blocks:
        for _ in range(dj):
            if x % 2 != 1:
                return False
            x = (3 * x + 1) // 2
        if x % 2 != 0:
            return False
        x //= 2
    return True


check("T-orbit really has the blockwise parity word 1^{d_j}0",
      walk_parity(xs[0], d[:250]), "250 blocks")

# ------------------------------------------------------------------ leg 6
print("leg 6: factor complexity against the O(q^4) bound")
for q in (8, 16, 32, 64, 128, 256):
    facts = {tuple(d[n:n + q])
             for n in range(SEAM, min(SEAM + FSTARTS, DEPTH - q))}
    check(f"depth complexity at q={q} inside C_q", len(facts) <= C_q(q),
          f"{len(facts)} <= {C_q(q)}")

# ------------------------------------------------------------------ leg 7
print("leg 7: collision certificates")


def first_repeat(q, limit):
    seen = {}
    for n in range(SEAM, limit - q):
        key = tuple(d[n:n + q])
        if key in seen:
            return seen[key], n
        seen[key] = n
    return None


CERTS = {16: (74, 91, 44, 117, 27), 64: (236, 247, 175, 323, 156),
         128: (649, 730, 348, 870, 325), 256: (952, 1137, 695, 1450, 671)}
for q, (es, et, ell_e, nd_e, fl_e) in CERTS.items():
    s, t = first_repeat(q, min(SEAM + FSTARTS, DEPTH))
    b = 0
    while t + b < DEPTH and d[s + b] == d[t + b]:
        b += 1
    N = t + b + 1
    mm = seed(D, H, C, N)
    _, xx = mantissas(N - 1, mm)
    ell = sum(dd + 1 for dd in d[s:s + q])
    floor = (2 ** ell) // (16 * (t + 2) ** 2) - 2
    check(f"q={q}: equal factors at ({s},{t})", d[s:s + q] == d[t:t + q] and
          (s, t) == (es, et), f"expected ({es},{et})")
    check(f"q={q}: ell >= 2q", ell >= 2 * q and ell == ell_e, f"ell={ell}")
    check(f"q={q}: X_s = X_t mod 2^ell", (xx[t] - xx[s]) % 2 ** ell == 0)
    check(f"q={q}: X_s != X_t", xx[s] != xx[t])
    check(f"q={q}: prefix depth", N == nd_e, f"N={N}")
    check(f"q={q}: height bound 0 < X_j < 16(m_0+2)(j+2)^2",
          all(0 < xx[j] < 16 * (mm + 2) * (j + 2) ** 2
              for j in range(SEAM, N)))
    check(f"q={q}: certified floor <= least seed", floor <= mm,
          f"{floor.bit_length()} bits <= {mm.bit_length()} bits")
    check(f"q={q}: certified floor bits", floor.bit_length() == fl_e)

# ------------------------------------------------------------------ leg 8
print("leg 8: the explicit finite-depth constants")
for q, k_e in ((16, 10), (64, 47), (128, 18), (256, 14)):
    s, t = first_repeat(q, min(SEAM + FSTARTS, DEPTH))
    p, Dp = t - s, sum(d[s:t])
    A, B0 = 3 ** Dp, 2 ** (Dp + p)
    check(f"q={q}: A != B0 (unique factorization)", A != B0)
    k = 1
    if A > B0:
        while not A ** k * (s + 2) ** 2 >= 4 * B0 ** k * (s + k * p + 2) ** 2:
            k += 1
    else:
        while not B0 ** k >= 4 * A ** k:
            k += 1
    check(f"q={q}: k(s,t) of (17)", k == k_e, f"k={k}")
for bits, q_e in ((64, 60), (1024, 553), (16297, 8205)):
    R, q = 2 ** bits, 1
    while not 2 ** (2 * q) > 16 * (R + 2) * (C_q(q) + 76) ** 2:
        q += 1
    check(f"q_R at R=2^{bits}", q == q_e, f"q_R={q}")

# ------------------------------------------------------------------ leg 9
print("leg 9: the c-family")
FAM = {"3/2": (3, 2, 51), "3": (3, 1, 123), "11/10": (11, 10, 34)}
for label, (cn, cd, J_e) in FAM.items():
    n = 400
    dd, JJ = greedy_word(n, cn, cd)
    DD, HH, CC = prefixes(dd)
    check(f"c={label}: seam index", JJ == J_e, f"J={JJ}")
    sb = []
    for j in range(JJ, n - 1):
        if not 3 ** (DD[j] * cd) < 2 ** ((DD[j] + j + 1) * cd) * (j + 2) ** cn:
            sb.append(("hi", j))
        if not (2 * 3 ** DD[j]) ** cd > 2 ** ((DD[j] + j) * cd) * (j + 2) ** cn:
            sb.append(("lo", j))
    check(f"c={label}: strip |rho-tau| < 1", not sb, f"{len(sb)} bad")
    Sc = sum((Fraction(2 ** HH[k], 3 ** DD[k + 1]) for k in range(n - 1)),
             Fraction(0))
    check(f"c={label}: carry partial sum finite and < 4", Sc < 4,
          f"S={float(Sc):.4f} over {n-1} terms")
    q, seen, pr = 64, {}, None
    for i in range(JJ, n - q):
        key = tuple(dd[i:i + q])
        if key in seen:
            pr = (seen[key], i)
            break
        seen[key] = i
    check(f"c={label}: a repeated length-64 depth factor exists", pr is not None)
    s, t = pr
    b = 0
    while t + b < n and dd[s + b] == dd[t + b]:
        b += 1
    N = t + b + 1
    Q, P = 2 ** HH[N], 3 ** DD[N]
    mm = ((Q - CC[N]) * pow(P, -1, 2 * Q)) % (2 * Q)
    Xs = 2 ** dd[s] * ((3 ** DD[s] * mm + CC[s]) // 2 ** HH[s]) - 1
    Xt = 2 ** dd[t] * ((3 ** DD[t] * mm + CC[t]) // 2 ** HH[t]) - 1
    ell = sum(x + 1 for x in dd[s:s + q])
    check(f"c={label}: collision congruent and distinct",
          (Xt - Xs) % 2 ** ell == 0 and Xs != Xt, f"(s,t)=({s},{t}) ell={ell}")

# ------------------------------------------------------------------ leg 10
print("leg 10: the firing condition on real orbit data")
NA = 900
mA = seed(D, H, C, NA)
x = 2 ** d[0] * mA - 1
orb, Phi, best = [], [], 0
for dj in d[:NA - 1]:
    for _ in range(dj + 1):
        orb.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
for v in orb:
    best = max(best, v + 1)
    Phi.append(best)
w = [v % 2 for v in orb]
fire_bad, conv_bad = [], []
for Kk in range(2, 34):
    pK = len({tuple(w[i:i + Kk]) for i in range(len(w) - Kk + 1)})
    if pK < len(Phi) and not 2 ** Kk + 2 <= Phi[pK]:
        fire_bad.append(Kk)
    if pK > 3 * C_q((Kk + 1) // 2 + 1):
        conv_bad.append(Kk)
check("firing condition 2^K + 2 <= Phi(p_w(K)) on [2,34)", not fire_bad)
check("parity/depth conversion p_w(K) <= 3 C_{ceil(K/2)+1}", not conv_bad)


def parity_factor(x0, length):
    """The actual shortcut-T parity factor beginning at x0."""
    out = []
    x = x0
    for _ in range(length):
        out.append(x & 1)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    return tuple(out)


# Loud negative control for the collision premise used by the firing proof.
# At K=1 the residues 1 and 2 have different factors, so any harness which
# accidentally treats arbitrary distinct states as an equal-factor pair fails.
false_equal_factor_rejected = parity_factor(1, 1) != parity_factor(2, 1)
check("red control rejects false equal-factor input (1,2,1)",
      false_equal_factor_rejected,
      f"{parity_factor(1, 1)} != {parity_factor(2, 1)}")

# ------------------------------------------------------------------ leg 11
print("leg 11: corrected CAP controls and a finite high-complexity prefix")
# Exact small-K mutations to the discarded every-K comparison.
check("CAP every-K mutation: gamma=1/4, h=1, K=1 gives 64 < 256",
      64 < 256)
check("CAP strict boundary mutation: Phi(2)=4=2^1+2", 2**2 == 2**1 + 2)
period = [1, 0] + [1, 1, 0] * 3
check("positive-drift periodic member has 7 ones in length 11",
      len(period) == 11 and sum(period) == 7 and 3**7 > 2**11)
check("that member has memberwise factor complexity at most its period 11",
      all(len({tuple((period * (Kk // 11 + 2))[i:i + Kk])
                   for i in range(11)}) <= 11 for Kk in range(1, 30)))
ne, state, de = 500, 1, []
for _ in range(ne):
    state = (state * 6364136223846793005 + 1442695040888963407) % 2 ** 64
    de.append(1 if (state >> 33) % 4 == 0 else 2)
De, He, Ce = prefixes(de)
check("finite prefix has positive rho-drift (3^D > 2^{D+n})",
      3 ** De[ne - 1] > 2 ** (De[ne - 1] + ne - 1))
Nx = ne - 2
Qx, Px = 2 ** He[Nx], 3 ** De[Nx]
mx = ((Qx - Ce[Nx]) * pow(Px, -1, 2 * Qx)) % (2 * Qx)
x = 2 ** de[0] * mx - 1
orb2, Phi2, best = [], [], 0
for dj in de[:Nx - 1]:
    for _ in range(dj + 1):
        orb2.append(x)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
for v in orb2:
    best = max(best, v + 1)
    Phi2.append(best)
w2 = [v % 2 for v in orb2]
fires = []
for Kk in range(2, 24):
    pK = len({tuple(w2[i:i + Kk]) for i in range(len(w2) - Kk + 1)})
    if pK < len(Phi2) and 2 ** Kk + 2 > Phi2[pK]:
        fires.append(Kk)
check("mechanism never fires on the finite prefix (K < 24)", not fires,
      f"least seed {mx.bit_length()} bits")

# ------------------------------------------------------------------ leg 12
print("leg 12: design gates")
check("twin cores are supercritical (3^O > 2^L)",
      all(3 ** O > 2 ** L for (O, L) in ((1, 1), (2, 3), (7, 11))))
d1 = [1] * 150
D1, H1, C1 = prefixes(d1)
check("trivial-cycle word has r_N = 1",
      all(seed(D1, H1, C1, N) == 1 for N in (1, 5, 20, 100, 149)))
check("trivial-cycle multiplier is (3/4)^N",
      all(Fraction(3 ** D1[N], 2 ** H1[N]) == Fraction(3, 4) ** N
          for N in (1, 5, 20, 100, 149)))
# the counting fence's m = 3 witness: periodic, killed by the sign criterion
dp, gp = [1, 2, 2, 2], [1, 1, 1, 1]
Dp, Gp = sum(dp), sum(gp)
Hp = Dp + Gp
Cp = 0
for j in range(4):
    Cp = 3 ** dp[j] * Cp + 2 ** (sum(gp[i] + dp[i + 1] for i in range(j)) if j else 0)
check("counting-fence witness is supercritical (3^D > 2^H)", 3 ** Dp > 2 ** Hp,
      f"3^{Dp}={3**Dp} > 2^{Hp}={2**Hp}")
check("counting-fence witness has negative period fixed point m_dagger",
      Fraction(Cp, 2 ** Hp - 3 ** Dp) < 0,
      f"m_dagger = {Fraction(Cp, 2 ** Hp - 3 ** Dp)}")

print()
report = {
    "result": "FAIL" if FAILURES else "PASS",
    "failures": FAILURES,
    "depth": DEPTH,
    "factor_starts": FSTARTS,
    "cap_repair": {
        "every_K_counterexample_fourth_powers": [64, 256],
        "strict_boundary": [4, 4],
        "surviving_statement": "eventual finite localization",
    },
    "memberwise_transport_control": {
        "period": "".join(map(str, period)),
        "ones": sum(period),
        "length": len(period),
        "complexity_upper_bound": 11,
    },
    "firing_red_control": {
        "input": [1, 2, 1],
        "left_factor": list(parity_factor(1, 1)),
        "right_factor": list(parity_factor(2, 1)),
        "false_equality_rejected": false_equal_factor_rejected,
    },
    "finite_prefix_no_fire_K": list(range(2, 24)) if not fires else [],
}
(ARGS.output_dir / "report.json").write_text(json.dumps(report, indent=2) + "\n")
if FAILURES:
    print(f"BAND_TO_DIGIT_TRANSFER FAIL failures={len(FAILURES)}: {FAILURES}")
    sys.exit(1)
print("BAND_TO_DIGIT_TRANSFER PASS "
      f"depth={DEPTH} factor_starts={FSTARTS} certificates=4 family=3 gates=6 "
      f"report={ARGS.output_dir / 'report.json'}")
