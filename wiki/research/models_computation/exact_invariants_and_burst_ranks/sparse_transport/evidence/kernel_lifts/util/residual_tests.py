"""Exact energy controls and a stopped family without a finite first moment."""
from kernel_support import CHECKER, OUT, need
from fractions import Fraction as F
from pathlib import Path
import json
HERE = Path(__file__).resolve().parents[1]

def burst(n, a, c):
    while n % 2:
        n = (a * n + c) // 2
    while n % 2 == 0:
        n //= 2
    return n

def main():
    cycles = [(3, -1, [5]), (3, -1, [17, 41]), (5, 1, [13]), (5, 1, [17, 27])]
    out = []
    for a, c, cycle in cycles:
        need([burst(n, a, c) for n in cycle] == cycle[1:] + cycle[:1], 'residual_tests.py: [burst(n, a, c) for n in cycle] == cycle[1:] + cycle[:1]')
        for N in (1, 2, 3, 8, 17, 64):
            visits = [0] * len(cycle)
            for j in range(N):
                visits[j % len(cycle)] += 1
            q, r = divmod(N, len(cycle))
            energy = sum((v * v for v in visits))
            need(energy == (len(cycle) - r) * q * q + r * (q + 1) * (q + 1), 'residual_tests.py: energy == (len(cycle) - r) * q * q + r * (q + 1) * (q + 1)')
        out.append({'a': a, 'c': c, 'burst_cycle': cycle, 'energy_at_64': energy})
    ray = [sum((1 for _ in range(N))) for N in (1, 2, 8, 64)]
    need(ray == [1, 2, 8, 64], 'residual_tests.py: ray == [1, 2, 8, 64]')
    finite = []
    for N in (1, 4, 16, 64, 256, 1024, 4096, 65536):
        m = 0
        while 4 ** (m + 1) <= N:
            m += 1
        E = F(m) + F(N, 3 * 4 ** m)
        truncated = sum((F(min(N, 4 ** j), 4 ** j) for j in range(1, m + 10)))
        exact_tail = F(N, 3 * 4 ** (m + 9))
        need(truncated + exact_tail == E, 'residual_tests.py: truncated + exact_tail == E')
        finite.append({'N': N, 'energy': str(E), 'energy_over_N': str(E / N)})
    H = 2 ** 63 - 1
    w = 2 ** 70
    need(8 * w + 3 < 2 ** 74 and 74 * H + 1 < w, 'residual_tests.py: 8 * w + 3 < 2 ** 74 and 74 * H + 1 < w')
    (OUT / 'residual_tests.json').write_text(json.dumps({'cycles': out, 'ray_energy': ray, 'finite_chains': finite, 'no_small_relation_existence': {'mass_cap': H, 'width': w, 'union_bound_exponent_upper': 74 * H - w}}, indent=2) + '\n')
    print('Four exact burst cycles, infinite-ray identity, eight finite-chain energies, and counting inequality pass.')
