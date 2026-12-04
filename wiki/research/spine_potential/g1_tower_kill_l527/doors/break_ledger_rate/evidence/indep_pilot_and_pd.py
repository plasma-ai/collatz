"""Independent checks: (i) the STRICT-regime pilot table of an earlier survey pass,
(ii) the pd/clearance zero-access example (seed 94953).

Strict regime (CENSUS.md's stated spec): g = 1, m' <= m, and
d' in {floor(d*log2 3), ceil(d*log2 3)}; odd seeds 3 <= n < 100000,
at most 400 anchor hops per seed.  Exact integers only:
floor(d*log2 3) = (3**d).bit_length() - 1.

pd machinery (L527 _index.md): D3(x) = max_{k>=0} (3*v2(T^k(x)+1) - 2k),
x is pd iff D3(x) = 3*v2(x+1).  Clearance at an even exit e is D3(x_e).
"""
from __future__ import annotations

from collections import Counter


def v2(n: int) -> int:
    return (n & -n).bit_length() - 1


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


# ---------- (i) the strict-regime pilot ----------
typeA_by_len = Counter()
gap_by_len = Counter()          # (length, g) -> count, type-A exits only
for seed in range(3, 100000, 2):
    x = seed
    d = v2(x + 1)
    m = (x + 1) >> d
    run = 0
    for _ in range(400):
        if x == 1:
            break
        g = v2(3 ** d * m - 1)
        xn = (3 ** d * m - 1) >> g
        dn = v2(xn + 1)
        mn = (xn + 1) >> dn
        k = (3 ** d).bit_length() - 1           # floor(d*log2 3), exact
        strict = (g == 1 and mn <= m and dn in (k, k + 1))
        if strict:
            run += 1
        else:
            if run >= 1 and g >= 2:             # type-A exit after a nonempty stretch
                typeA_by_len[run] += 1
                gap_by_len[(run, g)] += 1
            run = 0
        x, d, m = xn, dn, mn

for (L, g) in [(1, 3), (2, 3), (2, 2)]:
    num, den = gap_by_len[(L, g)], typeA_by_len[L]
    print(f"strict pilot: length {L}, g={g}: {num}/{den} = {num/den:.6f}")

# ---------- (ii) the zero-access pd example ----------
def orbit(seed: int) -> list[int]:
    xs = [seed]
    while xs[-1] != 1:
        xs.append(T(xs[-1]))
    xs.extend([T(xs[-1])] if False else [])
    tail = xs[-1]
    for _ in range(32):                          # the certified suffix tail
        tail = T(tail)
        xs.append(tail)
    return xs


def D3_and_pd(xs: list[int], i: int) -> tuple[int, bool]:
    best = max(3 * v2(xs[k] + 1) - 2 * (k - i) for k in range(i, len(xs)))
    return best, best == 3 * v2(xs[i] + 1)


seed = 94953
xs = orbit(seed)
print(f"\nseed {seed}: bit_length={seed.bit_length()}, states to first 1 = "
      f"{xs.index(1) + 1}")
print("anchors with their even exit, gap, D3 at the exit, pd flag at the anchor:")
i = 0
rows = []
while i < xs.index(1):
    if xs[i] % 2 == 1 and (i == 0 or xs[i - 1] % 2 == 0):
        d = v2(xs[i] + 1)
        m = (xs[i] + 1) >> d
        g = v2(3 ** d * m - 1)
        e = i + d
        D3e, pd_e = D3_and_pd(xs, e)
        D3r, pd_r = D3_and_pd(xs, i)
        rows.append((i, d, m, g, e, D3e, pd_e, pd_r))
    i += 1
for (r, d, m, g, e, D3e, pd_e, pd_r) in rows:
    mark = "  <== times 49-62 window" if 45 <= r <= 63 else ""
    print(f"  anchor r={r:3d} d={d} m={m:<8d} g={g} e={e:3d} "
          f"Q=D3(x_e)={D3e:3d} pd(anchor)={pd_r}{mark}")
print(f"\nmax clearance over this orbit's even exits: {max(x[5] for x in rows)}")
print(f"seed bit positions >= 17 are all zero: {(seed >> 17) == 0}")
