"""Prime cancellation by actual negative-template means, and unit guard family."""

from __future__ import annotations

from fractions import Fraction as F

from .audit import cycle
from .coincidence import PHASES, split
from .common import require


def seed_completions(q: int, S: int, p: int, M: int) -> list[dict[str, object]]:
    """Enumerate every positive integral contracting completion under the cap."""
    rows = []
    for a in PHASES:
        v = -q * a
        c = split(S - p * v)[0]
        z2 = c
        while z2 < M - v:
            z3 = z2
            while z3 < M - v:
                z = z3 + v
                if 0 < z < F(S, p):
                    rho = F(p * z3, S - p * v)
                    require(0 < rho < 1, '0 < rho < 1')
                    require(
                        v + rho * (F(S, p) - v) == z, 'v + rho * (F(S, p) - v) == z'
                    )
                    mass = F(p, rho)
                    require(mass > p, 'mass > p')
                    rows.append(
                        {'v': v, 'z': z, 'rho': str(rho), 'total_weight': str(mass)}
                    )
                z3 *= 3
            z2 *= 2
    return rows


def trace(q: int, z: int, M: int) -> dict[str, object]:
    """Follow a native seed to cap exit or exact repetition."""
    path = []
    pos = {}
    while 0 < z < M and z not in pos:
        pos[z] = len(path)
        path.append(z)
        z = (3 * z + q) // 2 if z % 2 else z // 2
    return {'path': path, 'exit': z, 'cycle': path[pos[z] :] if z in pos else None}


def run() -> dict[str, object]:
    """Check prime completion, terminal collapse and the finite unit guard family."""
    q = 1753
    X = cycle(q, 6431)
    S = 3 * X[0] + 2 * X[11]
    require(S == 40319, 'S == 40319')
    completed = seed_completions(q, S, 5, max(X))
    for r in completed:
        r['trace'] = trace(q, r['z'], max(X))
    explicit = next(r for r in completed if r['v'] == -5 * q and r['rho'] == '5/8')
    require(
        explicit['z'] == q and 3 * X[0] + 2 * X[11] + 3 * (-5 * q) == 8 * q,
        "explicit['z'] == q and 3 * X[0] + 2 * X[11] + 3 * (-5 * q) == 8 * q",
    )
    unit = seed_completions(1, 3 * 3 + 2 * 5, 5, 8)
    require(
        any(r['z'] == 2 and r['v'] == -1 and (r['rho'] == '5/8') for r in unit),
        "any((r['z'] == 2 and r['v'] == -1 and (r['rho'] == '5/8') for r in unit))",
    )
    family = []
    KMAX = 400
    for k in range(1, KMAX + 1):
        pow3 = 3**k
        h = pow3.bit_length()
        D = 2**h - pow3
        for b in range(1, k + 1):
            if (3**b - 1) % D:
                continue
            a = k - b
            x = 8 * 2**h * ((3**b - 1) // D) - 17
            r = F(3**a, 2**h)
            s = F(1, 3**b)
            y = -17 + r * (x + 17)
            if x <= 0 or y.denominator != 1 or y <= 0 or (not y < x):
                continue
            require(y == -25 + s * (x + 25), 'y == -25 + s * (x + 25)')
            family.append(
                {
                    'k': k,
                    'h': h,
                    'a': a,
                    'b': b,
                    'D': D,
                    'x': x,
                    'y': int(y),
                    'rho': str(r),
                    'sigma': str(s),
                    'jump': str(s / r),
                }
            )
    require(
        any(r['x'] == 4079 and r['y'] == 127 for r in family),
        "any((r['x'] == 4079 and r['y'] == 127 for r in family))",
    )
    result = {
        'q1753_source': X,
        'q1753_completions': completed,
        'unit_source_rows': [3, 5],
        'unit_completions': unit,
        'family_bound': KMAX,
        'family': family,
    }
    return result
