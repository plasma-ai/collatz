"""Check the genuine-input guard and identify simple deflated factors."""

import json, sys
from pathlib import Path
from math import gcd

sys.path.insert(0, sys.argv[1])
from util.checks import require
from util.relations import history, v2
from branch_balance import run

h = history(4092)
ts = [0, 1, 3, 4]
ds = [v2(x) for x in h[0]]
pd = [all(3 * ds[s] - 2 * (s - t) <= 3 * ds[t] for s in range(t, len(ds))) for t in ts]
r = run(dict(seed=4092, cuts=ts, first_split=1))
r['globally_pd'] = pd
r['converges'] = h[0][-1] in (2, 3)
require(
    all(pd) and r['converges'] and (r['initial_multiplier'] == 0),
    "genuine_controls: all(pd) and r['converges'] and (r['initial_multiplier'] == 0)",
)
print('Zero-mass formal control', r)
rr = json.loads(Path(sys.argv[2]).read_text())
factors = []
for row in rr:
    h = history(row['seed'])
    for case in row['rows']:
        if case.get('identically_zero') or not case['removed_source_multiplicity']:
            continue
        for f in case['factors']:
            if len(f['coefficients']) != 2:
                continue
            cc = f['coefficients']
            matches = []
            for t in range(len(h[2])):
                for u in range(-3, 4):
                    for v in range(-3, 4):
                        if not u or gcd(u, v) != 1:
                            continue
                        A = h[2][t] * u
                        B = h[3][t] * u + (1 << t) * v
                        g = gcd(A, B)
                        if [A // g, B // g] in [cc, [-x for x in cc]]:
                            matches.append([t, u, v])
            factors.append(
                dict(
                    seed=row['seed'],
                    cuts=row['cuts'],
                    shifts=case['shifts'],
                    coefficients=cc,
                    small_local_matches=matches[:12],
                )
            )
print('Deflated local matches', factors)
Path(sys.argv[3]).write_text(
    json.dumps(dict(formal_balanced=r, deflated_factors=factors), indent=2)
)
