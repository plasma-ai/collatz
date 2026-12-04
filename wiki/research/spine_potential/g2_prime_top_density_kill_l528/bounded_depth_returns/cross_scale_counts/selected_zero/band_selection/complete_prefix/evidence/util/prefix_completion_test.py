"""Test prefix-pair contraction after summing ALL guarded completions.

Uses the same complete original bands, no sampled or relaxed windows.
Only canonical past prefixes are fixed; future word types, terminal depths,
current states and every remaining past completion are all summed first.
"""

from collections import Counter, defaultdict
import json
import sys

from locations import REPO as ROOT
from locations import OUTPUT as HERE

sys.path.insert(
    0,
    str(
        ROOT
        / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/affine_translation_energy/evidence/util'
    ),
)
from arithmetic import future_set, past_set, targets


def need(p, s):
    if not p:
        raise RuntimeError(s)


def word(z, target):
    out = []
    while sum(out) < target:
        d = 3 if (2 * z - 1) % 27 == 0 else 2
        need((2 * z - 1) % 3**d == 0, 'greedy inverse divisibility')
        z = 2**d * ((2 * z - 1) // 3**d)
        need(z >= 4, 'greedy positivity')
        out.append(d)
    return tuple(out)


def prefix(w, cost):
    k = 0
    while sum(w[:k]) < cost and k < len(w):
        k += 1
    return w[:k]


sets = {}
for b in [12, 18, 27, 40, 60]:
    saved = HERE / f'aggregate_{b}.json'
    if saved.exists() and 'F' in (row := json.loads(saved.read_text())):
        f, p = row['F'], row['P']
    else:
        f, p = sorted(future_set(b)[0]), sorted(past_set(b)[0])
    sets[b] = (f, [(z, word(z, targets(b)[1])) for z in p])

tested = 0
bad = []
all_signs = [0, 0, 0]
first_fail = [None, None, None]
incompatible = [None, None]
profiles = []
for ell in range(12):
    bands = {}
    for b, (ff, pp) in sets.items():
        cells = defaultdict(lambda: [0] * 4)
        for h in range(4):
            mod = 16 * 3 ** (ell + h)
            hist = Counter(z % mod for z in ff)
            for z, w in pp:
                cells[prefix(w, ell)][h] += hist.get(z % mod, 0)
        bands[b] = {k: v for k, v in cells.items() if v[0]}
    profiles.append(
        dict(
            ell=ell,
            bands={
                str(b): [[list(k), v] for k, v in g.items()] for b, g in bands.items()
            },
        )
    )
    for b, left in bands.items():
        for c, right in bands.items():
            if b >= c:
                continue
            for lp, lv in left.items():
                for rp, rv in right.items():
                    tested += 1
                    ds = [2 * (3**h * lv[h] * rv[h] - lv[0] * rv[0]) for h in (1, 2, 3)]
                    witness = dict(
                        bands=[b, c],
                        ell=ell,
                        prefixes=[lp, rp],
                        counts=[lv, rv],
                        defects=ds,
                    )
                    for h, d in enumerate(ds):
                        if d > 0:
                            all_signs[h] += 1
                            if first_fail[h] is None:
                                first_fail[h] = witness
                    if ds[1] > 0 and ds[2] > 0:
                        bad.append(witness)
                    if ds[1] > 0 >= ds[2] and incompatible[0] is None:
                        incompatible[0] = witness
                    if ds[2] > 0 >= ds[1] and incompatible[1] is None:
                        incompatible[1] = witness
out = dict(
    tested_prefix_pairs=tested,
    positive_cells=all_signs,
    first_failures=first_fail,
    both_fail_count=len(bad),
    both_fail_examples=bad[:3],
    incompatible=incompatible,
    profiles=profiles,
)
(HERE / 'prefix_completion_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps({k: v for k, v in out.items() if k != 'profiles'}, indent=2))
