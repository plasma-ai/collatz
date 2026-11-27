"""Phase-aware Cartier lift on literal legal-prefix cubical complexes."""
from io_paths import ASSETS, OUT, require
import itertools
import json
import sys
from collections import Counter
from pathlib import Path
from arithmetic import stab, applyL, solveL
from prefix_region import reachable, script_region

def H(s, Q, m):
    r = len(Q)
    return tuple((s[i] // 2 + (m - 1) // 2 * (1 - s[i] % 2) + Q[i] // 2 * (s[(i + 1) % r] % 2) for i in range(r)))

def hcounts(v, s):
    return tuple(((v[i] + s[(i + 1) % len(s)] % 2) // 2 for i in range(len(s))))

def cubes(source, Q, m):
    final, u = stab(source, Q, m)
    points = reachable(source, Q, m, u)
    require(points == script_region(source, Q, m, u), 'points == script_region(source, Q, m, u)')
    allc = set()
    for v in points:
        c = tuple((a - b for a, b in zip(source, applyL(Q, m, v))))
        enabled = [i for i in range(len(Q)) if v[i] < u[i] and c[i] >= Q[i]]
        for n in range(1 << len(enabled)):
            I = tuple((enabled[j] for j in range(len(enabled)) if n >> j & 1))
            allc.add((v, I))
    chi = sum(((-1) ** len(I) for v, I in allc))
    require(chi == 1, 'chi == 1')
    return (allc, final, u)

def differential(cell):
    v, I = cell
    ans = Counter()
    for j, i in enumerate(I):
        J = I[:j] + I[j + 1:]
        w = list(v)
        w[i] += 1
        ans[tuple(w), J] += (-1) ** j
        ans[v, J] -= (-1) ** j
    return ans

def lift(cell, source):
    v, I = cell
    if any(((v[i] + source[(i + 1) % len(source)] % 2) % 2 == 0 for i in I)):
        return Counter()
    return Counter({(hcounts(v, source), I): 1})

def double(cell):
    v, I = cell
    ans = Counter()
    for bits in itertools.product(range(2), repeat=len(I)):
        w = [2 * z for z in v]
        for i, z in zip(I, bits):
            w[i] += z
        ans[tuple(w), I] += 1
    return ans

def extend(chain, f):
    ans = Counter()
    for cell, n in chain.items():
        for image, coeff in f(cell).items():
            ans[image] += n * coeff
    return Counter({k: v for k, v in ans.items() if v})

def run(name, Q, m, k):
    source = tuple((q - 1 + k for q in Q))
    cells, f, u = cubes(source, Q, m)
    target = H(source, Q, m)
    tcells, tf, tu = cubes(target, Q, m)
    checks = 0
    for cell in cells:
        l = lift(cell, source)
        require(set(l).issubset(tcells), 'set(l).issubset(tcells)')
        require(extend(l, differential) == extend(differential(cell), lambda z: lift(z, source)), 'extend(l, differential) == extend(differential(cell), lambda z: lift(z, source))')
        require(extend(double(cell), differential) == extend(differential(cell), double), 'extend(double(cell), differential) == extend(differential(cell), double)')
        require(extend(double(cell), lambda z: lift(z, tuple((2 * s for s in source)))) == Counter({cell: 1}), 'extend(double(cell), lambda z: lift(z, tuple((2 * s for s in source)))) == Counter({cell: 1})')
        checks += 1
    require(H(tuple((2 * s for s in source)), Q, m) == tuple((s + (m - 1) // 2 for s in source)), 'H(tuple((2 * s for s in source)), Q, m) == tuple((s + (m - 1) // 2 for s in source))')
    require(tuple((a + b for a, b in zip(hcounts(u, source), stab(H(f, Q, m), Q, m)[1]))) == tu, 'tuple((a + b for a, b in zip(hcounts(u, source), stab(H(f, Q, m), Q, m)[1]))) == tu')
    x = solveL(Q, m, (1,) * len(Q))
    levels = []
    if all((v.denominator == 1 for v in x)):
        x = tuple((int(v) for v in x))
        b = tuple((q - 1 for q in Q))
        s = Q
        for n in range(max(x).bit_length() + 1):
            expected = tuple((v // 2 ** n for v in x))
            require(s == tuple((a + d for a, d in zip(b, applyL(Q, m, expected)))), 's == tuple((a + d for a, d in zip(b, applyL(Q, m, expected))))')
            sf, su = stab(s, Q, m)
            require(sf == b and su == expected, 'sf == b and su == expected')
            levels.append(dict(n=n, source=s, odometer=expected, overflow=[i for i in range(len(Q)) if s[i] > Q[i]]))
            s = H(s, Q, m)
    result = dict(name=name, k=k, cells=len(cells), target_cells=len(tcells), checked_chain_cells=checks, source=source, cartier_source=target, unit_added=(m - 1) // 2, levels=levels)
    print(json.dumps(result), flush=True)
    return result
if __name__ == '__main__':
    fs = [('terminal', (4,), 3, 1), ('19/5', (8, 2, 2), 3, 1), ('19/5_clear', (8, 2, 2), 3, 5), ('5/7', (8, 2), 3, 1), ('5/7_clear', (8, 2), 3, 7), ('plus5_13', (32, 2, 2), 5, 1), ('plus5_17', (8, 2, 8), 5, 1)]
    rows = [run(*f) for f in fs]
    Q = (10, 2, 2, 2, 2, 4, 4, 2, 4)
    m = 3
    r = len(Q)
    x = tuple((int(v) for v in solveL(Q, m, (1,) * r)))
    s = Q
    b = tuple((q - 1 for q in Q))
    levels = []
    for n in range(max(x).bit_length() + 1):
        f, u = stab(s, Q, m)
        require(f == b and u == tuple((v // 2 ** n for v in x)), 'f == b and u == tuple((v // 2 ** n for v in x))')
        current = list(s)
        v = [0] * r
        projected = list(H(s, Q, m))
        w = [0] * r
        events = 0
        while tuple(v) != u:
            i = next((i for i in range(r) if current[i] >= Q[i]))
            if (v[i] + s[(i + 1) % r] % 2) % 2:
                require(projected[i] >= Q[i], 'projected[i] >= Q[i]')
                projected[i] -= Q[i]
                projected[(i + 1) % r] += m
                w[i] += 1
            current[i] -= Q[i]
            current[(i + 1) % r] += m
            v[i] += 1
            events += 1
            require(tuple(projected) == H(tuple(current), Q, m), 'tuple(projected) == H(tuple(current), Q, m)')
            require(tuple(w) == hcounts(tuple(v), s), 'tuple(w) == hcounts(tuple(v), s)')
        levels.append(dict(n=n, source=s, odometer=u, events=events, overflow=[i for i in range(r) if s[i] > Q[i]]))
        s = H(s, Q, m)
    rows.append(dict(name='threshold10', levels=levels))
    print(json.dumps(rows[-1]))
    require(int(3 % 2 == 0) - int(2 % 2 == 0) == -1, 'int(3 % 2 == 0) - int(2 % 2 == 0) == -1')
    (OUT / 'binary_prefix.json').write_text(json.dumps(rows, indent=2))
