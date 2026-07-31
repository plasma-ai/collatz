#!/usr/bin/env python3
"""Two-pose probe for the Tschakaloff link-4 transfer gap.

Everything is exact 2-adic arithmetic mod 2^PREC (integers).

Conventions (match derivation.md of tschakaloff_ramp_seed_irrationality):
  nu(w) = -sum_{k: w_k=1} 2^k 3^{-O_{k+1}},  O_N = #ones among w_0..w_{N-1}.
  Word w = prod_{i>=0} 1^{d_i} 0^{g_i}.
  Node identity: nu(w) = -1 - sum_i (2^{g_i}-1) 2^{u_i} 3^{-w_i},
      w_i = sum_{t<=i} d_t,  u_i = w_i + G_i,  G_i = sum_{t<i} g_t.
  T_q(z) = sum_j z^j q^{-j(j-1)/2}.
"""

PREC = 2048
M = 1 << PREC
INV3 = pow(3, -1, M)

def r_mod(num, den):
    return num * pow(den, -1, M) % M

def pow23(a2, a3):
    if a2 >= PREC:
        return 0
    x = pow(2, a2, M)
    if a3 >= 0:
        x = x * pow(3, a3, M) % M
    else:
        x = x * pow(INV3, -a3, M) % M
    return x

def nu_direct(sched, nblocks=10**9):
    tot = 0; r = 0; D = 0; i = 0
    while r < PREC and i < nblocks:
        d, g = sched(i)
        for j in range(d):
            k = r + j
            if k >= PREC:
                break
            tot = (tot + pow23(k, -(D + j + 1))) % M
        r += d + g; D += d; i += 1
    return (-tot) % M

def nodes(sched, upto_v2=PREC):
    out = []; w = 0; G = 0; i = 0
    while True:
        d, g = sched(i)
        w += d; u = w + G
        out.append((i, d, g, u, w))
        if u >= upto_v2:
            break
        G += g; i += 1
    return out

def nu_nodes(sched):
    tot = 0
    for (i, d, g, u, w) in nodes(sched):
        tot = (tot + ((1 << g) - 1) * pow23(u, -w)) % M
    return (-1 - tot) % M

def T_val(E, z2, z3):
    tot = 0; j = 0
    while True:
        a2 = z2 * j + E * j * (j - 1) // 2
        a3 = z3 * j - E * j * (j - 1) // 2
        if a2 >= PREC:
            break
        tot = (tot + pow23(a2, a3)) % M
        j += 1
    return tot

def word_prefix(sched, N):
    w = []; i = 0
    while len(w) < N:
        d, g = sched(i)
        w += [1] * d + [0] * g
        i += 1
    return w[:N]

