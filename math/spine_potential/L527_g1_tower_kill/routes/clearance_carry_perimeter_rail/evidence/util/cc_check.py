# Survey 03 (clearance_carry_correlation) shelf-5 exact-law checks.
# T(x) = (3x+1)/2 for odd x, x/2 for even. Exact integer arithmetic, no imports.
# LAW A (hop identity, THEOREM U shape): m' * 2^(d'+g) = 3^d * m + (2^g - 1)
# LAW B (forced 3-adic residue):        2^g * x_{r'} == -1 (mod 3^d)
# LAW C (3-adic reset):                 v3(x_{r'}+1) = v3(2^g - 1) when v3(2^g-1) < d + v3(m)
# LAW D (two-anchor composed congruence, exact defect):
#   3^(d1+d0)*m0 == -3^(d1)*(2^g0-1) + 2^(d1+g0) - 2^(d1+g0+g1)  (mod 2^(d1+g0+g1+d2))
# SPACING: consecutive anchor spacing = d + g > d (overlap ratio < 1 identically).
# NOTE: orbits are walked 3000 T-steps including the terminal 1->2->1 cycle; the
# laws are per-hop identities and hold on cycle hops too. No distributional
# claims are made from this data (the cycle dominates the sample).

def v2(n):
    k = 0
    while n % 2 == 0: n //= 2; k += 1
    return k

def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k

def anchors(x0, nsteps):
    """Return [(r, x_r, d, g)] at maximal-odd-run starts with complete gaps."""
    xs = [x0]; x = x0
    for _ in range(nsteps):
        x = (3*x+1)//2 if x % 2 else x//2
        xs.append(x)
    A = []; k = 0
    while k < nsteps:
        if xs[k] % 2 == 1 and (k == 0 or xs[k-1] % 2 == 0):
            d = v2(xs[k]+1); e = k + d
            if e >= nsteps: break
            g = 0; j = e
            while j < nsteps and xs[j] % 2 == 0: g += 1; j += 1
            if j >= nsteps: break
            A.append((k, xs[k], d, g)); k = j
        else:
            k += 1
    return xs, A

SEEDS = [27, 703, 26623, 626331, 837799, 1027, 230631, 8400511, 63728127]

okA = okB = okD = nABD = 0
okC = nC = 0
okS = nS = 0
for seed in SEEDS:
    xs, A = anchors(seed, 3000)
    for i in range(len(A)-2):
        r,  xr,  d,  g  = A[i]
        r1, xr1, d1, g1 = A[i+1]
        r2, xr2, d2, g2 = A[i+2]
        m  = (xr+1)  // 2**d
        m1 = (xr1+1) // 2**d1
        nABD += 1
        if m1 * 2**(d1+g) == 3**d * m + (2**g - 1): okA += 1
        if (2**g * xr1 + 1) % 3**d == 0:            okB += 1
        M   = 2**(d1+g+g1+d2)
        lhs = (3**(d1+d) * m) % M
        rhs = (-3**d1 * (2**g - 1) + 2**(d1+g) - 2**(d1+g+g1)) % M
        if lhs == rhs: okD += 1
    for i in range(len(A)-1):
        r,  xr,  d,  g  = A[i]
        r1, xr1, d1, g1 = A[i+1]
        m = (xr+1) // 2**d
        c3 = v3(2**g - 1) if (2**g - 1) % 3 == 0 else 0
        dm = d + (v3(m) if m % 3 == 0 else 0)
        if c3 < dm:
            nC += 1
            got = v3(xr1+1) if (xr1+1) % 3 == 0 else 0
            if got == c3: okC += 1
        nS += 1
        if r1 - r == d + g and d < r1 - r: okS += 1

print("LAW A (hop identity):                ", okA, "/", nABD)
print("LAW B (forced 3-adic residue):       ", okB, "/", nABD)
print("LAW C (3-adic reset):                ", okC, "/", nC)
print("LAW D (two-anchor composed, exact):  ", okD, "/", nABD)
print("SPACING (= d+g, and d < spacing):    ", okS, "/", nS)
assert okA == nABD and okB == nABD and okC == nC and okD == nABD and okS == nS
print("ALL GREEN")
