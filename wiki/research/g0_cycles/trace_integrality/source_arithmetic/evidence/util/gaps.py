"""Partial adjacent-gap graph and the complete four-low-phase discharge."""
from fractions import Fraction
from math import gcd
from .common import literal, need

def check(e, b):
    xs = literal(tuple(e), 3, b)
    need(xs is not None, 'actual source rows')
    K = len(e)
    M = max(xs)
    h = [(M//x).bit_length()-1 for x in xs]
    z = [x << r for x, r in zip(xs, h)]
    v = [e[i]+h[i]-h[(i+1) % K] for i in range(K)]
    f = [b*(1 << r) for r in h]
    need(all((1 << v[i])*z[(i+1) % K] == 3*z[i]+f[i]
             for i in range(K)), 'canonical literal rows')
    order = sorted(range(K), key=z.__getitem__)
    rank = {i: r for r, i in enumerate(order)}
    Z = [z[i] for i in order]
    gaps = [Z[i+1]-Z[i] for i in range(K-1)]+[2*Z[0]-Z[-1]]
    need(min(gaps) > 0, 'distinct strict-band integer gaps')
    edges = {}
    q = sum(r > 0 for r in h)
    for r in range(K-1):
        i, j = order[r:r+2]
        if h[i] or h[j] or v[i] != v[j]:
            continue
        a, c = rank[(i+1) % K], rank[(j+1) % K]
        if c != a+1:
            continue
        need((1 << v[i])*gaps[a] == 3*gaps[r], 'homogeneous gap edge')
        edges[r] = a
    need(len(set(edges.values())) == len(edges), 'partial injection')
    missing = K-len(edges)
    need(missing <= 3*q+2, 'quantitative adjacency loss')
    starts = sorted(set(range(K))-set(edges.values()))
    paths = []
    visited = set()
    for start in starts:
        path = [start]
        while path[-1] in edges:
            path.append(edges[path[-1]])
            need(path[-1] not in path[:-1], 'no homogeneous cycle')
        need(not (set(path) & visited), 'disjoint paths')
        visited.update(path)
        paths.append(path)
        power = sum(v[order[r]] for r in path[:-1])
        need(gaps[path[0]] % (1 << power) == 0, 'complete two-adic chain')
        need(gaps[path[-1]] % 3**(len(path)-1) == 0, 'complete three-adic chain')
    need(len(visited) == K, 'every gap in a path')
    longest = max(map(len, paths))-1
    L = (K-1)//(3*q+2)
    need(longest >= L and M >= 3**longest, 'gap-size consequence')
    return dict(b=b, K=K, A=sum(e), q=q, heights=h,
                missing=missing, path_bound=3*q+2, L=L,
                longest=longest, M=M, paths=paths, gaps=gaps)


def convergence_floor(B):
    done = {1}
    largest = 1
    longest = 0
    for start in range(3, B+1, 2):
        x = start
        path = []
        seen = set()
        while x not in done:
            need(x not in seen and len(path) < 10000, 'finite convergence check')
            seen.add(x)
            path.append(x)
            y = 3*x+1
            largest = max(largest, y)
            while y % 2 == 0:
                y //= 2
            x = y
        done.update(path)
        longest = max(longest, len(path))
    return dict(bound=B, tested_odd_starts=(B-1)//2,
                largest_unaccelerated_value=largest, longest_new_path=longest)


def four_low(B):
    q = 4
    s = 3*q+2
    # C_q=3*(3/2)^q, M<C_q*m; EIM gives m<180*K^(143/10).
    cnum, cden = 3**(q+1), 2**q
    n0 = 200
    bound = n0*s
    need(3**(10*(n0-1))*cden**10 > (180*cnum)**10*bound**143,
         'four-low EIM cutoff')
    need(3**10*n0**143 > (n0+1)**143, 'four-low cutoff monotonicity')
    cells = []
    survivors = []
    for K in range(2, bound+1):
        L = (K-1)//s
        upper = (cden*3**(L+1)+cnum)**K
        denominator = (cden*3**L)**K
        Amin = (3**K).bit_length()
        Amax = min(2*K-1, ((upper-1)//denominator).bit_length()-1)
        for A in range(Amin, Amax+1):
            # No coprime restriction: the partial graph did not derive one.
            row = dict(K=K, A=A, L=L, counts_gcd=gcd(K, A))
            cells.append(row)
            if (1 << A)*B**K <= (3*B+1)**K:
                survivors.append(row)
    need(not survivors, 'four-low finite discharge with checked floor')
    return dict(q=q, scope='at most four low phases',
                C=str(Fraction(cnum, cden)), cutoff=bound,
                cells=cells, number_cells=len(cells),
                largest_K=max(row['K'] for row in cells),
                counts_gcds=sorted({row['counts_gcd'] for row in cells}),
                remaining_after_floor=survivors)