def positional_report(sched, N, tag, anchor_class=None):
    w = word_prefix(sched, N)
    v = [0] * N; run = 0
    for k in range(N - 1, -1, -1):
        run = run + 1 if w[k] == 1 else 0
        v[k] = run
    A = [3 * v[k] - 2 * k for k in range(N)]
    smax = [0] * N; m = -10**18
    for k in range(N - 1, -1, -1):
        m = max(m, A[k]); smax[k] = m
    horizon = int(N * 0.7)
    pd = [k for k in range(horizon) if A[k] == smax[k]]
    anchors = set(k for k in range(1, horizon) if w[k] == 1 and w[k - 1] == 0)
    if w[0] == 1:
        anchors.add(0)
    late = [k for k in pd if k in anchors and k > horizon // 2]
    depths = [v[k] for k in late]
    ones = sum(w[:horizon])
    print(f"[{tag}] N={N} horizon={horizon} ones-density={ones/horizon:.4f}")
    print(f"  late pd anchor depths: {depths[:12]}")
    print(f"  nondecreasing: {all(depths[t] <= depths[t+1] for t in range(len(depths)-1))}")
    if anchor_class:
        print(f"  late pd classes: {sorted(set(anchor_class(k, v[k]) for k in late))}")

# §0 sanity: card's AP ramp a=1,b=2,g=1
sched_ap = lambda i: (2 * i + 2, 1)
assert nu_direct(sched_ap) == nu_nodes(sched_ap)
assert nu_direct(sched_ap) == (-r_mod(1,1) - r_mod(4,9) * T_val(2, 5, -4)) % M

# §1 schedule R: p=2 resonant comb (filler 1 / deep 2j+1, g=1)
sched_R = lambda i: (1 if i % 2 == 0 else i, 1)
lhs = nu_direct(sched_R)
assert lhs == nu_nodes(sched_R)
for (i, d, g, u, w) in nodes(sched_R)[:14]:
    j = i // 2
    if i % 2 == 0: assert u == j*j+3*j+1 and w == j*j+j+1
    else:          assert u == j*j+5*j+3 and w == j*j+3*j+2
Tz1 = T_val(2, 6, -4)
assert lhs == (-r_mod(5,3) - r_mod(56,27) * Tz1) % M          # (COMB), one value
assert T_val(2, 4, -2) == (1 + r_mod(16,9) * Tz1) % M         # q-difference merge
assert lhs != (-r_mod(5,3) - r_mod(55,27) * Tz1) % M          # mutation control
positional_report(sched_R, 4000, "schedule R",
                  lambda k, dep: "deep" if dep > 1 else "filler")

# §2 general comb p=3, a=2, b=3, fillers (2,.,1), gaps (1,2,1)
def sched_C(i):
    j, e = divmod(i, 3)
    return ([2, 4*j+3, 1][e], [1, 2, 1][e])
lhs = nu_direct(sched_C)
assert lhs == nu_nodes(sched_C)
Tz = T_val(4, 14, -10)
coef = (r_mod(4*1024, 9*729) + r_mod(192, 243) + r_mod(512, 729)) % M
assert lhs == (-(1 + r_mod(4,9)) - coef * Tz) % M
positional_report(sched_C, 6000, "comb p=3",
                  lambda k, dep: "deep" if dep > 2 else "filler")

# §3 pose 1: geometric ray c=3/2 and Fibonacci ray
_ds = [4]
while len(_ds) < 60: _ds.append((3*_ds[-1]+1)//2)
sched_G = lambda i: (_ds[i], 1)
assert nu_direct(sched_G) == nu_nodes(sched_G)   # regrouping half survives
nd = nodes(sched_G, upto_v2=6000)
ror = [(nd[t+1][3]-2*nd[t][3]+nd[t-1][3]) for t in range(1, 9)]
print("c-ray ratio-of-ratios v2 exponents:", ror)  # 3,5,7,11,16,24,36,54
_fib = [2, 3]
while len(_fib) < 60: _fib.append(_fib[-1]+_fib[-2])
sched_F = lambda i: (_fib[i], 1)
assert nu_direct(sched_F) == nu_nodes(sched_F)
positional_report(sched_G, 4000, "geometric ray")
positional_report(sched_F, 4000, "fibonacci ray")

# §4 pose 2: d_i=2i+1 (AP), g_i=isqrt(i)+1 (unbounded)
from math import isqrt
sched_X = lambda i: (2*i+1, isqrt(i)+1)
assert nu_direct(sched_X) == nu_nodes(sched_X)
positional_report(sched_X, 6000, "unbounded-gap family")
# primitive primes: 2^5-1=31, 2^7-1=127, 2^13-1=8191, ... support escape

# §5 non-resonant two-slope: d_{2j}=2j+1, d_{2j+1}=4j+1, g=1
def sched_N(i):
    j, e = divmod(i, 2)
    return (2*j+1 if e == 0 else 4*j+1, 1)
lhs = nu_direct(sched_N)
assert lhs == nu_nodes(sched_N)
# tracks: exact (3/2)^6 ladders, z0 = 2^6 3^-4, z1 = 2^10 3^-8,
# z1/z0 = (2/3)^4 = Q'^(-2/3): no integer k -> no merge; two-value form:
two = (-1 - r_mod(2,3)*T_val(6, 6, -4) - r_mod(8,9)*T_val(6, 10, -8)) % M
assert lhs == two

# §6 corpus witness W shape (deep 2k+3 / shallow 1, g=1): deep-first comb
def sched_W(i):
    j, e = divmod(i, 2)
    return (2*j+3 if e == 0 else 1, 1)
lhs = nu_direct(sched_W)
assert lhs == nu_nodes(sched_W)
assert lhs == (-1 - (r_mod(8,27) + r_mod(32,81)) * T_val(2, 8, -6)) % M
positional_report(sched_W, 4000, "witness W shape",
                  lambda k, dep: "deep" if dep > 1 else "filler")
print("ALL CHECKS PASSED")
