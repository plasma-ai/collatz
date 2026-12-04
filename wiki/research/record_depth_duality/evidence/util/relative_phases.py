"""Complete finite phase-cell/relative-tuple test; exact rational endpoints."""

from __future__ import annotations

from fractions import Fraction as F

from .relative_tuples import arena


def run_case(points, diameter, length):
    states, ed = arena(points, diameter)
    cells = [(F(1), F(2), 1, 1, set(range(len(states))))]
    history = []
    for j in range(1, length + 1):
        new = []
        for lo, hi, P, Q, active in cells:
            cut = F(3 * Q, 2 * P)
            for e, left, right in ((2, lo, min(hi, cut)), (1, max(lo, cut), hi)):
                if left >= right:
                    continue
                following = {t for s in active for t in ed[e][s]}
                if following:
                    new.append((left, right, P << e, Q * 3, following))
        cells = new
        history.append(
            {
                'length': j,
                'live_phase_cells': len(cells),
                'live_cell_tuple_pairs': sum(len(t[-1]) for t in cells),
            }
        )
        if not cells:
            return {
                'points': points,
                'diameter': diameter,
                'all_phases_die_at': j,
                'last_live_cells': history[-2] if j > 1 else None,
            }
    return {
        'points': points,
        'diameter': diameter,
        'survives_through': length,
        'last': history[-1],
    }
