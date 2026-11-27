"""Complete full-modulus mixed-forcing check for one to three low phases."""
from collections import Counter
from itertools import combinations, product
from math import gcd
from .common import carry, literal, need

def geometry(e, xs, multiplier, b):
    K = len(e)
    M = max(xs)
    rs = [(M//x).bit_length()-1 for x in xs]
    zs = [x << r for x, r in zip(xs, rs)]
    fs = [b << r for r in rs]
    vs = [e[i]+rs[i]-rs[(i+1) % K] for i in range(K)]
    need(all(v >= 1 for v in vs), 'positive canonical exponents')
    need(all((1 << vs[i])*zs[(i+1) % K] == multiplier*zs[i]+fs[i]
             for i in range(K)), 'literal projected rows')
    need(2*min(zs) > max(zs), 'strict projected band')
    need(len(set(zs)) == K, 'distinct odd parts imply distinct lifts')
    order = sorted(range(K), key=zs.__getitem__)
    ranks = {i: r for r, i in enumerate(order)}
    perm = [ranks[(i+1) % K] for i in order]
    Z = [zs[i] for i in order]
    f = [fs[i] for i in order]
    v = [vs[i] for i in order]
    t = sum(e)-K
    rotation = set(v) <= {1, 2} and all(perm[r] == (r+t) % K for r in range(K))
    result = dict(multiplier=multiplier, b=b, K=K, A=sum(e),
                  q=sum(r > 0 for r in rs), max_height=max(rs),
                  rank_rotation=rotation, rank_exponents=v,
                  rank_permutation=perm)
    if multiplier != 3 or not rotation:
        return result
    gaps = [Z[i+1]-Z[i] for i in range(K-1)]+[2*Z[0]-Z[-1]]
    c = [f[i+1]-f[i] for i in range(K-1)]+[2*f[0]-f[-1]]
    need(all((1 << v[r])*gaps[(r+t) % K] == 3*gaps[r]+c[r]
             for r in range(K)), 'all gap rows')
    need(0 < min(gaps) <= max(gaps) <= M, 'integer gap bounds')
    support = sum(x != 0 for x in c)
    need(support <= 2*result['q']+1, 'support bound')
    L = (K-1)//(2*result['q']+1)
    need(max(gaps) >= 3**L, 'integer zero-forcing chain')
    result.update(gaps=gaps, gap_forcing=c, support=support, L=L,
                  M=M, largest_gap=max(gaps))
    return result


def finite(q):
    C = 2*q+2
    s = 2*q+1
    bound = 100*s
    need(3**990 > (180*C)**10 * bound**143, 'EIM base cutoff')
    need(3**10 * 100**143 > 101**143, 'cutoff monotonicity')
    stats = Counter()
    cells = []
    hits = []
    for K in range(q+1, bound+1):
        L = (K-1)//s
        upper = (3**(L+1)+C)**K
        denominator = 3**(L*K)
        Amin = (3**K).bit_length()
        Amax = min(2*K-1, ((upper-1)//denominator).bit_length()-1)
        stats['tested_K'] += 1
        for A in range(Amin, Amax+1):
            if gcd(K, A) != 1:
                continue
            need((1 << A)*denominator < upper, 'exact cell bound')
            D = (1 << A)-3**K
            t = A-K
            v = [1+((i*t) % K >= K-t) for i in range(K)]
            R = carry(v, 3)
            weights = []
            w = 3**(K-1)
            for e in v:
                weights.append(w)
                w = (w << e)//3
            need(sum(weights) == R, 'weights sum')
            # Reducing modulo the full D retains all prime powers at once.
            residues = [w % D for w in weights]
            cell = dict(K=K, A=A, L=L)
            cells.append(cell)
            stats['cells'] += 1
            for indices in combinations(range(K), q):
                for heights in product((1, 2), repeat=q):
                    stats['forcing_patterns'] += 1
                    n = R+sum(((1 << h)-1)*residues[j]
                              for j, h in zip(indices, heights))
                    if n % D:
                        continue
                    stats['modular_hits'] += 1
                    r = [0]*K
                    for j, h in zip(indices, heights):
                        r[j] = h
                    e = tuple(v[i]-r[i]+r[(i+1) % K] for i in range(K))
                    if min(e) < 1:
                        stats['hits_with_nonpositive_exponent'] += 1
                        if len(hits) < 12:
                            hits.append(dict(K=K, A=A, indices=indices,
                                             heights=heights, e=e,
                                             reason='nonpositive original exponent'))
                        continue
                    xs = literal(e, 3, 1)
                    need(xs is not None, 'full integral ordinary reconstruction')
                    stats['literal_ordinary_hits'] += 1
                    hits.append(dict(K=K, A=A, indices=indices, heights=heights,
                                     e=e, values=xs, geometry=geometry(e, xs, 3, 1)))
    need(stats['literal_ordinary_hits'] == 0, 'candidate restricted exclusion')
    return dict(q=q, C=C, cutoff=bound, stats=stats, cells=cells,
                sample_modular_hits=hits)


def direct_composition(cases):
    counts = Counter()
    for case in cases:
        q = case['q']
        for cell in case['cells']:
            K, A = cell['K'], cell['A']
            t = A-K
            v = [1+((i*t) % K >= K-t) for i in range(K)]
            weights = [(1 << sum(v[:i]))*3**(K-1-i) for i in range(K)]
            R = sum(weights)
            D = (1 << A)-3**K
            for indices in combinations(range(K), q):
                for heights in product((1, 2), repeat=q):
                    counts['patterns'] += 1
                    r = [0]*K
                    for i, h in zip(indices, heights):
                        r[i] = h
                    e = [v[i]-r[i]+r[(i+1) % K] for i in range(K)]
                    if min(e) < 1:
                        continue
                    counts['positive_original_words'] += 1
                    # Compose the original maps by updating their affine numerator.
                    C = 0
                    S = 0
                    for a in e:
                        C = 3*C+(1 << S)
                        S += a
                    need(S == A, 'original exponent total')
                    N = R+sum(((1 << h)-1)*weights[i] for i, h in zip(indices, heights))
                    need(C*(1 << r[0]) == N, 'original composition equals mixed carry')
                    need(C % D != 0, 'original carry fails complete determinant')
                    counts['direct_nonintegral_original_carries'] += 1
        print('q', q, dict(counts), flush=True)
    return dict(counts)
