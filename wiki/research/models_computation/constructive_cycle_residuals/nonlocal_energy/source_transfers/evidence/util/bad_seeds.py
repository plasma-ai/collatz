"""Whole-source repair of the (17,27) common-center obstruction.

Finite height + native integer transitions decide a lookahead horizon on the
complete same-type alphabet without enumerating all of its block words.
"""
from source_core import require
from pathlib import Path
output_stem = Path(__file__).resolve().parents[1] / 'output' / Path(__file__).stem
output_stem.parent.mkdir(parents=True, exist_ok=True)
from source_core import *
from pathlib import Path
import json
out = []
data = []

def say(*args):
    s = ' '.join(map(str, args))
    print(s, flush=True)
    out.append(s)
for k in (12, 17):
    a = (3 ** k).bit_length()
    T = 2 ** a
    Q = 3 ** k
    D = T - Q
    largest = block((a - k + 1,) + (1,) * (k - 1))
    smallest = block((1,) * (k - 1) + (a - k + 1,))
    pmax = largest.fixed
    t = F(0)
    ceiling = pmax.numerator // pmax.denominator
    bad = []
    fixed = []
    for n in range(1, ceiling + 1, 2):
        w, xs = orbit(n, k)
        if sum(w) != a:
            continue
        y = xs[-1]
        if y == n:
            fixed.append((n, w))
        if y != n and (n - t) ** 2 - (y - t) ** 2 <= 0:
            bad.append((n, y, w))
    maxrun = 0
    survivors = []
    runs = []
    for n, y, w in bad:
        x = n
        run = 0
        seen = set()
        states = []
        words = []
        while x not in seen:
            seen.add(x)
            states.append(x)
            v, ys = orbit(x, k)
            if sum(v) != a:
                break
            run += 1
            words.append(v)
            x = ys[-1]
            require(0 < x <= pmax, 'positive invariant hull')
        else:
            survivors.append(dict(n=n, states=states, words=words))
        maxrun = max(maxrun, run)
        runs.append(dict(n=n, end=y, run=run, states=states, words=words))
    say('type', k, a, 'pmin', smallest.fixed, 'pmax', pmax, 'positive seeds scanned', (ceiling + 1) // 2, 'bad rise seeds', len(bad), 'max allowed consecutive blocks', maxrun, 'persistent integer cycles', len(survivors), 'fixed ordinary seeds', len(fixed))
    require(not survivors, 'ordinary periodic counterexample')
    require(not fixed, 'ordinary fixed-point counterexample')
    say('longest examples', [r for r in runs if r['run'] == maxrun][:3])
    data.append(dict(k=k, a=a, pmin=str(smallest.fixed), pmax=str(pmax), t=str(t), positive_scan_ceiling=ceiling, maxrun=maxrun, bad=runs, survivors=survivors, fixed=fixed))
output_stem.with_suffix('.out.txt').write_text('\n'.join(out) + '\n')
output_stem.with_suffix('.json').write_text(json.dumps(data, indent=2) + '\n')
