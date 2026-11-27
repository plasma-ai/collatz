"""Finite searches; float proposals are always certified by integer inequalities."""
from collections import defaultdict
from functools import lru_cache
from math import gcd
import json
import math

from .arithmetic import compositions, residue, rho, trace, require

@lru_cache(None)
def canonical(w, d):
    r, L, R, s = residue(w, d)
    return (r, L, R, all((z['wrap'] == 0 for z in s)))

def wedge(t, a, d=1):
    A = 3 ** t
    D = (1 << a) - A
    out = dict(t=t, a=a, d=d, words=0, ordinary_S=0, noadd=0, negative_epsilon=0, zero_epsilon=0, wedge_failures=0, ordinary_S_wedge_failures=0, examples=[])
    for h in range(a - t + 1):
        q = 1 << h
        fs = [(f, rho(f), canonical(f, d)) for f in compositions(a - h, t)]
        for e in compositions(a + h, t):
            x, Le, X, ne = canonical(e, d)
            if not ne:
                continue
            B = rho(e)
            for f, rf, (y, Lf, Y, nf) in fs:
                if not nf or (h == 0 and e < f):
                    continue
                out['words'] += 1
                F = B + q * rf
                ordinary = d * F % D == 0
                out['ordinary_S'] += ordinary
                eps = x + q * y - q * X - Y
                U = x - q * y
                V = q * X - Y
                out['negative_epsilon'] += eps < 0
                out['zero_epsilon'] += eps == 0
                if eps <= 0 and U * V < 0:
                    out['wedge_failures'] += 1
                    out['ordinary_S_wedge_failures'] += ordinary
                    if len(out['examples']) < 4:
                        out['examples'].append(dict(e=e, f=f, h=h, d=d, x=x, y=y, X=X, Y=Y, epsilon=eps, U0=U, Ut=V, ordinary_S=ordinary, F=F, D=D))
    return out

def orbit(x, t, d):
    p = [x]
    w = []
    for _ in range(t):
        z = 3 * p[-1] + d
        b = (z & -z).bit_length() - 1
        w.append(b)
        p.append(z >> b)
    return (p, tuple(w))

def pairs(d, bound, max_t, forbidden=()):
    active = [(x, x, 0, {x}) for x in range(3, bound + 1, 2)]
    out = []
    reverse = []
    noadd_reverse = []
    interior_cross = []
    for t in range(1, max_t + 1):
        nxt = []
        groups = defaultdict(list)
        for x, X, E, seen in active:
            z = 3 * X + d
            b = (z & -z).bit_length() - 1
            X = z >> b
            E += b
            if b in forbidden:
                continue
            if X >= 1:
                groups[E].append((x, X))
            if X > 1 and X not in seen:
                seen.add(X)
                nxt.append((x, X, E, seen))
        active = nxt
        counts = dict(t=t, active=len(active), pairs=0, distinct=0, reversal=0, noadd=0)
        for a in range((3 ** t).bit_length(), 2 * t):
            for h in range(a - t + 1):
                E, J = (a + h, a - h)
                q = 1 << h
                if E not in groups or J not in groups:
                    continue
                table = defaultdict(list)
                for x, X in groups[E]:
                    table[x - q * X].append((x, X))
                for y, Y in groups[J]:
                    for x, X in table.get(Y - q * y, ()):
                        if h == 0 and x >= y:
                            continue
                        counts['pairs'] += 1
                        xp, e = orbit(x, t, d)
                        yp, f = orbit(y, t, d)
                        if len(set(xp[:-1] + yp[:-1])) < 2 * t:
                            continue
                        w = e + f
                        if any((w == w[j:] + w[:j] for j in range(1, 2 * t))):
                            continue
                        H = [abs(sum((w + w)[j:j + t]) - a) for j in range(2 * t)]
                        if len(set(H)) < 2:
                            continue
                        counts['distinct'] += 1
                        zz = trace(e, f, x, y, d)
                        if min(zz['U']) < 0 < max(zz['U']) and len(interior_cross) < 4:
                            interior_cross.append(zz)
                            print('INTERIOR CROSS', json.dumps(zz), flush=True)
                        if (x - q * y) * (q * X - Y) >= 0:
                            continue
                        counts['reversal'] += 1
                        noadd = canonical(e, d)[3] and canonical(f, d)[3]
                        counts['noadd'] += noadd
                        z = dict(d=d, t=t, a=a, h=h, x=x, y=y, X=X, Y=Y, e=e, f=f, delta=y - X, closed=y == X and x == Y, noadd=noadd)
                        if len(reverse) < 5:
                            reverse.append(z)
                        if noadd:
                            noadd_reverse.append(z)
                            print('NOADD REVERSAL', json.dumps(z), flush=True)
                            if len(noadd_reverse) >= 4:
                                return dict(d=d, bound=bound, max_t=max_t, rows=out + [counts], reverse=reverse, noadd_reverse=noadd_reverse, interior_cross=interior_cross, early_stop=True)
        out.append(counts)
        if counts['pairs'] or t % 10 == 0:
            print(json.dumps(counts), flush=True)
        if not active:
            break
    return dict(d=d, bound=bound, max_t=max_t, rows=out, reverse=reverse, noadd_reverse=noadd_reverse, interior_cross=interior_cross, early_stop=False)

