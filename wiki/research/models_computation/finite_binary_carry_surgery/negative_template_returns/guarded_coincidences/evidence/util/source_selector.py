"""Construct candidate outputs from source rows, then certify chart closure.

No output cycle is provided as input. This is a finite construction algorithm,
not a theorem that it always succeeds.
"""

from __future__ import annotations

from .coincidence import PHASES, cycle, graph, split
from .common import require


def run() -> list[dict[str, object]]:
    """Construct capped seeds from each source and certify discovered outputs."""
    results = []
    for q, start in [(5, 187), (71, 3985), (149, 667), (1753, 6431)]:
        X = cycle(q, start)
        M = max(X)
        seeds = set()
        states = 0
        for x in X:
            for a in PHASES:
                v = -q * a
                c = split(x - v)[0]
                z2 = c
                while z2 < M - v:
                    z3 = z2
                    while z3 < M - v:
                        z = z3 + v
                        if 0 < z < M:
                            seeds.add(z)
                            states += 1
                        z3 *= 3
                    z2 *= 2
        outcomes = {}
        cycles = {}
        for seed in sorted(seeds):
            path = []
            where = {}
            z = seed
            while 0 < z < M and z not in outcomes and (z not in where):
                where[z] = len(path)
                path.append(z)
                z = (3 * z + q) // 2 if z % 2 else z // 2
            outcome = None
            if z in where:
                C = path[where[z] :]
                i = C.index(min(C))
                C = C[i:] + C[:i]
                outcome = min(C)
                cycles[outcome] = C
            elif z in outcomes:
                outcome = outcomes[z]
            for z in path:
                outcomes[z] = outcome
        certificates = []
        for Y in cycles.values():
            if sum(y % 2 for y in Y) * len(X) == sum(x % 2 for x in X) * len(Y):
                continue
            cert = graph(q, X, Y, 'smooth')
            if cert['witness'] is not None:
                require(
                    2 * sum(y % 2 for y in Y) > len(Y),
                    '2 * sum((y % 2 for y in Y)) > len(Y)',
                )
                certificates.append(cert)
        results.append(
            {
                'q': q,
                'source_min': start,
                'source_max': M,
                'states': states,
                'seeds': len(seeds),
                'cycles': list(cycles.values()),
                'certificates': certificates,
            }
        )
    require(results[0]['certificates'], "results[0]['certificates']")
    return results
