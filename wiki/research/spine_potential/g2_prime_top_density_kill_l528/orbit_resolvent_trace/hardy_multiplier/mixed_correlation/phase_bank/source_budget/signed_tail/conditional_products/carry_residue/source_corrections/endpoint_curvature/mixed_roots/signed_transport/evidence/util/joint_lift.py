"""Exact first tests of the parity-graded T^3 lift (joint endpoint construction).

sigma(x) = v^(x/2) for even x, phi*w^((x-1)/2) for odd x, as exponent triples (ev, ew, ephi).
Curve gamma=(A,B,C): v=u^A, w=u^B, phi=u^C. gamma0=(2,2,1) identity, gamma_(a,c)=(1,a,(a+c)/2).
"""
from collections import Counter
from fractions import Fraction as Q

def step(x, a=3, c=1):
    return x // 2 if x % 2 == 0 else (a * x + c) // 2

def orbit(n, L, a=3, c=1):
    o = []
    for _ in range(L):
        o.append(n)
        n = step(n, a, c)
    return o

def sig(x):
    return (x // 2, 0, 0) if x % 2 == 0 else (0, (x - 1) // 2, 1)

def restrict(m, g):
    return m[0] * g[0] + m[1] * g[1] + m[2] * g[2]

def sub(m1, m2):
    return tuple((p - q for p, q in zip(m1, m2)))

def v2(x):
    return (x & -x).bit_length() - 1

def norm(c):
    return sum((v * v for v in c.values()))

def lifted_corr(xs, N, l):
    return Counter((sub(sig(xs[t + l]), sig(xs[t])) for t in range(N - l)))

def diag(xs, N, l):
    return Counter((xs[t + l] - xs[t] for t in range(N - l)))

def lifted_energy_bound(xs, p):
    N = len(xs)
    coef = Counter()
    for t in range(N):
        coef[t, sig(xs[t])] += 1
    for t in range(N):
        coef[t + p, sig(xs[t])] -= 1
    F = sum((v * v for v in coef.values()))
    Dn = Counter()
    for t in range(N):
        Dn[t] += 1
        Dn[t + p] -= 1
    return 2 + F + sum((v * v for v in Dn.values()))

def reset_scalar_defect(xs, M, p, graded):
    d = Counter()
    for t, x in enumerate(xs):
        d[t + p + 1, step(x + M)] -= 1
        if graded:
            outshift = M // 2 if x % 2 == 0 else 3 * M // 2
        else:
            outshift = M // 2
        d[t + p + 1, step(x) + outshift] += 1
    return {k: v for k, v in d.items() if v}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def collect():
    G0 = (2, 2, 1)
    GT = {(3, 1): (1, 3, 2), (3, -1): (1, 3, 1), (5, 1): (1, 5, 3)}
    out = {}
    for (a, c), g in GT.items():
        require(all((restrict(sig(x), G0) == x for x in range(1, 5000))), 'lift identity: all((restrict(sig(x), G0) == x for x in range(1, 5000)))')
        require(all((restrict(sig(x), g) == step(x, a, c) for x in range(1, 5000))), 'lift identity: all((restrict(sig(x), g) == step(x, a, c) for x in range(1, 5000)))')
    out['T0'] = 'sigma∘gamma0=id and sigma∘gamma_(a,c)=T_(a,c) on 1..4999 for (3,1),(3,-1),(5,1)'
    xs = orbit(19, 12)
    rows = {}
    for t in (0, 5):
        x, y = (xs[t], xs[t + 3])
        m = sub(sig(y), sig(x))
        rows[t] = dict(pair=(x, y), parity=(x % 2, y % 2), lifted=m, on_gamma0=restrict(m, G0), on_T31=restrict(m, GT[3, 1]), on_T3m1=restrict(m, GT[3, -1]), on_T51=restrict(m, GT[5, 1]), native_reset_disp=step(y) - step(x))
    require(rows[0]['lifted'] != rows[5]['lifted'] and rows[0]['on_gamma0'] == rows[5]['on_gamma0'] == 3, "lift identity: rows[0]['lifted'] != rows[5]['lifted'] and rows[0]['on_gamma0'] == rows[5]['on_gamma0'] == 3")
    require((rows[0]['on_T31'], rows[5]['on_T31']) == (-18, -16) == (rows[0]['native_reset_disp'], rows[5]['native_reset_disp']), "lift identity: (rows[0]['on_T31'], rows[5]['on_T31']) == (-18, -16) == (rows[0]['native_reset_disp'], rows[5]['native_reset_disp'])")
    require(v2(19 + 1) == 2, 'lift identity: v2(19 + 1) == 2')
    N = 10
    K = Counter(((xs[t], xs[t + 3]) for t in range(N - 3)))
    R = Counter(((step(x), step(y)) for (x, y), v in K.items() for _ in range(v)))
    target = Counter(((xs[t], xs[t + 3]) for t in range(N + 1 - 3)))
    xs11 = orbit(19, N + 1)
    target = Counter(((xs11[t], xs11[t + 3]) for t in range(N + 1 - 3)))
    require(R + Counter({(19, xs11[3]): 1}) == target, 'lift identity: R + Counter({(19, xs11[3]): 1}) == target')
    out['T1'] = dict(rows=rows, head=(19, xs11[3]))
    T2 = {}
    for n, N, l in [(37, 15, 2), (10075, 54, 24), (19, 10, 3), (61570880603, 42, 7)]:
        xs = orbit(n, N + 2)
        require(len(set(xs[:N + 1])) == N + 1, 'lift identity: len(set(xs[:N + 1])) == N + 1')
        K = Counter(((xs[t], xs[t + l]) for t in range(N - l)))
        R = Counter(((step(x), step(y)) for x, y in K.elements()))
        sh = xs[1:]
        T2[n] = dict(N=N, l=l, pair=norm(K), pair_reset=norm(R), lifted_old=norm(lifted_corr(xs, N, l)), lifted_shift=norm(lifted_corr(sh, N, l)), diag_old=norm(diag(xs, N, l)), diag_reset=norm(diag(sh, N, l)), diag_new_with_head=norm(diag(xs, N + 1, l)), mixed_pairs=sum((1 for t in range(N - l) if (xs[t] - xs[t + l]) % 2)), lifted_restrict_ok=all((sum((v for m, v in lifted_corr(xs, N, l).items() if restrict(m, G0) == d)) == cnt for d, cnt in diag(xs, N, l).items())), lifted_reset_ok=all((sum((v for m, v in lifted_corr(xs, N, l).items() if restrict(m, GT[3, 1]) == d)) == cnt for d, cnt in diag(sh, N, l).items())))
        require(T2[n]['pair'] == T2[n]['pair_reset'] and T2[n]['lifted_restrict_ok'] and T2[n]['lifted_reset_ok'], "lift identity: T2[n]['pair'] == T2[n]['pair_reset'] and T2[n]['lifted_restrict_ok'] and T2[n]['lifted_reset_ok']")
    require((T2[37]['diag_old'], T2[37]['diag_reset'], T2[37]['diag_new_with_head']) == (17, 21, 22), "lift identity: (T2[37]['diag_old'], T2[37]['diag_reset'], T2[37]['diag_new_with_head']) == (17, 21, 22)")
    require((T2[10075]['diag_old'], T2[10075]['diag_reset'], T2[10075]['diag_new_with_head']) == (32, 30, 33), "lift identity: (T2[10075]['diag_old'], T2[10075]['diag_reset'], T2[10075]['diag_new_with_head']) == (32, 30, 33)")
    out['T2'] = T2
    T3 = {}
    for n, a, c, p, bd in [(1, 3, 1, 2, 10), (5, 3, -1, 3, 14)]:
        vals = [lifted_energy_bound(orbit(n, N, a, c), p) for N in [1, 2, 3, 4, 6, 14, 32, 64, 128]]
        require(max(vals) <= bd, 'lift identity: max(vals) <= bd')
        T3[n, a, c] = max(vals)
    out['T3'] = {str(k): v for k, v in T3.items()}
    xs = orbit(27, 7)
    M = 32
    p = 2
    T4 = {}
    for N in (4, 6):
        ds = reset_scalar_defect(xs[:N], M, p, False)
        dg = reset_scalar_defect(xs[:N], M, p, True)
        T4[N] = dict(scalar_defect=sorted(ds.items()), graded_defect=sorted(dg.items()), odd_rows=sum((x % 2 for x in xs[:N])))
        require(dg == {} and sum((v * v for v in ds.values())) == 2 * sum((x % 2 for x in xs[:N])), 'lift identity: dg == {} and sum((v * v for v in ds.values())) == 2 * sum((x % 2 for x in xs[:N]))')
    require(((7, 87), 1) in T4[6]['scalar_defect'] and ((7, 119), -1) in T4[6]['scalar_defect'], "lift identity: ((7, 87), 1) in T4[6]['scalar_defect'] and ((7, 119), -1) in T4[6]['scalar_defect']")
    out['T4'] = T4
    return out
