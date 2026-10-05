# Probe 1: prefix-form exclusion invariant R_w(K) (first-collision index) on a real
# convergent orbit (n=27), vs escape time tau(K); and the L567 depth-equality
# collision refinement. Exact integers only.
import sys
from fractions import Fraction

def T(x):
    return (3*x+1)//2 if x % 2 == 1 else x//2

def orbit_word(x0, n):
    xs, w = [x0], []
    x = x0
    for _ in range(n):
        w.append(x & 1)
        x = T(x)
        xs.append(x)
    return xs, w

# --- realizer check: R_w(K) >= tau(K) on n = 27 (distinct-value prefix) ---
x0 = 27
N = 120  # orbit reaches 1 within 70 shortcut steps; use distinct prefix only
xs, w = orbit_word(x0, N)
# distinct prefix length
seen = set(); dp = 0
for v in xs:
    if v in seen: break
    seen.add(v); dp += 1
dp -= 1  # positions 0..dp-1 have pairwise distinct values (xs[0..dp-1])
print("distinct-value prefix length (states):", dp)

def first_collision(w, K, limit):
    seen = {}
    for i in range(0, limit-K+1):
        f = tuple(w[i:i+K])
        if f in seen:
            return seen[f], i
        seen[f] = i
    return None

def tau(xs, K):
    # min j with x_j + 1 > 2^K
    for j, v in enumerate(xs):
        if v + 1 > 2**K:
            return j
    return None

print("K | tau(K) | first collision (i,j) within distinct prefix | R=j | R>=tau?")
for K in range(1, 15):
    t = tau(xs, K)
    fc = first_collision(w, K, dp)
    if fc is None:
        print(K, t, "none", "-", "-")
        continue
    i, j = fc
    ok = (t is None) or (j >= t)
    # verify congruence mod 2^K (L260 T1) exactly
    assert (xs[i] - xs[j]) % (2**K) == 0, (K, i, j)
    assert xs[i] != xs[j]
    assert abs(xs[i]-xs[j]) >= 2**K
    print(K, t, (i, j), j, ok)

# --- L567 depth-equality collision refinement, checked exhaustively on n=27 prefix ---
def depth(x):  # v2(x+1)
    d = 0; y = x+1
    while y % 2 == 0:
        y //= 2; d += 1
    return d, y  # (d, mantissa)

print("\nL567 refinement: all collision pairs (equal length-K factors) with K > max depth")
viol = 0; checked = 0
for K in range(3, 13):
    seen = {}
    for i in range(0, dp-K+1):
        f = tuple(w[i:i+K])
        seen.setdefault(f, []).append(i)
    for f, pos in seen.items():
        for a in range(len(pos)):
            for b in range(a+1, len(pos)):
                i, j = pos[a], pos[b]
                di, mi = depth(xs[i]); dj, mj = depth(xs[j])
                if K > max(di, dj):
                    checked += 1
                    # claim: equal depths forced, and v2(m_i - m_j) >= K - d
                    if di != dj:
                        viol += 1; print("VIOLATION depth", K, i, j, di, dj)
                    else:
                        v = 0; y = abs(mi-mj)
                        assert y != 0
                        while y % 2 == 0: y //= 2; v += 1
                        if v < K - di:
                            viol += 1; print("VIOLATION mantissa", K, i, j, di, v)
print("pairs checked:", checked, "violations:", viol)
