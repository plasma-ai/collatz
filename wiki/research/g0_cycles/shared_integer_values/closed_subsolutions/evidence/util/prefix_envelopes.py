"""Greatest closed subsolutions with exact finite itinerary at every phase."""
from .common import ASSETS, OUTPUT, require
import json
from collections import Counter
from pathlib import Path
from .floor_cycles import source
HERE = Path(__file__).resolve().parent

def upper(e):
    q, n = (1, 0)
    for v in e:
        n = 3 * n + q
        q <<= v
    d = q - 3 ** len(e)
    first = n
    z = []
    for v in e:
        z.append(n // d)
        n = 3 * n + d >> v
    require(n == first, 'failed exact check: n == first')
    return z

def constraints(e, b):
    residues = []
    mods = []
    k = len(e)
    for i in range(k):
        p = 1
        q = 1
        n = 0
        for j in range(b):
            n = 3 * n + q
            p *= 3
            q <<= e[(i + j) % k]
        m = 2 * q
        residues.append((q - n) * pow(p, -1, m) % m)
        mods.append(m)
    return (residues, mods)

def envelope(e, b, top=None):
    a, m = constraints(e, b)
    k = len(e)
    if top is None:
        top = upper(e)
    z = [v - (v - a[i]) % m[i] for i, v in enumerate(top)]
    if min(z) < 3:
        return (dict(empty=True, sweeps=0), None)
    for sweep in range(100000):
        change = False
        for i, v in enumerate(e):
            j = (i + 1) % k
            t = 3 * z[i] + 1 >> v
            t -= (t - a[j]) % m[j]
            if t < z[j]:
                z[j] = t
                change = True
            if t < 3:
                return (dict(empty=True, sweeps=sweep + 1), None)
        if not change:
            require(all(((z[i] - a[i]) % m[i] == 0 for i in range(k))), 'failed exact check: all(((z[i] - a[i]) % m[i] == 0 for i in range(k)))')
            loss = [3 * z[i] + 1 - (z[(i + 1) % k] << v) for i, v in enumerate(e)]
            require(min(loss) >= 0, 'failed exact check: min(loss) >= 0')
            require(all((loss[i] % m[i] == 0 for i in range(k))), 'failed exact check: all((loss[i] % m[i] == 0 for i in range(k)))')
            return (dict(empty=False, sweeps=sweep + 1, min=min(z), max=max(z), nonzero_losses=sum((r > 0 for r in loss))), z)
    raise RuntimeError('explicit sweep cap; no conclusion')

def main():
    rows = json.loads((OUTPUT / 'paradox.json').read_text())
    counts = Counter()
    first = []
    depth4 = None
    for row in rows:
        e = row['e']
        top = upper(e)
        first_b = None
        for b in range(1, 11):
            ans, z = envelope(e, b, top)
            if b == 4 and (not ans['empty']) and (depth4 is None):
                loss = [3 * z[i] + 1 - (z[(i + 1) % len(z)] << v) for i, v in enumerate(e)]
                depth4 = dict(seed=row['n'], K=len(e), E=sum(e), e=e, z=z, loss=loss, depth4=ans)
            if ans['empty']:
                first_b = b
                break
        counts[str(first_b)] += 1
        if len(first) < 8:
            first.append(dict(seed=row['n'], K=len(e), first_empty_depth=first_b))
    print('PARADOX REPAIR', dict(counts), first, flush=True)
    require(depth4 is not None, 'failed exact check: depth4 is not None')
    fixture = json.loads((ASSETS / 'depth4_countermodel.json').read_text())
    require(all(depth4[key] == value for key, value in fixture.items()),
            'fresh reconstruction of the retained depth-four witness')
    require(dict(counts) == {'2':16, '3':53, '4':55, '5':24}, 'complete 148-segment prefix test')
    depth4['depth5'] = envelope(depth4['e'], 5)[0]
    require(depth4['depth5']['empty'], 'depth five removes the depth-four countermodel')
    (OUTPUT / 'depth4_countermodel.json').write_text(json.dumps(depth4, indent=2) + '\n')
    k, E = (47468, 75235)
    r = [int(i in {1, 5, 6, 11}) for i in range(k)]
    e = [(E * (i + 1) + k - 1) // k - (E * i + k - 1) // k + r[(i + 1) % k] - r[i] for i in range(k)]
    top = upper(e)
    critical = {}
    for b in (5, 8, 16, 24):
        critical[str(b)], _ = envelope(e, b, top)
        require(critical[str(b)] == {'empty':True, 'sweeps':{5:189,8:7,16:1,24:0}[b]},
                'critical prefix envelope stopping sweep')
        print('CRITICAL PREFIX', b, critical[str(b)], flush=True)
    result = dict(first_empty_depths=dict(counts), examples=first, critical=critical)
    (OUTPUT / 'prefix_envelope.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
