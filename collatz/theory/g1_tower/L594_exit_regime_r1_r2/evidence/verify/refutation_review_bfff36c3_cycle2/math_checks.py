from math import gcd

def v2(n): return (n & -n).bit_length() - 1
def T(x): return (3 * x + 1) // 2 if x & 1 else x // 2

def anchors_T(seed):
    xs = [seed]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    return [(t, x) for t, x in enumerate(xs)
            if x & 1 and (t == 0 or not (xs[t-1] & 1))]

def hop_data(anc):
    for (t, x), (t2, x2) in zip(anc, anc[1:]):
        d = v2(x + 1); m = (x + 1) >> d
        d2 = v2(x2 + 1); m2 = (x2 + 1) >> d2
        yield d, m, t2 - (t + d), d2, m2

bad_u = bad_r1 = n = 0; lower_fail = None; equal = set()
for seed in range(1, 20000, 2):
    for d, m, g, d2, m2 in hop_data(anchors_T(seed)):
        n += 1
        assert g == v2(3**d * m - 1) >= 1 and d2 >= 1
        bad_u += m2 * 2**(d2 + g) != 3**d * m + (2**g - 1)
        bad_r1 += g == 1 and gcd(m, m2) != 1
        if g == 1 and m2 <= m and not m < 4 * m2 and lower_fail is None:
            lower_fail = (seed, d, m, d2, m2)
        if g == 1 and m2 == m:
            equal.add((d, m))
print(n, "hops; THEOREM U failures", bad_u, "; R-1 failures", bad_r1)
print("regime hop violating m < 4m' (bracket is NOT claimed there):", lower_fail)
print("g=1 hops with m' == m below 20000 (only 1->1 is possible):", equal)

def ceil_log2_3(d):
    k = 0
    while 2**k < 3**d: k += 1
    return k

def family(d):
    dp = ceil_log2_3(d); mod = 2**(dp + 1)
    m = (-pow(3**d, -1, mod)) % mod
    if v2(3**d * m + 1) != dp + 1: m += mod
    assert m & 1 and v2(3**d * m + 1) == dp + 1
    return m, dp

ok = True
for d in range(1, 121):
    m, dp = family(d)
    g = v2(3**d * m - 1); x2 = (3**d * m - 1) >> g
    d2 = v2(x2 + 1); m2 = (x2 + 1) >> d2
    ok &= g == 1 and d2 == dp and m2 < m < 4 * m2 and gcd(m, m2) == 1
    if d <= 40:  # literal orbit check for moderate d
        (t0, a0), (t1, a1) = anchors_T(2**d * m - 1)[:2]
        ok &= a0 == 2**d * m - 1 and a1 == x2 and t1 - (t0 + d) == 1
print("per-window family d=1..120 all clauses:", ok)

depths = [3]
for _ in range(8): depths.append(ceil_log2_3(depths[-1]))
word = sum(([1] * d + [0] for d in depths), [])
x = 0
for k in range(len(word)):            # bit-by-bit lift of the parity word
    for b in (0, 1):
        cand = x | (b << k); y = cand; good = True
        for j in range(k + 1):
            if (y & 1) != word[j]: good = False; break
            y = T(y)
        if good: x = cand; break
    else: raise AssertionError(k)
seed = x or 2**len(word)
xs = [seed]
for _ in word: xs.append(T(xs[-1]))
assert [v & 1 for v in xs[:-1]] == word
anc = [(t, v) for t, v in enumerate(xs[:-1]) if v & 1 and (t == 0 or not (xs[t-1] & 1))]
st = len(anc) == len(depths)
for (t, a), (t2, a2), de in zip(anc, anc[1:], depths):
    d = v2(a + 1); m = (a + 1) >> d; d2 = v2(a2 + 1); m2 = (a2 + 1) >> d2
    g = t2 - (t + d)
    st &= d == de and g == 1 and m2 < m < 4 * m2 and gcd(m, m2) == 1
    st &= m2 * 2**(d2 + g) == 3**d * m + 1
print("staircase", depths, "every hop regime+bracket+coprime:", st,
      "seed bits", seed.bit_length())
