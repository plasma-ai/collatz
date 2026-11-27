"""Transport the literal old boundary weight across a full same-source return.

Exploratory numerical integrations; all formulae retain the full reciprocal
price. The old channel is not silently replaced by a newly fitted reference.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from artifacts import artifact_path
from harmonic_weights import np, optimize, price, sample

base = json.loads(artifact_path('harmonic_weights.json').read_text())
out = []
for n, N, M in [
    (9785245695, 18, 36),
    (28421783759099645432693444557934690303, 66, 132),
]:
    old_row = next(row for row in base if int(row['n']) == n and row['N'] == N)
    pi = np.array(old_row['with_period_envelopes']['law'])
    grid = 1 << max(10, (16 * M).bit_length())
    Vt, Wt, labels, _ = sample(n, M, 3, 1, 16, 64, 1907, grid)
    Vnt, Wnt, _, _ = sample(n, N, 3, 1, 16, 64, 1907, grid)
    V, W, _, _ = sample(n, M, 3, 1, 16, 128, 3001, grid)
    Vn, Wn, _, _ = sample(n, N, 3, 1, 16, 128, 3001, grid)
    St, S = pi @ (1 / Wnt), pi @ (1 / Wn)
    Wt = np.concatenate((Wt, (1 / St)[None, :]))
    W = np.concatenate((W, (1 / S)[None, :]))
    q, fit = optimize(Vt.reshape(-1), Wt)
    new = price(V.reshape(-1), W, q)
    shape = -float(np.mean(np.log(S)))
    old_N = shape + math.log(float(np.mean(Vn.reshape(-1) * S)))
    old_M = shape + math.log(float(np.mean(V.reshape(-1) * S)))
    forcing = old_M - old_N
    saving = old_M - new['price']
    out.append(
        dict(
            n=str(n),
            N=N,
            M=M,
            time_grid=grid,
            old_complete_price=old_N,
            old_forced_price=old_M,
            new_complete_price=new['price'],
            log_full_return_forcing=forcing,
            new_mixing_saving=saving,
            unpaid_increment=forcing - saving,
            fit=fit,
            new_weight=new,
            labels=labels + ['literal_old_channel'],
        )
    )
    print(
        n,
        N,
        M,
        'old',
        old_N,
        'forced',
        old_M,
        'new',
        new['price'],
        'forcing',
        forcing,
        'saving',
        saving,
        'unpaid',
        forcing - saving,
        flush=True,
    )

artifact_path(Path(__file__).stem + '.json').write_text(
    json.dumps(out, indent=2) + '\n'
)
print('complete old-channel transport saved; diagnostics only')
