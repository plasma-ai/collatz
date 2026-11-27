"""Select by field independence at Y=2; then measure actual specialization."""

from __future__ import annotations

import json
import math
import time

from core import bareiss_det, degree, evaluate, require, words
from flint import ctx, fmpz_mat, nmod_mat
from profile_body import body


def run():
    ctx.threads = 1
    for n, t in [(4, 16), (6, 9), (6, 36)]:
        for name in ['tm', 'rand1', 'center']:
            start = time.time()
            bits = words(n, name, seed=1 if name == 'rand1' else 0)
            rows, meta = body(n, bits, t)
            print(
                json.dumps(
                    dict(
                        stage='body',
                        n=n,
                        t=t,
                        name=name,
                        dim=len(rows),
                        seconds=time.time() - start,
                    )
                ),
                flush=True,
            )
            h = lambda R: max(sum(abs(int(a)) for a in p.coeffs()) for p in R)
            selected = []
            modrows = []
            prime = 2**61 - 1
            for R in sorted(rows, key=h):
                rv = [int(p(2)) % prime for p in R]
                if nmod_mat(modrows + [rv], prime).rank() > len(modrows):
                    selected.append(R)
                    modrows.append(rv)
                if len(selected) == n + 1:
                    break
            require(len(selected) == n + 1, 'Exact check: len(selected) == n + 1')
            o = [(4 * n * n - k * k + 3) // 4 for k in range(2 * n + 1)]
            jets = [[int(R[k][o[k]]) for k in range(2 * n + 1)] for R in selected]
            points = [evaluate(R) for R in selected]
            cols = []
            for k in range(2 * n + 1):
                test = cols + [k]
                if nmod_mat(
                    [[r[j] for j in test] for r in modrows], prime
                ).rank() > len(cols):
                    cols.append(k)
                if len(cols) == n + 1:
                    break
            det = bareiss_det([[R[k] for k in cols] for R in selected])
            require(det, 'Exact check: det')
            out = dict(
                n=n,
                t=t,
                name=name,
                dim=len(rows),
                field_rank=len(selected),
                point_rank=fmpz_mat(points).rank(),
                jet_rank2=nmod_mat(jets, 2).rank(),
                log2_product_l1=sum(math.log2(h(R)) for R in selected),
                degrees=[degree(R) for R in selected],
                det_degree=det.degree(),
                det_lowest=next((i for i, a in enumerate(det.coeffs()) if a)),
            )
            from flint import fmpz_poly as P

            f = P([-8, 9])
            multiplicity = 0
            while True:
                quot, rem = divmod(det, f)
                if rem:
                    break
                det = quot
                multiplicity += 1
            require(
                multiplicity == 0 and out['point_rank'] == n + 1,
                'Every selected exact minor avoids 8/9',
            )
            if (n, t, name) == (6, 36, 'tm'):
                require(
                    out['jet_rank2'] == 2,
                    'Full point rank need not give full bottom jets',
                )
            out['multiplicity_89'] = multiplicity
            out['factors'] = [(p.degree(), e) for p, e in det.factor()[1]]
            out['seconds'] = round(time.time() - start, 2)
            print(json.dumps(out), flush=True)
