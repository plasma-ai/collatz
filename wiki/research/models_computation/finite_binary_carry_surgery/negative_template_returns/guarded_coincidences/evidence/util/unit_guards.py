"""Unit lattice first test of smooth negative-center coincidences."""

from __future__ import annotations

from fractions import Fraction as F

from .coincidence import PHASES, slopes, split
from .common import require


def run() -> dict[str, object]:
    """Check all declared center pairs and integer inputs through the bound."""
    B = 50000
    cores = [split(n)[0] for n in range(1, B + max(PHASES) + 1)]
    out = []
    total = 0
    nonterminal = 0
    at4079 = []
    for i, a in enumerate(PHASES):
        for b in PHASES[i + 1 :]:
            groups = {}
            for x in range(1, B + 1):
                key = (cores[x + a - 1], cores[x + b - 1])
                for y in groups.get(key, []):
                    total += 1
                    if y < 3:
                        continue
                    nonterminal += 1
                    r = F(y + a, x + a)
                    s = F(y + b, x + b)
                    require(
                        slopes(r)[0] == slopes(s)[0] == 1 and r != s,
                        'slopes(r)[0] == slopes(s)[0] == 1 and r != s',
                    )
                    row = {
                        'x': x,
                        'y': y,
                        'a': a,
                        'b': b,
                        'rho': str(r),
                        'sigma': str(s),
                        'switch_ratio': str(s / r),
                    }
                    require(
                        -a + r * (x + a) == -b + s * (x + b) == y,
                        '-a + r * (x + a) == -b + s * (x + b) == y',
                    )
                    if x >= 1000:
                        out.append(row)
                    if x == 4079:
                        at4079.append(row)
                groups.setdefault(key, []).append(x)
    out.sort(key=lambda r: (-r['x'], -r['y']))
    result = {
        'bound': B,
        'pairs': total,
        'nonterminal_entry_pairs': nonterminal,
        'large': out,
        'at4079': at4079,
    }
    return result
