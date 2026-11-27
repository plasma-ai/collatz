"""Reconstruct two counterexamples to pair dominance for branch-balanced banks."""

import itertools, json, sys
from pathlib import Path
from fractions import Fraction

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from branch_balance import run

out = []
for z0 in (28, 704):
    hist = history(z0)
    ds = [v2(z) for z in hist[0]]
    pd = [
        t
        for t in range(len(hist[1]) - 8)
        if ds[t] <= 3
        and all(3 * ds[s] - 2 * (s - t) <= 3 * ds[t] for s in range(t, len(ds)))
    ]
    tested = 0
    best = None
    for ts in itertools.combinations(pd, 4):
        k = next(
            (
                k
                for k in range(len(hist[1]) - max(ts))
                if len({hist[1][t + k] for t in ts}) > 1
            ),
            None,
        )
        if k is None or sum(hist[1][t + k] for t in ts) != 2:
            continue
        r = run(dict(seed=z0, cuts=ts, first_split=k))
        tested += 1
        if best is None or Fraction(r['ratio_to_best_pair']) > Fraction(
            best['ratio_to_best_pair']
        ):
            best = r
        if Fraction(r['ratio_to_best_pair']) > 1:
            break
        if tested == 50000:
            break
    out.append(dict(seed=z0, tested=tested, best=best))
    print('seed', z0, 'tested', tested, 'best', best, flush=True)
Path(sys.argv[2]).write_text(json.dumps(out, indent=2))
