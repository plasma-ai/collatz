"""Realized length-3 blocks from cell (odd d, m=5 mod 8): depth words + exit."""
from collections import Counter
def v2(n): return (n & -n).bit_length() - 1
words = Counter(); cells = Counter()
for seed in range(3, 20000, 2):
    x = seed; steps = 0
    # walk anchors: x odd anchor start when previous was even or start
    # simpler: iterate anchor chain directly from the seed's first anchor
    d = v2(x + 1); m = (x + 1) >> d
    run = None
    while steps < 3000 and m*(2**d) - 1 != 1:
        steps += 1
        g = v2(3**d * m - 1)
        num = 3**d * m + 2**g - 1
        t = v2(num); d2 = t - g; m2 = num >> t
        regime = (g == 1) and (m2 <= m)
        if regime:
            if run is None: run = ([(d, d2)], (d % 2, m % 8))
            else: run[0].append((d, d2))
        else:
            if run is not None and len(run[0]) == 3:
                et = 'A' if g >= 2 else 'B'
                cells[(run[1], et)] += 1
                if run[1] == (1, 5):
                    words[(tuple(run[0]), et)] += 1
            run = None
        d, m = d2, m2
print("realized length-3 by entry cell/exit:")
for (c, et), n in sorted(cells.items(), key=lambda kv: -kv[1])[:8]:
    print(f"  cell{c} exit={et}: {n}")
print("\nrealized (1,5) length-3 depth words [top 8]:")
for (w, et), n in sorted(words.items(), key=lambda kv: -kv[1])[:8]:
    print(f"  {'->'.join(f'{a}:{b}' for a,b in w)} exit={et}  n={n}")
