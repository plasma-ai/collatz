"""First tests of three finite first-visit potentials; floats only select witnesses."""
import json
import math
from pathlib import Path
from checks import require
BASE = Path(__file__).resolve().parents[1] / 'output'
BASE.mkdir(exist_ok=True)
B, H, CUT = (200001, 32767, 1025)
s = math.log2(3)
log3, log2 = (math.log(3), math.log(2))
values = {name: [0.0] * (H + 1) for name in ('diagonal', 'source_cut', 'killed_cut')}
sources = 0
maxsteps = 0
for start in range(1, B + 1, 2):
    n, k, A, logalpha, alive = (start, 0, 0, 0.0, start >= CUT)
    seen = set()
    while n not in seen:
        seen.add(n)
        if n <= H:
            term = math.exp(s * (logalpha - math.log(n + 1 / 3)))
            if start >= n:
                values['diagonal'][n] += term
            if start >= CUT:
                values['source_cut'][n] += term
            if alive:
                values['killed_cut'][n] += term
        if n == 1:
            break
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        n, k, A = (z >> a, k + 1, A + a)
        logalpha += log3 - a * log2
        alive = alive and n >= CUT
    require(n == 1, (start, n))
    sources += 1
    maxsteps = max(maxsteps, k)
tail = B ** (1 - s) / (2 * (s - 1))
out = dict(B=B, H=H, cut=CUT, floating_tail_diagnostic=tail, all_sources_reach_one=True, sources=sources, maxsteps=maxsteps, variants={})
for name, g in values.items():
    failed = []
    edges = 0
    for n in range(CUT, H + 1, 2):
        if n % 3 == 0:
            continue
        z = 3 * n + 1
        a = (z & -z).bit_length() - 1
        y = z >> a
        if not CUT <= y <= H:
            continue
        edges += 1
        if g[n] > g[y]:
            failed.append(dict(n=n, y=y, a=a, g_n=g[n], g_y=g[y], difference=g[n] - g[y], reversal_margin_after_tail=g[n] - g[y] - tail))
    failed.sort(key=lambda row: -row['difference'])
    out['variants'][name] = dict(edges=edges, reversed_edges=len(failed), strongest_reversals=failed[:12], pair_25_19=[g[25], g[19]])
    print(name, 'edges', edges, 'reversals', len(failed), 'strongest', failed[:3], 'tail', tail, flush=True)
(BASE / 'first_visit_scan.json').write_text(json.dumps(out, indent=2))
