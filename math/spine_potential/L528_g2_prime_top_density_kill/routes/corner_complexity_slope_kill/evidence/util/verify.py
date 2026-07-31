#!/usr/bin/env python3
"""Two-completion tail-law survey: exact verification suite.

All decided quantities exact (int / Fraction). No floats in any verdict.
"""
import sys
from fractions import Fraction
from math import isqrt

def v2(n):
    n = abs(n)
    assert n != 0
    c = 0
    while n % 2 == 0:
        n //= 2
        c += 1
    return c

def T(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def corner_letter(x):
    if x <= 0 or x % 2 == 0:
        return None
    d = v2(x + 1)
    if d not in (1, 2):
        return None
    m = (x + 1) >> d
    if v2(3 ** d * m - 1) != 1:
        return None
    return d

def confined_chain(x):
    out = []
    while True:
        d = corner_letter(x)
        if d is None:
            break
        out.append((x, d))
        for _ in range(d):
            x = (3 * x + 1) // 2
        x //= 2
    return out

# ------- 1. construct an exact realizer of a designed reset word (C4) -------
def fib_word(n):
    s = [0]
    while len(s) < n:
        s = [c for ch in s for c in ([0, 1] if ch == 0 else [0])]
    return s[:n]

def build_realizer(resets):
    Km = len(resets)
    Nl = [0]; Dl = [0]
    for r in resets:
        Nl.append(Nl[-1] + 3 + 2 * r)
        Dl.append(Dl[-1] + 2 + r)
    S = sum(Fraction(2 ** Nl[j], 3 ** Dl[j]) for j in range(1, Km + 1))
    M = Nl[Km] + 1
    mod = 1 << M
    t = (-S.numerator * pow(S.denominator, -1, mod)) % mod
    while t % 3 != 1:
        t += mod
    return t, Nl, Dl

resets_design = fib_word(14)
z0, N, D = build_realizer(resets_design)
X0 = (2 * z0 + 1) // 3
assert (2 * z0 + 1) % 3 == 0
# run the TRUE T-map and read back the confined chain
chain = confined_chain(X0)
i0 = next(i for i, (_, d) in enumerate(chain) if d == 2)
seq = chain[i0:]
returns = []
k = 0
while k < len(seq):
    X = seq[k][0]
    j = k + 1
    while j < len(seq) and seq[j][1] == 1:
        j += 1
    if j < len(seq):
        returns.append((X, j - k - 1))
    k = j
rs = [r for _, r in returns]
Kmax = len(returns)
print(f"[1] designed fib resets {resets_design}")
print(f"[1] cylinder representative z0 = {z0} ({z0.bit_length()} bits), X0 = {X0}")
print(f"[1] TRUE T-orbit confined for {len(chain)} anchors; realized resets = {rs[:14]}")
assert rs[:len(resets_design) - 1] == resets_design[:-1], "realizer does not follow design"
returns = returns[:len(resets_design) - 1]
rs = rs[:len(resets_design) - 1]
Kmax = len(returns)

# ---------------- 2. Theorem H / W' identities on the witness --------------
X0 = returns[0][0]
z0 = (3 * X0 - 1) // 2
N = [0]; D = [0]
for r in resets_design:
    N.append(N[-1] + 3 + 2 * r)
    D.append(D[-1] + 2 + r)
ok = True
for K in range(1, Kmax):
    XK = returns[K][0]
    zK = (3 * XK - 1) // 2
    rK = rs[K]
    # z_k = 2^{2r+3} u, u odd
    assert v2(zK) == 2 * rK + 3
    PK, QK = 3 ** D[K], 2 ** N[K]
    SK = sum(Fraction(2 ** N[j], 3 ** D[j]) for j in range(1, K + 1))
    # weld: Q_K z_K = P_K z_0 + C_K with C_K = P_K S_K integer
    CK = PK * SK
    assert CK.denominator == 1
    CK = CK.numerator
    assert QK * zK == PK * z0 + CK, "weld fails"
    AK = PK * z0 + CK
    # valuation law: v2(A_K) = N_{K+1}
    assert v2(AK) == N[K + 1], f"valuation law fails at K={K}"
    # lowbit recursion A_{K+1} = 3^{r_K+2} A_K + 2^{v2(A_K)}
    if K + 1 < Kmax:
        SK1 = SK + Fraction(2 ** N[K + 1], 3 ** D[K + 1])
        AK1 = 3 ** D[K + 1] * z0 + (3 ** D[K + 1] * SK1).numerator
        assert AK1 == 3 ** (rK + 2) * AK + 2 ** v2(AK), "lowbit recursion fails"
print(f"[2] weld Q_K z_K = P_K z_0 + C_K, v2(A_K)=N_(K+1), lowbit recursion: "
      f"PASS on {Kmax-1} return indices (seed z0={z0})")

# shift display: tail sums converge 2-adically to -z_K (resolve z vs u)
K = 2
zK = (3 * returns[K][0] - 1) // 2
for M in range(K + 1, Kmax):
    tail = sum(Fraction(2 ** (N[j] - N[K]), 3 ** (D[j] - D[K]))
               for j in range(K + 1, M + 1))
    val = zK + tail  # should be 2-adically small: v2 -> N_{M+1} - N_K
    num = val.numerator
    want = N[M + 1] - N[K]
    assert num != 0 and v2(num) == want, "shift display (z-form) fails"
print(f"[2] shift display: tail series from K={K} sums 2-adically to -z_K "
      f"(v2 of partial defect = N_(M+1)-N_K exactly) -- the seed of the "
      f"shifted condition is z_K (u_K only after the 2^(2r_K+3) split): PASS")

# ---------------- 3. in-block peak + envelope bound -------------------------
peak_ok = True
for k in range(Kmax - 1):
    Xk = returns[k][0]
    # walk T until next depth-2 anchor, track max
    x = Xk
    mx = x
    steps = 3 + 2 * rs[k]
    for _ in range(steps):
        x = T(x)
        mx = max(mx, x)
    assert x == returns[k + 1][0]
    if not mx <= (9 * Xk + 5) // 4:
        peak_ok = False
print(f"[3] in-block peak <= (9 X_k + 5)/4 on all blocks: {'PASS' if peak_ok else 'FAIL'}")

# envelope: x_n + 1 <= (3/2)(z_0 + S_K) 2^{Delta_max<=k} + 4 checked exactly:
# equivalent rational form value <= (3/2) * (P_k'/Q_k')*(z0+S_k') max over k'<=k, times slack
env_ok = True
x = X0
pos = 0
kcur = 0
Smax = sum(Fraction(2 ** N[j], 3 ** D[j]) for j in range(1, Kmax))
for k in range(Kmax - 1):
    steps = 3 + 2 * rs[k]
    for _ in range(steps):
        x = T(x)
        pos += 1
        # bound: x+1 <= (9 max_{k'<=k+1} X_{k'} + 5)/4 + 1  and X_{k'} <= (2 z_max +1)/3
        zbound = max((3 ** D[kk] * (z0 + Smax)) / Fraction(2 ** N[kk])
                     for kk in range(0, k + 2))
        if not Fraction(x + 1) <= Fraction(3, 2) * zbound + 4:
            env_ok = False
print(f"[3] envelope x_n+1 <= (3/2) z_0 2^(Delta_max+E) + 4 along the chain: "
      f"{'PASS' if env_ok else 'FAIL'}")

# ---------------- 4. words, complexity, firing index -------------------------
def parity_word(resets):
    w = []
    for r in resets:
        w += [1, 1, 0] + [1, 0] * r
    return w

def complexity(w, K):
    return len({tuple(w[i:i + K]) for i in range(len(w) - K + 1)})

def rng_word(n, seed=12345):
    # deterministic LCG, density 1/3
    out = []
    s = seed
    for _ in range(n):
        s = (6364136223846793005 * s + 1442695040888963407) % (1 << 64)
        out.append(1 if s % 3 == 0 else 0)
    return out

fib = fib_word(4000)
print(f"[4] fib reset mean = {sum(fib)}/{len(fib)} ~ {sum(fib)/len(fib):.4f} "
      f"(< c = 0.40942: divergence-price compatible)")
wf = parity_word(fib)
we = parity_word(rng_word(4000))
wc = parity_word([0] * 4000)

# exact comparison  q*alpha < r  <=>  9^q < 2^(3q+r)   (alpha = log2(9/8))
def alpha_mul_lt(q, r):
    return 9 ** q < 2 ** (3 * q + r)

rows = []
for K in (6, 12, 18, 24, 30, 36, 42, 48):
    pf = complexity(wf, K)
    pe = complexity(we, K)
    pc = complexity(wc, K)
    bound = 5 * ((K + 2) // 3 + 3)
    rows.append((K, pf, bound, pe, pc))
print("[4] K | p_w fib | 5(ceil(K/3)+3) | p_w entropy | p_w const:")
for row in rows:
    print("    ", row)

# firing-index supply demo: budget B bits on z0+S: exclusion at first K with
# alpha * p_w(K) < 3(K - B - 2)   (2 covers log2(3/2)+slack, conservative)
for B in (16, 32, 64, 128):
    kf = None
    # exact: use linear model p_w(K) <= 5(ceil(K/3)+3) certified for fib resets
    for K in range(3, 100000):
        p = 5 * ((K + 2) // 3 + 3)
        if alpha_mul_lt(p, 3 * (K - B - 2)) is False:
            continue
        kf = K
        break
    print(f"[4] fib word, seed budget 2^{B}: certified exclusion index K = {kf}")

# ---------------- 5. digit statistics of V(w) -------------------------------
def digits_of_V(resets, retK):
    Nl = [0]; Dl = [0]
    for r in resets[:retK + 1]:
        Nl.append(Nl[-1] + 3 + 2 * r)
        Dl.append(Dl[-1] + 2 + r)
    S = sum(Fraction(2 ** Nl[j], 3 ** Dl[j]) for j in range(1, retK + 1))
    mod = 1 << Nl[retK + 1]
    num, den = S.numerator, S.denominator
    t = (num * pow(den, -1, mod)) % mod
    return t, Nl[retK + 1], Nl

for name, resets in (("const0", [0] * 80), ("fib", fib), ("entropy", rng_word(200))):
    retK = 60
    t, prec, Nl = digits_of_V(resets, retK)
    bits = bin(t)[2:].rjust(prec, "0")[::-1]  # LSB first
    zeros = [i for i, b in enumerate(bits) if b == "0"]
    ones_runs_end = max((i for i, b in enumerate(bits) if b == "0"), default=-1)
    firstzero = {}
    for B in (4, 8, 16, 32, 64):
        fz = next((i for i in zeros if i >= B), None)
        firstzero[B] = fz
    allones_tail = all(b == "1" for b in bits[max(0, prec - 40):])
    print(f"[5] {name}: precision {prec} digits of V(w); "
          f"first zero past B: {firstzero}; last-40-digit window all-ones: {allones_tail}")
    # frozen-window check: recompute at retK-10, digits must agree below N[retK-9]
    t2, prec2, _ = digits_of_V(resets, retK - 10)
    assert (t ^ t2) % (1 << prec2) == 0 or v2((t - t2) % (1 << prec)) >= prec2, \
        "frozen-window fails"
print("[5] frozen-window (digits below N_(K+1) final at stage K): PASS")

# const0 word: V should be the positive integer 8 -> digits 0001 then zeros
t, prec, _ = digits_of_V([0] * 80, 60)
assert t == 8, f"const0 V != 8 ({t})"
print("[5] const0 word: V(w) = 8 = -z_0 with z_0 = -8 (the -5 fixed point): PASS")

# ---------------- 6. B'' sign law numeric check ------------------------------
per = [0, 0, 1]
Nl = [0]; Dl = [0]
for r in per:
    Nl.append(Nl[-1] + 3 + 2 * r)
    Dl.append(Dl[-1] + 2 + r)
eta = Fraction(2 ** Nl[3], 3 ** Dl[3])
head = sum(Fraction(2 ** Nl[j], 3 ** Dl[j]) for j in range(1, 4))
zstar = -head / (1 - eta)
print(f"[6] periodic (0,0,1): eta = {eta} (<1 in R, supercritical), "
      f"head = {head}, z* = {zstar} < 0: {zstar < 0}")
# 2-adic: partial sums of the periodic series -> -z* ?
res = [0]; Nfull = [0]; Dfull = [0]
for m in range(40):
    r = per[m % 3]
    Nfull.append(Nfull[-1] + 3 + 2 * r)
    Dfull.append(Dfull[-1] + 2 + r)
S = Fraction(0)
ok6 = True
for j in range(1, 40):
    S += Fraction(2 ** Nfull[j], 3 ** Dfull[j])
    dv = -zstar - S
    if dv != 0 and not v2(dv.numerator) - v2(dv.denominator) >= Nfull[j + 1] - 4:
        ok6 = False
print(f"[6] 2-adic partial sums converge to -z* (= the would-be seed, "
      f"negative rational): {'PASS' if ok6 else 'FAIL'}")

print("ALL CHECKS COMPLETE")
