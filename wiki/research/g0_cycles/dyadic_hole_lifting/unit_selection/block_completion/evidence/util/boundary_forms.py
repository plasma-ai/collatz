"""Terminal-cluster and exact real anti-concentration first tests."""
from checks import require, SPARSE_WORD, load
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd
from pathlib import Path
import json
import random
from local_forms import controls, fl2, norm, source, val
from block_forms import DIRS, block_word, canon, primitive

def terminal():
    result = dict(sources=0, canonical=0, bounded=0, zero_vectors=0, root_zero=0, nonzero_root=0, bound_used=0, root_valuation_max=0, all_norm_strict=0, root_witnesses=[])
    for seed in range(8):
        rng = random.Random(3100 + seed)
        M = 152
        K = 306
        E = 485
        w = load('terminal_' + str(seed))
        xs = source(w)
        d = xs[0].denominator
        require(all((x.denominator == d for x in xs)), 'all((x.denominator == d for x in xs))')
        ns = [x.numerator for x in xs]
        hs = [fl2(x) for x in xs]
        labels = list(range(K - 6, K))
        ell = 5
        drop = w[-1]
        Y = xs[-1]
        require((3 * Y + 1) / (1 << drop) == xs[0], '(3 * Y + 1) / (1 << drop) == xs[0]')
        require(val(xs[0], 2) == val(xs[0], 3) == 0, 'val(xs[0], 2) == val(xs[0], 3) == 0')
        result['sources'] += 1
        aa, bb = (F(1), F(0))
        maps = {}
        for i in range(K - 1, K - 7, -1):
            maps[i] = (aa, bb)
            if i > K - 6:
                aa, bb = ((1 << w[i - 1]) * aa / 3, ((1 << w[i - 1]) * bb - 1) / 3)

        def check(c, kind):
            result[kind] += 1
            if not c:
                result['zero_vectors'] += 1
                return
            A = sum((c[i] * maps[i][0] for i in c))
            B = sum((c[i] * maps[i][1] for i in c))
            a = A * 3 ** ell
            b = B * 3 ** ell
            require(a.denominator == b.denominator == 1, 'a.denominator == b.denominator == 1')
            a = int(a)
            b = int(b)
            R = 3 * b - a
            Z = sum((c[i] * xs[i] for i in c))
            require(Z == F(a * (1 << drop) * xs[0] + R, 3 ** (ell + 1)), 'Z == F(a * (1 << drop) * xs[0] + R, 3 ** (ell + 1))')
            cm = max((abs(v) for v in c.values()))
            C = len(c)
            bound = 4 * cm * C * 4 ** ell
            require(abs(R) <= bound, 'abs(R) <= bound')
            if not R:
                result['root_zero'] += 1
                if Z:
                    require(norm(Z) == norm(F(a, 3 ** (ell + 1))) * xs[0] >= xs[0], 'norm(Z) == norm(F(a, 3 ** (ell + 1))) * xs[0] >= xs[0]')
                    if len(result['root_witnesses']) < 5:
                        result['root_witnesses'].append(dict(seed=seed, labels=list(c), coefficients=list(c.values()), kind=kind))
            else:
                result['nonzero_root'] += 1
                r2 = val(R, 2)
                result['root_valuation_max'] = max(result['root_valuation_max'], r2)
                if not a or drop + val(a, 2) > r2:
                    require(val(Z, 2) == r2, 'val(Z, 2) == r2')
                    result['bound_used'] += 1
                if drop > bound.bit_length() - 1:
                    require(val(Z, 2) == r2, 'val(Z, 2) == r2')
            if Z and norm(Z) < 1:
                result['all_norm_strict'] += 1
        triangles = {tri: canon(tri, ns, hs) for tri in combinations(labels, 3)}
        for c in triangles.values():
            check(c, 'canonical')
        for t, s in combinations(labels, 2):
            if hs[t] != hs[s]:
                continue
            for tri, c0 in triangles.items():
                if t not in tri:
                    continue
                for p, q in DIRS:
                    c = {i: q * v for i, v in c0.items()}
                    c[t] = c.get(t, 0) + p
                    c[s] = c.get(s, 0) - p
                    check(primitive(c), 'bounded')
    for w, c, sgn in (((1, 2), (6, -7, 1), -1), ((2, 1), (3, -10, 7), 1)):
        X = F(101, 13)
        xs = [X]
        for a in w:
            xs.append((3 * xs[-1] + 1) / (1 << a))
        require(sum((a * x for a, x in zip(c, xs))) == sgn * (3 * xs[-1] + 1), 'sum((a * x for a, x in zip(c, xs))) == sgn * (3 * xs[-1] + 1)')
    return result

def real_small_ball():
    alpha = F(9, 8)
    stride = 10
    require(alpha ** stride > 3, 'alpha ** stride > 3')
    out = []
    for m in range(1, 9):
        coeffs = [alpha ** (stride * i) for i in range(m)]
        sums = sorted((sum((bit * c for bit, c in zip(bits, coeffs))) for bits in product((0, 1), repeat=m)))
        gap = min((b - a for a, b in zip(sums, sums[1:])), default=F(1))
        require(gap > F(1, 2), 'gap > F(1, 2)')
        out.append(dict(bits=m, distinct=len(sums), minimum_spacing=str(gap), max_interval_atom=f'1/{1 << m}'))
    return out

def norm_gap_green():
    M = 8
    K = 17
    E = 27
    alpha = F(9, 8)
    rho = F(3 ** K, 1 << E)
    words = list(product((0, 1), repeat=M))
    allxs = [source(block_word(M, b, K, E)) for b in words]
    base = allxs[0]
    labels = ((0, 2, 8), (0, 8, 10), (2, 10, 16))
    branches = set()
    out = Counter()
    for bits, xs in zip(words, allxs):
        ns = [x.numerator for x in xs]
        hs = [fl2(x) for x in xs]
        cc = []
        for tri in labels:
            c = canon(tri, ns, hs)
            V = sum((v * xs[i] for i, v in c.items()))
            if not V:
                cc.append(None)
                continue
            scale = F(1 if V > 0 else -1, 1) / (F(2) ** val(V, 2) * F(3) ** val(V, 3))
            cc.append({i: scale * v for i, v in c.items()})
        for u, v in combinations(range(len(cc)), 2):
            if cc[u] is None or cc[v] is None:
                out['zero_member_pairs'] += 1
                continue
            c = cc[u].copy()
            for i, z in cc[v].items():
                c[i] = c.get(i, F(0)) - z
            c = {i: z for i, z in c.items() if z}
            branches.add(tuple(sorted(c.items())))
            z0 = sum((z * base[i] for i, z in c.items()))
            ds = []
            for r in range(M):
                ds.append(sum((z * alpha ** (i // 2 - 1 - r) * (rho if i // 2 <= r else 1) / (4 * (1 - rho)) for i, z in c.items())))
            gap = sum((z * xs[i] for i, z in c.items()))
            require(gap == z0 + sum((b * z for b, z in zip(bits, ds))), 'gap == z0 + sum((b * z for b, z in zip(bits, ds)))')
            out['exact_branch_checks'] += 1
            if all((z == 0 for z in ds)):
                require(gap.denominator == 1 and gap.numerator % 2 == 0, 'gap.denominator == 1 and gap.numerator % 2 == 0')
                require(gap == 0 or abs(gap) >= 2, 'gap == 0 or abs(gap) >= 2')
                out['constant_branches'] += 1
            elif 0 < abs(gap) < 2:
                out['nonconstant_close_gaps'] += 1
    out['distinct_normalized_linear_forms'] = len(branches)
    return dict(out)
