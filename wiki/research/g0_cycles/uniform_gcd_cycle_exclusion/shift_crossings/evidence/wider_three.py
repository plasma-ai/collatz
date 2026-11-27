"""Complete bounded three-point transport diagnostic on a literal fixture.

Called by main.py, which supplies and checks the fixture and conductor.
This is a finite window, not a universal support-size obstruction.
"""

from __future__ import annotations

from collections.abc import Callable
from itertools import product


def check_wider(
    w: list[int], delta: int, ns: list[int], require: Callable[[bool, str], None]
) -> None:
    """Check every declared shift, sign and magnitude-offset combination."""
    kmax, a = len(w), sum(w)
    require((kmax, a) == (306, 485), 'wider diagnostic totals')
    y = 3**kmax
    prefix = [0]
    for e in w + w:
        prefix.append(prefix[-1] + e)
    powers = [3**p for p in range(kmax)]
    centers = []
    for v in powers:
        floor = v.bit_length() - 1
        nearest = floor + (v * v > 2 ** (2 * floor + 1))
        centers.append(-nearest)
    screened = crossings = hits = 0
    for p in range(1, kmax):
        for q in range(p + 1, kmax):
            for d2, d3 in product(range(-2, 3), repeat=2):
                b2, b3 = centers[p] + d2, centers[q] + d3
                mu = min(0, b2, b3)
                c0 = 2 ** (-mu)
                c2, c3 = 2 ** (b2 - mu) * powers[p], 2 ** (b3 - mu) * powers[q]
                bound = delta * (c2 + c3)
                for s2, s3 in ((1, -1), (-1, 1), (-1, -1)):
                    constant = c0 + s2 * c2 + s3 * c3
                    if abs(constant) * y >= bound:
                        continue
                    screened += 1
                    values, forcing = [], []
                    for k in range(kmax):
                        a2 = b2 + prefix[k + p] - prefix[k]
                        a3 = b3 + prefix[k + q] - prefix[k]
                        mk = min(0, a2, a3)
                        cc = (2 ** (-mk), s2 * 2 ** (a2 - mk), s3 * 2 ** (a3 - mk))
                        values.append(
                            cc[0] * ns[k]
                            + cc[1] * ns[(k + p) % kmax]
                            + cc[2] * ns[(k + q) % kmax]
                        )
                        forcing.append(sum(cc))
                    for k in range(kmax):
                        if values[k] * values[(k + 1) % kmax] >= 0:
                            continue
                        crossings += 1
                        if abs(forcing[k]) <= 3 and forcing[k] % 2:
                            require(
                                0 < abs(values[k]) < delta, 'strict small odd crossing'
                            )
                            hits += 1
    require(
        (screened, crossings, hits) == (2521, 1764, 0), 'complete wider-three window'
    )
    print(
        'Wider three-point window: 2521 admitted candidates, 1764 strict crossings, no hits.'
    )
