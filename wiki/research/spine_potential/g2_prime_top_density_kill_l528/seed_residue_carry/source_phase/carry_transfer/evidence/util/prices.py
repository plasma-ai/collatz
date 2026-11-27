"""Full original-price tests at selected complete positive ternary histories.
Any ancestor beating original P at endpoint z has m<z/P. Enumerating all
such odd sources to their first repeat, checking cycle price<1, covers
all inverse lengths for these finite endpoints. No infinite claim follows.
"""
from util.checks import require
from fractions import Fraction as F

def trajectory(n):
    xs = []
    ps = []
    seen = {}
    x = n
    p = F(1)
    while x not in seen:
        require(len(xs) < 5000, 'incomplete actual source')
        seen[x] = len(xs)
        xs.append(x)
        ps.append(p)
        p *= F(3 if x % 2 else 1, 2)
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    require(p / ps[seen[x]] < 1, 'repeated cycles cannot improve price')
    return (xs, ps)

def run():
    ns = [1, 3, 27, 39, 1275]
    originals = {}
    targets = set()
    H = 1
    for n in ns:
        xs, ps = trajectory(n)
        rows = []
        for t, (z, p) in enumerate(zip(xs, ps)):
            if p < 1:
                break
            cutoff = int(F(z, p))
            H = max(H, cutoff)
            targets.add(z)
            depth = lambda x: (x + 1 & -(x + 1)).bit_length() - 1
            d = depth(z)
            repeat = (3 * xs[-1] + 1) // 2 if xs[-1] % 2 else xs[-1] // 2
            future = xs[t:] + xs[xs.index(repeat):]
            pd = 3 * d == max((3 * depth(w) - 2 * k for k, w in enumerate(future)))
            rows.append({'t': t, 'z': z, 'P': p, 'cutoff': cutoff, 'pd': pd, 'depth': d, 'arrival': None if t == 0 else 'odd' if xs[t - 1] % 2 else 'even', 'fresh_odd': t > 0 and xs[t - 1] % 2 == 0 and (z % 3 == 2)})
        originals[n] = rows
    best = {}
    for m in range(1, H + 1, 2):
        xs, ps = trajectory(m)
        for j, (z, q) in enumerate(zip(xs, ps)):
            if z in targets and (z not in best or q > best[z][0]):
                best[z] = (q, m, j)
    out = []
    for n, rows in originals.items():
        result = []
        for row in rows:
            z = row['z']
            q, m, j = best[z]
            p = row.pop('P')
            row.update(P=str(p), best_Q=str(q), best_source=m, best_time=j, gain=str(q / p), improved=q > p)
            if q > p:
                require(m < F(z, p), 'm < F(z, p)')
            result.append(row)
        out.append({'source': n, 'rows': result})
    return {'source_height_cutoff': H, 'sources_checked': (H + 1) // 2, 'cases': out}
