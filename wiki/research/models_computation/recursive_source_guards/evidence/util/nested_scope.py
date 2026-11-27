"""Test whether the expanding adjacent returns remain unpaid by other originals."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from window import first_hit, A0, DA

ROOT = WORK
data = json.loads((ROOT / 'verified.json').read_text())

def step(x):
    if x.denominator % 2 != 1:
        raise RuntimeError('even denominator')
    return (3*x+1)/2 if x.numerator % 2 else x/2

hits = []
for row in data['adjacent_returns']:
    f = row['f']
    y = pow(3, A0+DA*row['j'], 1 << (f+4))
    hit = first_hit(y, f)
    hits.append({'L': row['L'], 'f': f, 'hit': hit})
    print('complete return scope', row['L'], None if hit is None else (hit['t'], hit['d']), flush=True)

profiles = []
for row in data['secondary_shadow_table']:
    if row['delta_e_66'] != 0:
        continue
    d = row['d']
    x, y, e = F(13,35), F(363,35)*F(3)**d-1, d
    for _ in range(326):
        e += (y.numerator % 2) - (x.numerator % 2)
        x,y = step(x),step(y)
    y += F(3)**e*(F(-7)-x)
    x = F(-7)
    for _ in range(300):
        e += (y.numerator % 2) - (x.numerator % 2)
        x,y = step(x),step(y)
    y += F(3)**e*13655
    x += 13655
    for _ in range(13):
        e += (y.numerator % 2) - (x.numerator % 2)
        x,y = step(x),step(y)
    if x != 5:
        raise RuntimeError('return calibration')
    c = y-F(3)**e*x
    profile = {'d': d, 'exponent': e, 'constant': str(c)}
    y += F(3)**e*(F(-7)-x)
    x = F(-7)
    seen = {}
    for t in range(20000):
        if (y,t%3) in seen:
            t0,e0 = seen[(y,t%3)]
            profile.update(entry=t0, period=t-t0, drift=e-e0)
            break
        if x==y:
            profile.update(numerical_meeting=t, defect=e)
            break
        seen[(y,t%3)] = (t,e)
        e += (y.numerator % 2) - (x.numerator % 2)
        x,y = step(x),step(y)
    else:
        raise RuntimeError('unclosed third shadow')
    profiles.append(profile)
    print('third shadow', profile, flush=True)

(ROOT / 'return_scope.json').write_text(json.dumps({'return_full_hits': hits, 'third_shadow_profiles': profiles}, indent=2)+'\n')
