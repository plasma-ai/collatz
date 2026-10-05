"""Dedupe realized (1,5) length-3 blocks by entry state; residue structure."""
from collections import Counter
def v2(n): return (n & -n).bit_length() - 1
uniq = {}
for seed in range(3, 20000, 2):
    x = seed; steps = 0
    d = v2(x + 1); m = (x + 1) >> d
    run = None
    while steps < 3000 and m*(2**d) - 1 != 1:
        steps += 1
        g = v2(3**d * m - 1)
        num = 3**d * m + 2**g - 1
        t = v2(num); d2 = t - g; m2 = num >> t
        regime = (g == 1) and (m2 <= m)
        if regime:
            if run is None: run = ([(d, m)], [])
            run[1].append((d, d2))
        else:
            if run is not None and len(run[1]) == 3:
                (d0, m0) = run[0][0]
                if d0 % 2 == 1 and m0 % 8 == 5:
                    et = 'A' if g >= 2 else 'B'
                    uniq[(d0, m0)] = (tuple(run[1]), et)
            run = None
        d, m = d2, m2
print(f"unique (1,5) length-3 entry states: {len(uniq)}")
et_c = Counter(v[1] for v in uniq.values()); print(f"by exit: {dict(et_c)}")
w_c = Counter(v[0] for v in uniq.values())
print("words:", {('->'.join(f'{a}:{b}' for a,b in w)): n for w, n in w_c.most_common(4)})
r_c = Counter(m0 % 4096 for (d0, m0) in uniq)
print(f"distinct m0 mod 4096 classes: {len(r_c)}; top: {r_c.most_common(5)}")
d_c = Counter(d0 for (d0, m0) in uniq); print(f"entry depths: {dict(d_c)}")
b_m0 = sorted(m0 for (d0, m0), v in uniq.items() if v[1] == 'B')[:8]
print(f"smallest B-exit entry mantissas: {b_m0}")
