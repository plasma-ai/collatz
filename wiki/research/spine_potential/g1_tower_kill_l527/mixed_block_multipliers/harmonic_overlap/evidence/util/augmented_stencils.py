"""First test of overlap stencils joined to actual mixed lag directions."""

from __future__ import annotations

import json
from pathlib import Path

from arithmetic_tests import orbit, require
from artifacts import artifact_path
from stencil_grams import fit, product_support, stencil

rows = []
for n, cuts in [
    (9785245695, [18, 36]),
    (28421783759099645432693444557934690303, [66, 132]),
]:
    for N in cuts:
        xs = orbit(n, N)
        # The spine contains every fixed cycle multiplier at all later cuts.
        spine = {(k, 0) for k in range(max(N, 7) + 1)}
        direct = {
            (j - i, xs[j] - xs[i])
            for i in range(N)
            for j in range(i + 1, min(N, i + 10))
            if xs[j] >= xs[i]
        }
        base = spine | direct
        circ = product_support([stencil(xs, t) for t in range(4)])
        for name, support in [
            ('mixed_lags', base),
            ('mixed_lags_and_stencils', base | set(circ)),
        ]:
            trial = fit(xs, sorted(support))
            require(
                trial['product_time'] == trial['expected_product_time'], 'full terminal'
            )
            rows.append(dict(n=str(n), N=N, space=name, **trial))
            print(
                n,
                N,
                name,
                trial['support'],
                trial['energy_float'],
                trial['product_time'],
                flush=True,
            )

artifact_path(Path(__file__).stem + '.json').write_text(
    json.dumps(rows, indent=2) + '\n'
)
print('all proposed coefficients priced exactly; no cofinal assertion')
