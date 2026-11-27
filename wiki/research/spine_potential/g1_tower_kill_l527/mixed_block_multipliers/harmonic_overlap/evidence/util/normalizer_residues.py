"""Exact residue-pair inputs for the harmonic normalizer formula."""

from __future__ import annotations

import json
from pathlib import Path

from arithmetic_tests import orbit
from artifacts import artifact_path

rows = []
for n, N in [
    (9785245695, 18),
    (9785245695, 36),
    (28421783759099645432693444557934690303, 66),
    (28421783759099645432693444557934690303, 132),
]:
    xs = orbit(n, N)
    valuations = []
    for i, x in enumerate(xs):
        for y in xs[i + 1 :]:
            d, v = abs(y - x), 0
            if not d:
                continue
            while d % 3 == 0:
                v += 1
                d //= 3
            valuations.append(v)
    row = dict(
        n=str(n),
        N=N,
        max_v3_nonzero_difference=max(valuations),
        ordered_offdiagonal_residue_pairs={
            str(j): 2 * sum(v >= j for v in valuations) for j in [1, 4, 16, 32, 64, 65]
        },
    )
    rows.append(row)
    print(row)

artifact_path(Path(__file__).stem + '.json').write_text(
    json.dumps(rows, indent=2) + '\n'
)
