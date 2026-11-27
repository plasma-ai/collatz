"""First test of the source-paid exit bank; finite actual sources only."""
from .checks import require
from fractions import Fraction as F
from .histories import pair, v2

def run():
    cases = []
    tested = 0
    for h in [2, 4, 8]:
        for u in [1, 3, 5, 7, 9, 11, 13, 15, 57]:
            n = 2 ** (3 * h + 1) * u - 5
            x = 2 * 9 ** h * u - 5
            hits = []
            for s in range(h):
                y = 2 ** s * (x + 5) - 1
                m = 2 ** (2 * h + s + 1) * u - 1
                require(m < n, 'm < n')
                z = m
                for _ in range(2 * h):
                    require(v2(3 * z + 1) == 1, 'v2(3 * z + 1) == 1')
                    z = (3 * z + 1) // 2
                require(z == y, 'z == y')
                gain = 2 ** (h - s)
                require(gain == F(9, 4) ** h / (2 ** s * F(9, 8) ** h), 'gain == F(9, 4) ** h / (2 ** s * F(9, 8) ** h)')
                rows = pair(x, y, s, cap=65)
                tested += 1
                merged = next((j for j, r in enumerate(rows) if r[0] == r[1] and r[2] == 0), None)
                if merged is not None:
                    hits.append({'s': s, 'j': merged, 'state': rows[merged][0], 'gain': gain, 'smaller_source': m})
            cases.append({'h': h, 'u': u, 'source': n, 'anchor': x, 'hits': hits})
    result = {'tested_candidates': tested, 'cases': cases, 'scope': 'merge within 64 aligned odd steps; no universal or all-length negative'}
    return result
