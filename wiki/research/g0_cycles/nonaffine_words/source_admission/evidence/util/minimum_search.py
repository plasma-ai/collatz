"""NI-1 guarded extension, exact minimum bounds and literal replays.

Recompute the entire period <=160 classification for the 60 forcings in
assets/minimum_forcings.json. The input list was selected by an exploratory
search for delayed least periods; no prior classification is a premise.
"""
from pathlib import Path
import subprocess
import sys
import json
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[7]
HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "output"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT/'wiki/research/g0_cycles/nonaffine_words/native_traces/evidence/util'))
from arithmetic import beta, step, conductor, halves, literal, need

cap = 160
ds = json.loads((HERE.parent/'assets/minimum_forcings.json').read_text())
need(len(ds)==60 and sorted(set(ds))==ds and (min(ds),max(ds))==(563,2609)
     and all(d>1 and d%2 and d%3 for d in ds), 'complete declared forcing input domain')
bounds = [beta(k) for k in range(1, cap+1)]
B = max(bounds)
# This is a preflight proof of capacity, in addition to C's runtime check.
need(3*Fraction(3, 2)**cap*(max(ds)*B+max(ds)) < 2**128-1,
     'unsigned 128-bit capacity for every tested state')
print('inputs', ds, 'cap', cap, 'beta_max', B, flush=True)
subprocess.run(['cc', '-O3', str(HERE/'minimum_search.c'), '-o', str(OUT/'minimum_search')], check=True)
out = []
for d in ds:
    raw = subprocess.check_output([str(OUT/'minimum_search'), str(d), str(cap), str(d*B)], text=True)
    rows = raw.splitlines()
    P = int(rows[-1].split()[-1])
    cycles = []
    for row in rows[:-1]:
        dd, n, k, A = map(int, row.split())
        need(dd == d, 'forcing output')
        if k != P:
            continue
        w, x = [], n
        for _ in range(k):
            x, e = step(x, d)
            w.append(e)
        xs = literal(w, d)
        need(x == n == min(xs) and sum(w) == A, 'entire primitive replay')
        cycles.append(dict(word=w, minimum=n, maximum=max(xs), conductor=conductor(w),
                           high=n >= 3*d, plus=any(h['plus'] for h in halves(w))))
    item = dict(d=d, P=P, cycles=cycles)
    out.append(item)
    (OUT/'minimum_search.json').write_text(json.dumps(dict(cap=cap, bound=B, inputs=ds, rows=out), indent=2)+'\n')
    print('completed', len(out), 'd', d, 'P', P, 'cycles', len(cycles),
          'high_plus', sum(c['high'] and c['plus'] for c in cycles), flush=True)
