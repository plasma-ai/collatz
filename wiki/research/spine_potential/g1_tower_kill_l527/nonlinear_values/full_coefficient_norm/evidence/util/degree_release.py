"""Targeted nonlinear-degree release at the retained affine rank hole."""

from __future__ import annotations

import json
import math

from .nonaffine_norms import OUT, c, run_case


def main():
    bits = []
    for s in range(1, 45):
        ceil = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        bits += [1] * (4 * s) + [0] * (1 + 6 * s - 2 * ceil)
    f = c.series_from_parities(bits)[0]
    results = []
    for L, M, D in [(10, 27, 3), (10, 27, 4), (63, 186, 3)]:
        results.append(run_case('allzero_degree_release', f, L, M, D))
        (OUT / 'degree_release.json').write_text(json.dumps(results, indent=2) + '\n')
    print('PASS', len(results), flush=True)
