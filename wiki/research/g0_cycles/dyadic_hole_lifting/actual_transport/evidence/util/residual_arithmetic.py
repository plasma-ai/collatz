"""Exact canonical forms, literal prefixes and complete subset remainders.

These helpers retain primitive divisors, signed actual units and inactive
presentation labels. Every mathematical guard survives optimized Python.
"""
from fractions import Fraction as F
from itertools import combinations
from functools import reduce
from math import gcd, lcm
import gmpy2 as g
from arithmetic import normalized, lg, norm, require

def forms(xs, D, radius):
    out = []
    hs = [lg(x) for x in xs[:radius]]
    for inds in list(combinations(range(radius), 2)) + list(combinations(range(radius), 3)):
        if len(inds) == 2:
            a, b = inds
            raw = {a: 1, b: -1}
            expansion = [(a, F(1)), (b, F(-1))]
            div = 1
        else:
            H = max(hs[i] for i in inds)
            ws = {i: 2 ** (H - hs[i]) for i in inds}
            ii = sorted(inds, key=lambda i: (ws[i] * xs[i], i))
            raw = dict(zip(ii, [ws[ii[1]] - ws[ii[2]], ws[ii[2]] - ws[ii[0]], ws[ii[0]] - ws[ii[1]]]))
            if not any(raw.values()):
                raw = dict(zip(ii, [1, -2, 1]))
                expansion = [(i, F(c)) for i, c in raw.items()]
                div = 1
            elif 0 in raw.values():
                div = reduce(gcd, raw.values())
                raw = {i: c // div for i, c in raw.items() if c}
                div = 1
                expansion = [(i, F(c)) for i, c in raw.items()]
            else:
                div = reduce(gcd, raw.values())
                expansion = []
                for j, i in enumerate(ii):
                    expansion += [(i, F(ws[ii[(j + 1) % 3]])), (i, -F(ws[ii[(j + 2) % 3]]))]
                raw = {i: c // div for i, c in raw.items()}
        nn = normalized(xs, raw, D)
        if nn is not None:
            out.append(dict(labels=inds, coeff=raw, g=div, terms=expansion, value=nn[0], u=nn[1], s=nn[2], t=nn[3]))
    return out


def unit(q):
    n, d = abs(q.numerator), q.denominator
    for p in (2, 3):
        while n % p == 0:
            n //= p
        while d % p == 0:
            d //= p
    return n == d == 1


def zero_mask(vals):
    """Find any nonempty vanishing subsum, with meet-in-the-middle exact integers."""
    den = lcm(*(x.denominator for x in vals))
    vv = [int(x * den) for x in vals]
    cut = len(vv) // 2
    left = [(0, 0)]
    for i, x in enumerate(vv[:cut]):
        left += [(s + x, m | (1 << i)) for s, m in left]
    lookup = {s: m for s, m in left if m}
    if 0 in lookup:
        return lookup[0]
    right = [(0, 0)]
    for i, x in enumerate(vv[cut:], cut):
        right += [(s + x, m | (1 << i)) for s, m in right]
    for s, m in right:
        if s == 0 and m:
            return m
        if -s in lookup:
            return m | lookup[-s]
    return 0


def detail(f1, f2, xs, w):
    a = min(f1['coeff'].keys() | f2['coeff'].keys())
    m = max(f1['coeff'].keys() | f2['coeff'].keys())
    mu = {a: F(1)}
    off = {a: F(0)}
    for i in range(a, m):
        mu[i+1] = 3 * mu[i] / 2**w[i]
        off[i+1] = (3 * off[i] + 1) / 2**w[i]
    R = sum(f1['u'] * c * mu[i] for i, c in f1['coeff'].items()) - sum(f2['u'] * c * mu[i] for i, c in f2['coeff'].items())
    C = sum(f1['u'] * c * off[i] for i, c in f1['coeff'].items()) - sum(f2['u'] * c * off[i] for i, c in f2['coeff'].items())
    Z = f1['value'] - f2['value']
    require(Z == R * xs[a] + C, 'complete affine identity')
    ts = []
    for f, other, sign in ((f1, f2, 1), (f2, f1, -1)):
        mult = [F(1)] if other['g'] == 1 else [F(other['g'] + 1), F(-1)]
        for i, c in f['terms']:
            ts += [sign * v * c * f['u'] * mu[i] for v in mult]
    require(len(ts) <= 24 and all(unit(t) for t in ts), '24-unit expansion')
    require(sum(ts) == f1['g'] * f2['g'] * R, 'primitive divisors retained')
    rem = ts[:]
    deletions = []
    while mask := zero_mask(rem):
        deletions.append([str(t) for j, t in enumerate(rem) if mask >> j & 1])
        rem = [t for j, t in enumerate(rem) if not (mask >> j & 1)]
    require(sum(rem) == sum(ts), 'deletion preserves slope')
    return dict(labels=[f1['labels'], f2['labels']], coefficients=[f1['coeff'], f2['coeff']],
                units=[str(f1['u']), str(f2['u'])], divisors=[f1['g'], f2['g']],
                contents=[(f1['s'], f1['t']), (f2['s'], f2['t'])],
                gap=str(Z), gap_float=float(Z), R=str(R), C=str(C),
                Rx_float=float(R*xs[a]),
                term_count=len(ts), terms=list(map(str, ts)), zero_subsums=deletions,
                surviving_count=len(rem),
                surviving_fraction=str(max(map(abs, rem))/max(map(abs, ts))) if rem else '0')


def prefix_states(w, length):
    K, E = len(w), sum(w)
    require(0 < length <= K and all(e >= 1 for e in w), 'positive literal word and requested prefix')
    D = (g.mpz(1) << E) - g.mpz(3) ** K
    require(D > 0 and g.gcd(D,6) == 1, 'positive denominator prime to six')
    N = g.mpz(0)
    S = 0
    for e in w:
        N = 3 * N + (g.mpz(1) << S)
        S += e
    initial = N
    xx = []
    for e in w[:length]:
        require(N > 0 and g.gcd(N,6) == 1, 'positive odd 3-unit literal numerator')
        xx.append(F(int(N), int(D)))
        nn = 3 * N + D
        require(nn % (1 << e) == 0, 'literal numerator division')
        N = nn // (1 << e)
        require(N % 2 == 1, 'literal valuation includes final oddness')
    if length == K:
        require(N == initial, 'complete cyclic closure')
    return xx, int(D)


def exact_form(xs, D, inds):
    # Retain the literal canonical presentation, including primitive divisor.
    tmp = forms([xs[i] for i in inds], D, len(inds))
    f = next(f for f in tmp if len(f['labels']) == len(inds))
    f['coeff'] = {inds[i]: c for i, c in f['coeff'].items()}
    f['terms'] = [(inds[i], c) for i, c in f['terms']]
    f['labels'] = tuple(inds)
    return f


def subset_sums(vv, shift=0):
    out = [(0, 0)]
    for j, v in enumerate(vv, shift):
        out += [(s + v, m | (1 << j)) for s, m in out]
    return out


def optimal_residual(terms):
    vv = list(map(F, terms))
    den = lcm(*(v.denominator for v in vv))
    ints = [int(v * den) for v in vv]
    cut = len(vv) // 2
    left = subset_sums(ints[:cut])
    lookup = {}
    for s, m in left:
        lookup.setdefault(s, []).append(m)
    right = subset_sums(ints[cut:], cut)
    zeros = []
    targets = []
    total = sum(ints)
    for s, m in right:
        zeros += [m | mm for mm in lookup.get(-s, []) if m | mm]
        targets += [m | mm for mm in lookup.get(total - s, []) if m | mm]
    # It suffices to test containment of inclusion-minimal zero subsets.
    zeros.sort(key=int.bit_count)
    minimal = []
    for z in zeros:
        if not any(z & v == v for v in minimal):
            minimal.append(z)
    survivors = [m for m in targets if not any(m & z == z for z in minimal)]
    require(bool(survivors), 'nonzero total has a zero-subsum-free remainder')
    def amplitude(m):
        return max(abs(v) for j, v in enumerate(vv) if m >> j & 1)
    best = max(survivors, key=amplitude)
    return dict(zero_subsets=len(zeros), minimal_zero_subsets=len(minimal),
                target_subsets=len(targets), nondegenerate_remainders=len(survivors),
                theta_max=str(amplitude(best)/max(map(abs, vv))),
                mask=best,
                residual=[str(v) for j, v in enumerate(vv) if best >> j & 1])


def projection(xs, w, d):
    a = min(min(map(int, c)) for c in d['coefficients'])
    R, C = F(d['R']), F(d['C'])
    if not R:
        return dict(root=None, pairs=[])
    root = -C/R
    virtual = [root]
    for e in w[a:len(xs)-1]:
        virtual.append((3*virtual[-1]+1)/2**e)
    mu = [F(1)]
    for e in w[a:len(xs)-1]:
        mu.append(3*mu[-1]/2**e)
    pairs = []
    for j in range(len(virtual)):
        for i in range(j):
            if virtual[i] == virtual[j] and mu[i] != mu[j]:
                eta = R/(mu[i]-mu[j])
                require(F(d['gap']) == eta*(xs[a+i]-xs[a+j]), 'full affine pair projection')
                pairs.append(dict(labels=[a+i,a+j], scalar=str(eta), scalar_norm=str(norm(eta)),
                                  pair_norm=str(norm(xs[a+i]-xs[a+j]))))
    return dict(root=str(root), pairs=pairs)