def bound(m, k, mpow, K):
    lr = math.log1p(((1 << K) - mpow) / mpow) / k
    B = int(1 / (m * math.expm1(lr))) + 1
    while (m * (B + 1) + 1) ** k >= (1 << K) * (B + 1) ** k:
        B += 1
    require((m * (B + 1) + 1) ** k < (1 << K) * (B + 1) ** k, '(m * (B + 1) + 1) ** k < (1 << K) * (B + 1) ** k')
    return B

def scan(mlo, mhi, kmax):
    out = []
    certificates = 0
    starts = 0
    steps = 0
    maxbound = (0, 0, 0)
    for m in range(mlo, mhi + 1, 2):
        mp, up = (1, 1)
        Bmax = 0
        for k in range(1, kmax + 1):
            mp *= m
            up *= m + 1
            K = mp.bit_length()
            if 1 << K > up:
                continue
            B = bound(m, k, mp, K)
            certificates += 1
            if B > Bmax:
                Bmax = B
            if B > maxbound[0]:
                maxbound = (B, m, k)
        cycles = []
        for y in range(1, Bmax + 1, 2):
            if math.gcd(y, m) != 1:
                continue
            starts += 1
            x = y
            w = []
            for k in range(1, kmax + 1):
                z = m * x + 1
                b = (z & -z).bit_length() - 1
                x = z >> b
                w.append(b)
                steps += 1
                if x == y:
                    if k > 1:
                        K = sum(w)
                        t = k // 2
                        H = [abs(sum((w + w)[j:j + t]) - K // 2) for j in range(k)] if k % 2 == K % 2 == 0 else []
                        cycles.append(dict(min=y, k=k, K=K, word=w, cls=bool(H) and len(set(H)) > 1, excess=K - (m ** k).bit_length()))
                    break
                if x < y:
                    break
        if cycles:
            kmin = min((c['k'] for c in cycles))
            row = dict(m=m, min_bound=Bmax, cycles=cycles, kmin=kmin, least_class=any((c['cls'] and c['k'] == kmin for c in cycles)))
            out.append(row)
            print(json.dumps(row), flush=True)
        if m % 1000 == 1:
            print('PROGRESS', m, starts, steps, flush=True)
    return dict(mlo=mlo, mhi=mhi, kmax=kmax, records=out, certificates=certificates, starts=starts, steps=steps, maxbound=maxbound)

def minimum_bound(k, K, d):
    """Certified upper cutoff for every ordinary cycle minimum in this cell."""
    A = 3**k
    require((1 << K) > A, 'positive contracting conductor')
    rate = math.log1p(((1 << K) - A) / A) / k
    B = int(d / (3 * math.expm1(rate))) + 1
    while (3*(B+1)+d)**k >= (1 << K)*(B+1)**k:
        B += 1
    require((3*(B+1)+d)**k < (1 << K)*(B+1)**k, 'integer minimum certificate')
    return B


def half_cell(d, t, a):
    result = []
    for y in range(1, minimum_bound(t, a, d)+1, 2):
        if y % 3 == 0:
            continue
        x, total, first_return = y, 0, None
        for i in range(1, t+1):
            z = 3*x+d
            b = (z & -z).bit_length()-1
            x, total = z >> b, total+b
            if x < y or total > a:
                break
            if x == y and first_return is None:
                first_return = i
            if i == t and x == y and total == a:
                result.append((y, first_return))
    return result


def check_collection(inputs):
    """Check source witnesses and reduced cells, without assuming leastness."""
    by_d, mixed = {}, []
    for d, y, k in inputs['source_collection']:
        vals, w = orbit(y, k, d)
        require(vals[-1] == y and len(set(vals[:-1])) == k, 'primitive source witness')
        require(min(vals) == y and gcd(y,d) == 1, 'forcing-coprime minimum')
        t, a = k//2, sum(w)//2
        require(k == 2*t and sum(w) == 2*a and 3**t < 2**a < 4**t, 'source slope and parity')
        H = [abs(sum((w+w)[i:i+t])-a) for i in range(k)]
        require(len(set(H)) > 1, 'nonconstant source height')
        D, M = 2**a-3**t, 2**a+3**t
        dD, dM = gcd(d,D), gcd(d,M)
        require(dD*dM == d, 'forcing conductor split')
        if dD > 1 and dM > 1 and D//dD > 1:
            mixed.append((dD,t,a))
        by_d[d] = max(by_d.get(d,0), k)
        minimum_bound(t,a,d)
    require(len(inputs['source_collection']) == 504, 'source collection size')
    require(len(mixed) == 190 and len(set(mixed)) == 82, 'reduced cell deduplication')
    require(sorted(set(mixed)) == [tuple(c) for c in inputs['mixed_reduced_cells']],
            'retained reduced inputs are derived from source witnesses')
    certificates = 504
    for d,kmax in by_d.items():
        for k in range(1,kmax):
            K = (3**k).bit_length()
            require(1 << (K-1) < 3**k < 1 << K, 'least possible total')
            minimum_bound(k,K,d)
            certificates += 1
    require(certificates == 13884, 'all retained leastness bound cutoffs certified')
    occupied = repeated_only = 0
    for d,t,a in sorted(set(mixed)):
        found = half_cell(d,t,a)
        occupied += bool(found)
        repeated_only += bool(found) and max(p for _,p in found) < t
    require((occupied,repeated_only) == (29,13), 'complete reduced target cell test')
    for m,y,w in inputs['multiplier_cycles']:
        x, seen = y, set()
        for b in w:
            require(x not in seen, 'primitive multiplier control')
            seen.add(x)
            z = m*x+1
            require((z & -z).bit_length()-1 == b, 'exact multiplier valuation')
            x = z >> b
        require(x == y, 'multiplier cycle closes')
        require(len(w) % 2 or sum(w) % 2, 'multiplier primitive control outside even-even class')
    return dict(sources=504,mixed_rows=190,reduced_cells=82,occupied=occupied,
                repeated_only=repeated_only,bound_certificates=certificates)


def check_least_collection(inputs):
    """Optional complete search: least among cycles coprime to the forcing.

    This is separate from primitive word period, and may be expensive.
    """
    by_d = {}
    for d,_,k in inputs['source_collection']:
        by_d[d] = max(by_d.get(d,0), k)
    for d,kmax in sorted(by_d.items()):
        B = max(minimum_bound(k,(3**k).bit_length(),d) for k in range(1,kmax))
        for y in range(1,B+1,2):
            if y % 3 == 0 or gcd(y,d) != 1:
                continue
            x = y
            for k in range(1,kmax):
                z = 3*x+d
                x = z//(z & -z)
                require(x != y, 'no shorter forcing-coprime cycle')
                if x < y:
                    break
        print(f'forcing {d}: all minima through {B}, periods below {kmax}')
