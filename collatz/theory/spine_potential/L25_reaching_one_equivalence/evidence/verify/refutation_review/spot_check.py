"""Grader spot-check of the two load-bearing steps of L25's proof (frozen 2026-09-18).

Route: symbolic reasoning over 2-adic structure, not orbit iteration.

Step 1 (micro-claim, (ii)=>(iii)): for odd n, the first v(n) T-steps are
  T^i(n) = (3n+1)/2^i.  Any k with 1 <= k < v(n) and T^k(n) = 1 would force
  3n+1 = 2^k.  So the ONLY odd n whose T-orbit could hit 1 strictly inside
  the halving segment are n = (2^k - 1)/3 with k odd... but then v(n) = k,
  not > k.  Check: for every k in 1..60 with 3 | 2^k - 1, n = (2^k-1)/3 is
  odd and v2(3n+1) == k exactly (never > k).  Also check the boundary case
  directly: for all odd n <= 2*10^6 and every k in [1, v(n)-1], (3n+1)>>k != 1.

Step 2 ((i)=>(ii), odd case): for odd n >= 3, C(n) = 3n+1 >= 10, so the
  minimal C step count kC(n) >= 2 and C^2(n) = T(n).  Check: for odd
  n in [3, 2*10^6], C(C(n)) == T(n) and C(n) != 1; and for even n,
  C(n) == T(n).  Also check the reduction is strictly decreasing in k:
  with kC minimal, kC(T(n)) == kC(n) - 2 for odd n >= 3 that reach 1
  within horizon (this is the induction's descent, checked on the
  minimal-count observable, a different quantity from the proof's
  arbitrary k).

Corollary typing: T maps Z>=1 into Z>=1 and Syr maps odd Z>=1 into odd
  Z>=1 (checked to 2*10^6), Syr(1) = 1, T(1) = 2, T(2) = 1.
"""
import sys

B = 2_000_000

def v2(m):
    return (m & -m).bit_length() - 1

def C(n):
    return n >> 1 if n % 2 == 0 else 3 * n + 1

def T(n):
    return n >> 1 if n % 2 == 0 else (3 * n + 1) >> 1

def syr(n):
    m = 3 * n + 1
    return m >> v2(m)

fails = []

# Step 1a: the only candidates 3n+1 = 2^k give v(n) = k exactly.
for k in range(1, 61):
    if (2**k - 1) % 3 == 0:
        n = (2**k - 1) // 3
        if n % 2 == 0:
            fails.append(f"step1a: n=(2^{k}-1)/3 even")
        if v2(3 * n + 1) != k:
            fails.append(f"step1a: v2(3n+1) != {k} at n={n}")
# Step 1b: direct boundary check.
for n in range(1, B + 1, 2):
    m = 3 * n + 1
    v = v2(m)
    for k in range(1, v):
        if (m >> k) == 1:
            fails.append(f"step1b: (3n+1)/2^{k} = 1 at odd n={n}, k<v={v}")
            break
    if fails:
        break

# Step 2: fusing and k >= 2 for odd n >= 3; minimal-count descent.
def kmin(n, step, horizon=10000):
    x, k = n, 0
    while x != 1:
        if k >= horizon:
            return None
        x = step(x); k += 1
    return k

for n in range(1, B + 1):
    if n % 2 == 0:
        if C(n) != T(n):
            fails.append(f"step2: C != T at even {n}"); break
    elif n >= 3:
        if C(n) == 1 or C(C(n)) != T(n):
            fails.append(f"step2: odd case fusing fails at {n}"); break
        if syr(n) % 2 == 0 or syr(n) < 1:
            fails.append(f"typing: Syr leaves odd Z>=1 at {n}"); break
    if T(n) < 1:
        fails.append(f"typing: T leaves Z>=1 at {n}"); break

unknown = 0
for n in range(3, 200_001, 2):
    a, b = kmin(n, C), kmin(T(n), C)
    if a is None or b is None:
        unknown += 1; continue
    if b != a - 2:
        fails.append(f"step2 descent: kC(T(n)) != kC(n)-2 at odd n={n}"); break

if syr(1) != 1 or T(1) != 2 or T(2) != 1:
    fails.append("typing: Syr(1)/T(1)/T(2) wrong")

for f in fails[:10]:
    print("FAIL:", f)
print(f"grader spot-check: {'PASS' if not fails else 'FAIL'} (bound {B}; descent check to 200000, UNKNOWN={unknown})")
sys.exit(0 if not fails else 1)
