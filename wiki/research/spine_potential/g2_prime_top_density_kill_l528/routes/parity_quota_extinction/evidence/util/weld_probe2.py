# Probe v2: corrected ride formula; strict-EXACT compliance census for mixed patterns.
import random, sys
from fractions import Fraction
random.seed(20260731)

def v2(x):
    if x == 0: return None
    k = 0
    while x % 2 == 0: x //= 2; k += 1
    return k

fails = []
def check(name, cond):
    if not cond:
        fails.append(name); print("FAIL", name)

# I3 corrected: d2-EXACT ride length t = max(0, ceil(phi/3) - 1), phi = v2(b+1);
# ends in forced fire iff phi ≡ 0 mod 3 (and phi >= 3).
def d2_exact_ride(b, D, maxt=10_000):
    t = 0
    while t < maxt:
        A = 9 * b + 1
        if v2(A) != 3: break
        b = A // 8; D += 2; t += 1
    return t, b, D

import math
for trial in range(3000):
    D = random.randint(4, 34)
    b = random.randrange(1, 3**D, 2)
    phi = v2(b + 1)
    t, bend, Dend = d2_exact_ride(b, D)
    pred = max(0, -(-phi // 3) - 1)   # ceil(phi/3) - 1
    check("I3b ride formula", t == pred)
    # end state: fire iff phi ≡ 0 mod 3 and phi >= 3
    if phi >= 3 and phi % 3 == 0:
        check("I3b ends in fire", v2(9 * bend + 1) >= 4)
    # linear cone cap: 2^phi <= b+1 < 3^D + 1
    check("I3b cone cap", 2 ** phi <= b + 1)

# I5': strict-EXACT compliance census for pattern (2,2,2,1):
# demand v2(3^{d_in} A-form...) -- work on A directly: hop i demands v2(A_i) = e_i,
# A_{i+1} = 3^{d'_i} A_i / 2^{e_i} + 1, with (d'_i) = pattern cyclic, e = 1+d'.
# Census: which residues A_0 mod 2^k admit compliance to depth t? BFS with exact
# residue arithmetic: track A mod 2^K for large K, refine.
def compliance_census(pattern, hops, K):
    # returns number of residue classes mod 2^K of A_0 that comply for `hops` hops
    # condition at hop i: v2(A_i) == e_i exactly; A_{i+1} = 3^{d} A_i / 2^{e} + 1.
    # A_i mod 2^K determines condition (if e_i < K) and A_{i+1} mod 2^{K - e_i}.
    # We do DFS on constraints from the seed side with interval-of-precision bookkeeping:
    # simpler: enumerate A_0 mod 2^k for k = needed bits = sum(e_i)+2 and test with exact ints
    # using a symbolic seed A_0 = r + 2^k * X: condition at each hop only reads low bits while
    # precision lasts. Track (value mod 2^p, p).
    es = [1 + pattern[i % len(pattern)] for i in range(hops)]
    need = sum(es) + 2
    if need > K: K = need
    count = 0
    survivors = [(0, 1)]  # (residue, bits fixed) -- grow bit by bit lazily: instead enumerate directly
    # direct enumeration is 2^K -- too big; DFS extending bits per hop:
    # state: residue r mod 2^p with p bits pinned, current hop index, current A ≡ f(r) mod 2^{p - consumed}
    from functools import lru_cache
    total = [0]
    def dfs(r, p, i, consumed):
        # r: A_0 residue mod 2^p; invariants: hops 0..i-1 compliant for ALL lifts? No:
        # compliance of hop i needs A_i mod 2^{e_i+1}; A_i determined mod 2^{p-consumed}.
        if i == hops:
            total[0] += 1; return
        e = es[i]
        # compute A_i mod 2^{p - consumed} from A_0 = r (exact integer arithmetic on representative)
        # A_i = F_i(A_0) affine with known coefficients; easier: simulate with representative + precision
        # simulate: A = r; prec = p; for hops j < i: check v2 = e_j (needs prec >= e_j+1), A = 3^d A/2^e + 1, prec -= e_j
        A = r; prec = p; okpath = True
        for j in range(i):
            ej = es[j]
            if prec < ej + 1: okpath = False; break
            if v2(A % (2 ** prec)) != ej and (A % (2**prec)) != 0:
                vv = v2(A % (2 ** (ej + 1))) if (A % (2 ** (ej + 1))) != 0 else None
                # recompute properly below
                pass
            m = A % (2 ** (ej + 1))
            vv = v2(m) if m != 0 else ej + 1  # if ≡0 mod 2^{e+1}, v2 > e -> fail (needs = e)
            if vv != ej: okpath = False; break
            d = pattern[j % len(pattern)] if False else [pp for pp in [pattern[j % len(pattern)]]][0]
            A = (3 ** d) * (A // (2 ** ej)) + 1
            prec -= ej
        if not okpath: return
        # now hop i: need A_i mod 2^{e+1}: need prec >= e+1: if not, extend r by one bit (two children)
        if prec < e + 1:
            dfs(r, p + 1, i, consumed)
            dfs(r + 2 ** p, p + 1, i, consumed)
            return
        m = A % (2 ** (e + 1))
        vv = v2(m) if m != 0 else e + 1
        if vv != e: return
        dfs(r, p, i + 1, consumed + e)
    dfs(0, 1, 0, 0); dfs(1, 1, 0, 0)
    return total[0]

# constant-2 pattern: strict rail exists (the -8 ray): census should be exactly 1 class per depth
n1 = compliance_census((2,), 10, 40)
check("I5b constant-2 census = 1 (10 hops): got %d" % n1, n1 == 1)
# (2,2,2,1): does ANY strict-EXACT residue class survive t hops?
for hops in (4, 8, 12, 16, 20, 24):
    n = compliance_census((2,2,2,1), hops, 80)
    print("pattern (2,2,2,1) strict-EXACT survivor classes at %d hops: %d" % (hops, n))
# twin check of the same census (deposit -1): A' = 3^d A/2^e - 1... twin hop map on A^-:
def compliance_census_twin(pattern, hops):
    es = [1 + pattern[i % len(pattern)] for i in range(hops)]
    total = [0]
    def dfs(r, p, i):
        if i == hops: total[0] += 1; return
        A = r; prec = p; ok = True
        for j in range(i):
            ej = es[j]
            if prec < ej + 1: ok = False; break
            m = A % (2 ** (ej + 1)); vv = v2(m) if m != 0 else ej + 1
            if vv != ej: ok = False; break
            d = pattern[j % len(pattern)]
            A = (3 ** d) * (A // (2 ** ej)) - 1   # twin deposit
            prec -= ej
        if not ok: return
        e = es[i]
        if prec < e + 1:
            dfs(r, p + 1, i); dfs(r + 2 ** p, p + 1, i); return
        m = A % (2 ** (e + 1)); vv = v2(m) if m != 0 else e + 1
        if vv != e: return
        dfs(r, p, i + 1)
    dfs(0, 1, 0); dfs(1, 1, 0)
    return total[0]
nt = compliance_census_twin((2,), 10)
print("twin constant-2 strict census (10 hops): %d" % nt)

# fixed-point valuation trace for (2,2,2,1)
z = Fraction(-7256, 139)
def f(dp, z): return Fraction(3 ** dp, 2 ** (1 + dp)) * z + 1
zs = [z]
pat = (2,2,2,1)
for i in range(8):
    zs.append(f(pat[i % 4], zs[-1]))
tr = [v2(abs(x.numerator)) for x in zs]
print("v2 trace along (2,2,2,1) fixed cycle:", tr[:8], "(compliance demands 3,3,3,2 cyclic)")

print("checks complete;", ("ALL PASS" if not fails else "%d FAILURES" % len(fails)))
sys.exit(0 if not fails else 1)
