"""Find first-visit drift failures at all visited heights, with a common source cut."""
from collections import defaultdict
import json
import math
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
B, CUTS = (1000001, (11, 1025))
s = math.log2(3)
log3, log2 = (math.log(3), math.log(2))
values = {(cut, killed): defaultdict(float) for cut in CUTS for killed in (False, True)}
maxsteps, height = (0, 0)
for start in range(11, B + 1, 2):
    n, k, logalpha = (start, 0, 0.0)
    alive = {cut: start >= cut for cut in CUTS}
    seen = set()
    while n not in seen:
        seen.add(n)
        term = math.exp(s * (logalpha - math.log(n + 1 / 3)))
        for cut in CUTS:
            if start >= cut:
                values[cut, False][n] += term
            if alive[cut]:
                values[cut, True][n] += term
        if n == 1:
            break
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        n, k = (z >> a, k + 1)
        logalpha += log3 - a * log2
        for cut in CUTS:
            alive[cut] = alive[cut] and n >= cut
    require(n == 1, (start, n))
    maxsteps = max(maxsteps, k)
    height = max(height, max(seen))
tail = B ** (1 - s) / (2 * (s - 1))
out = dict(B=B, cuts=CUTS, floating_tail_diagnostic=tail, all_sources_reach_one=True, maxsteps=maxsteps, whole_height=height, variants=[])
for (cut, killed), g in values.items():
    failed, edges = ([], 0)
    for n in g:
        if n < cut or n % 3 == 0:
            continue
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        y = z >> a
        if y < cut:
            continue
        edges += 1
        gy = g.get(y, 0.0)
        if g[n] > gy:
            failed.append(dict(n=n, y=y, a=a, g_n=g[n], g_y=gy, difference=g[n] - gy, reversal_margin_after_tail=g[n] - gy - tail))
    failed.sort(key=lambda row: -row['difference'])
    out['variants'].append(dict(cut=cut, killed=killed, edges=edges, reversed_edges=len(failed), strongest_reversals=failed[:20]))
    print('cut', cut, 'killed', killed, 'edges', edges, 'reversals', len(failed), 'strongest', failed[:3], 'tail', tail, flush=True)
(BASE / 'first_visit_wide.json').write_text(json.dumps(out, indent=2))
