"""Return checkpoints, relative homology, and actual binary-height endpoints."""
from io_paths import ASSETS, OUT, require
import itertools
import json
from collections import Counter
from math import lcm
from pathlib import Path
from arithmetic import applyL, solveL, stab, rev_stab
from binary_prefix import H, cubes, differential, lift, extend

def relative_boundary(cell, A):
    return Counter({f: c for f, c in differential(cell).items() if f[1] or f[0] not in A})

def rank2(columns):
    basis = {}
    for v in columns:
        while v:
            p = v.bit_length() - 1
            if p in basis:
                v ^= basis[p]
            else:
                basis[p] = v
                break
    return len(basis)

def betti2(cs, A):
    dim = max((len(c[1]) for c in cs))
    basis = [sorted((c for c in cs if len(c[1]) == j and (j or c[0] not in A))) for j in range(dim + 1)]
    ranks = [0]
    for j in range(1, dim + 1):
        idx = {c: i for i, c in enumerate(basis[j - 1])}
        cols = []
        for c in basis[j]:
            v = 0
            for f, k in relative_boundary(c, A).items():
                if k % 2:
                    v ^= 1 << idx[f]
            cols.append(v)
        ranks.append(rank2(cols))
    ranks.append(0)
    return [len(basis[j]) - ranks[j] - ranks[j + 1] for j in range(dim + 1)]
fixtures = [('terminal', (4,), 3), ('rational19', (8, 2, 2), 3), ('rational5', (8, 2), 3), ('plus5_13', (32, 2, 2), 5), ('plus5_17', (8, 2, 8), 5), ('threshold10', (10, 2, 2, 2, 2, 4, 4, 2, 4), 3)]
rows = []
for name, Q, m in fixtures:
    r = len(Q)
    b = tuple((q - 1 for q in Q))
    x = solveL(Q, m, (1,) * r)
    d = lcm(*(v.denominator for v in x))
    v = tuple((int(d * z) for z in x))
    require(applyL(Q, m, v) == (d,) * r, 'applyL(Q, m, v) == (d,) * r')
    complexes = {}
    checkpoints = {}
    ranks = []
    chain_checks = 0
    if name != 'threshold10':
        for k in range(d + 2):
            source = tuple((bi + k for bi in b))
            cs, f, u = cubes(source, Q, m)
            A = {tuple((j * z for z in v)) for j in range(k // d + 1)}
            require(all(((a, ()) in cs for a in A)), 'all(((a, ()) in cs for a in A))')
            complexes[k] = cs
            checkpoints[k] = A
            betti = betti2(cs, A)
            require(betti == [0, k // d] + [0] * (len(betti) - 2) if len(betti) > 1 else betti == [0], 'betti == [0, k // d] + [0] * (len(betti) - 2) if len(betti) > 1 else betti == [0]')
            ranks.append(dict(k=k, cells=len(cs), checkpoints=len(A), betti_mod2=betti))
        for k in range(d + 1):
            src, dst = (complexes[k], complexes[k + 1])
            A, B = (checkpoints[k], checkpoints[k + 1])
            require(src <= dst and A <= B, 'src <= dst and A <= B')

            def incl(c):
                return Counter() if not c[1] and c[0] in B else Counter({c: 1})
            for c in src:
                if not c[1] and c[0] in A:
                    continue
                require(extend(incl(c), lambda z: relative_boundary(z, B)) == extend(relative_boundary(c, A), incl), 'extend(incl(c), lambda z: relative_boundary(z, B)) == extend(relative_boundary(c, A), incl)')
                chain_checks += 1
        for k in (0, 1):
            src, dst = (complexes[k], complexes[k + d])
            A, B = (checkpoints[k], checkpoints[k + d])

            def trans(c):
                u, I = c
                t = tuple((a + z for a, z in zip(u, v)))
                require((t, I) in dst, '(t, I) in dst')
                return Counter() if not I and t in B else Counter({(t, I): 1})
            for c in src:
                if not c[1] and c[0] in A:
                    continue
                require(extend(trans(c), lambda z: relative_boundary(z, B)) == extend(relative_boundary(c, A), trans), 'extend(trans(c), lambda z: relative_boundary(z, B)) == extend(relative_boundary(c, A), trans)')
                chain_checks += 1
    s = tuple((bi + d for bi in b))
    levels = []
    event_checks = 0
    for n in range(max(v).bit_length() + 1):
        f, u = stab(s, Q, m)
        require(f == b and u == tuple((z >> n for z in v)), 'f == b and u == tuple((z >> n for z in v))')
        target = H(s, Q, m)
        tf, tu = stab(target, Q, m)
        require(tf == b and tu == tuple((z // 2 for z in u)), 'tf == b and tu == tuple((z // 2 for z in u))')
        current = list(s)
        a = [0] * r
        image = list(target)
        w = [0] * r
        while tuple(a) != u:
            i = next((i for i in range(r) if current[i] >= Q[i]))
            if (a[i] + s[(i + 1) % r] % 2) % 2:
                require(image[i] >= Q[i], 'image[i] >= Q[i]')
                image[i] -= Q[i]
                image[(i + 1) % r] += m
                w[i] += 1
            current[i] -= Q[i]
            current[(i + 1) % r] += m
            a[i] += 1
            require(tuple(image) == H(tuple(current), Q, m), 'tuple(image) == H(tuple(current), Q, m)')
            event_checks += 1
        require(tuple(w) == tu, 'tuple(w) == tu')
        levels.append(dict(level=n, odometer=u, relative_H1=int(any(u)), map_H1=int(any(tu))))
        s = target
    unit_final, unit_u = stab(Q, Q, m)
    out = dict(name=name, return_input=d, return_odometer=v, unit_final=unit_final, unit_is_return=unit_final == b, ranks=ranks, chain_checks=chain_checks, levels=levels, event_checks=event_checks)
    rows.append(out)
    print(json.dumps({k: z for k, z in out.items() if k != 'levels'}), flush=True)
for name, Q in [('minus3_5', (4, 2)), ('minus3_17', (16, 2, 2, 2, 4, 2, 2))]:
    r = len(Q)
    u = tuple((int(-v) for v in solveL(Q, 3, (1,) * r)))
    source = (3,) * r
    levels = []
    for n in range(max(u).bit_length() + 1):
        f, v = rev_stab(source, Q, 3)
        require(f == (2,) * r and v == tuple((z >> n for z in u)), 'f == (2,) * r and v == tuple((z >> n for z in u))')
        target = H(source, Q, 3)
        tf, w = rev_stab(target, Q, 3)
        require(tf == (2,) * r and w == tuple((z // 2 for z in v)), 'tf == (2,) * r and w == tuple((z // 2 for z in v))')
        levels.append(dict(level=n, relative_H1=int(any(v)), map_H1=int(any(w))))
        source = target
    rows.append(dict(name=name, return_input=1, return_odometer=u, levels=levels))
(OUT / 'relative_pairs.json').write_text(json.dumps(rows, indent=2))
