"""Fragmentation persists with growing clocks and a uniform real envelope.

Every word has its own finite ordinary integer source. No infinite integer
realization is claimed. The universal count has a separate algebraic proof.
"""
from checks import require
from itertools import product
import json
import math
from endpoint_centers import LOCAL
rows = []
for n in range(1, 8):
    clocks = list(range(8, 8 + n))
    N = sum(clocks)
    modulus = 1 << N + 1
    roots = set()
    for word in product([1, 5, 7], repeat=n):
        B, clock = (0, 0)
        for K, C in zip(clocks, word):
            B = 3 ** K * B + (1 << clock) * C
            clock += K
        M = ((1 << N) - B) * pow(3 ** N, -1, modulus) % modulus
        M += (1 - M) * pow(modulus, -1, 3) % 3 * modulus
        require(M > 0 and M % 6 == 1, 'growing_interval_test: M > 0 and M % 6 == 1')
        m, prefix = (M, 0)
        for K, C in zip(clocks, word):
            m, r = divmod(3 ** K * m + C, 1 << K)
            prefix += K
            require(r == 0 and m > 0 and (math.gcd(m, 6) == 1), 'growing_interval_test: r == 0 and m > 0 and (math.gcd(m, 6) == 1)')
            require(C ** 1000 <= 1 << 951 * K, 'growing_interval_test: C ** 1000 <= 1 << 951 * K')
            require(m * (1 << prefix) <= 2 * M * 3 ** prefix, 'growing_interval_test: m * (1 << prefix) <= 2 * M * 3 ** prefix')
        roots.add((M - 1) // 6)
    require(len(roots) == 3 ** n, 'growing_interval_test: len(roots) == 3 ** n')
    ordered = sorted(roots)
    components = sum((i == 0 or ordered[i] > ordered[i - 1] + 1 for i in range(len(ordered))))
    require(components * (1 << clocks[0]) >= 3 ** n, 'growing_interval_test: components * (1 << clocks[0]) >= 3 ** n')
    rows.append(dict(n=n, K=clocks, N=N, selected_roots=len(roots), selected_source_components=components, full_survivor_component_lower=(len(roots) + (1 << clocks[0]) - 1) // (1 << clocks[0]), growth_constant=1))
(LOCAL / 'growing_interval_test.json').write_text(json.dumps(rows, indent=2) + '\n')
print(json.dumps(rows, indent=2))
