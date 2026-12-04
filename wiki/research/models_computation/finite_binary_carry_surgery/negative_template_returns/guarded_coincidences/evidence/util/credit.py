"""First test of orienting coincidence switches to pay nonterminality."""

from __future__ import annotations

from .coincidence import bounded, cycle, graph


def run() -> list[dict[str, object]]:
    """Test the nonnegative-per-switch restriction on every named graph."""
    results = []
    for q, x in [(5, 187), (71, 3985), (149, 667), (1753, 6431)]:
        X = cycle(q, x)
        for Y in bounded(q, max(X)):
            if sum(y % 2 for y in Y) * len(X) == sum(z % 2 for z in X) * len(Y):
                continue
            for mode in ['smooth', 'numerator_divides_D']:
                results.append(graph(q, X, Y, mode, nonnegative_credit=True))
    return results
