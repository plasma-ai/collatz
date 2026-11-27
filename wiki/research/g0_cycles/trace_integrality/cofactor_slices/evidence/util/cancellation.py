"""Source-cofactor cancellation at bad primes, on retained inputs only.

No new source census.  A kernel of the two full multiplication matrices
modulo p supplies integral forcing/cofactor pairs after division by p.
LLL and two-coordinate decoding are bounded source-only selectors.
All claims of success are checked by the actual odd integer rows and rank.
"""
from fractions import Fraction as F
from itertools import combinations, count
from math import gcd, lcm
from pathlib import Path
import json
import sys

import sympy as sp
from sympy.matrices.normalforms import hermite_normal_form

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE / "output"
ROOT.mkdir(parents=True, exist_ok=True)
EV = Path(__file__).resolve().parents[3] / "source_selection" / "evidence"
sys.path.insert(0, str(EV / 'util'))
from products import basis, decode
from binomial import states
from normalizer import period


from tools import Checker

CHECKER = Checker(quiet=True)


def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise AssertionError(label)


def matrix(c, d):
    k = len(c)
    return sp.Matrix([[c[(i-j) % k] * (2**d if i < j else 1)
                       for j in range(k)] for i in range(k)])


def mod_kernel(mat, p):
    a = [[int(t) % p for t in mat.row(i)] for i in range(mat.rows)]
    pivots = []
    r = 0
    for c in range(mat.cols):
        pivot = next((j for j in range(r, len(a)) if a[j][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        inv = pow(a[r][c], -1, p)
        a[r] = [(v*inv) % p for v in a[r]]
        for j in range(len(a)):
            if j != r and a[j][c]:
                factor = a[j][c]
                a[j] = [(u-factor*v) % p for u, v in zip(a[j], a[r])]
        pivots.append(c)
        r += 1
    out = []
    for c in range(mat.cols):
        if c in pivots:
            continue
        v = [0]*mat.cols
        v[c] = 1
        for j, pivot in enumerate(pivots):
            v[pivot] = (-a[j][c]) % p
        v = [z-p if z > p//2 else z for z in v]
        require(all(int(z) % p == 0 for z in mat*sp.Matrix(v)), 'full kernel')
        out.append(sp.Matrix(v))
    return out


def odd_part(n):
    n = abs(int(n))
    while n and n % 2 == 0:
        n //= 2
    return n


def dyadic(q):
    den = F(q).denominator
    return den & (den-1) == 0


def literal(c, data):
    den = lcm(*(F(z).denominator for z in c))
    if not dyadic(F(1, den)):
        return None
    return decode([int(z*den) for z in c], data)


def selector(columns, data, m, b, oldrank):
    """Every dyadic word in each pair of the given source-only columns."""
    k, a, d, j, h = data
    cols = [tuple(F(z) for z in c) for c in columns]
    words = {}
    trials = 0

    def test(c, descriptor):
        nonlocal trials
        trials += 1
        v = literal(c, data)
        if v is None:
            return
        v = min(v[t:]+v[:t] for t in range(k))
        if v in words:
            return
        y = states(v, m, b)
        require(all(z.denominator == 1 for z in y), 'full target integrality')
        require(all(m*y[i]+b == 2**v[i]*y[(i+1) % k]
                    for i in range(k)), 'literal closing rows')
        nr = (period(v), max(abs(z) for z in y))
        words[v] = dict(v=v, states=list(y), rank=nr, descriptor=descriptor,
                        lower=nr < oldrank and period(v) > 1)

    for i, c in enumerate(cols):
        test(c, ['column', i])
    for r, s in combinations(range(len(cols)), 2):
        u, v = cols[r], cols[s]
        coord = next((i for i in range(1, k)
                      if u[0]*v[i]-v[0]*u[i]), None)
        if coord is None:
            continue
        det = u[0]*v[coord]-v[0]*u[coord]
        delta = j*coord % k
        offset = h*coord-a*(j*coord//k)
        for z in range(offset-(a-k+delta), offset-delta+1):
            val = F(2)**z
            x = (v[coord]-v[0]*val)/det
            y = (u[0]*val-u[coord])/det
            if not (dyadic(x) and dyadic(y)):
                continue
            test([x*cu+y*cv for cu, cv in zip(u, v)],
                 ['pair', r, s, coord, z, x, y])
    return dict(trials=trials, words=list(words.values()),
                descents=[w for w in words.values() if w['lower']])


def run(e, m, b, p):
    e = tuple(e)
    f, data = basis(e)
    k, a, d, j, h = data
    x = states(e, m, b)
    require(all(t.denominator == 1 for t in x), 'actual source integers')
    c = [int(x[k-1-(j*i % k)]*f[i]) for i in range(k)]
    mf, mc = matrix(f, d), matrix(c, d)
    # No projection or inverse of the cofactor, including singular sources.
    stacked = mf.col_join(mc)
    ns = mod_kernel(stacked, p)
    extra = [mf*n/p for n in ns]
    require(all(z.q == 1 for v in extra for z in v), 'forcing divides at p')
    require(all(z.q == 1 for n in ns for z in mc*n/p), 'cofactor divides at p')
    extra = [sp.Matrix([int(z) for z in v]) for v in extra]
    enlarged = mf.row_join(sp.Matrix.hstack(*extra)) if extra else mf
    h0 = hermite_normal_form(mf)
    hp = hermite_normal_form(enlarged)
    b0 = h0.T.lll().T
    bp = hp.T.lll().T
    oldrank = (period(e), max(abs(t) for t in x))
    initial = selector([b0.col(i) for i in range(b0.cols)], data, m, b, oldrank)
    repair = selector([bp.col(i) for i in range(bp.cols)], data, m, b, oldrank)
    det0 = abs(int(h0.det())) if h0.cols == k else None
    detp = abs(int(hp.det())) if hp.cols == k else None
    result = dict(e=e, m=m, b=b, p=p, gcd=d, source_rank=oldrank,
                  matrix_rank=mf.rank(), kernel_dimension=len(ns),
                  det_before=det0, det_after=detp,
                  odd_index_before=odd_part(det0) if det0 else None,
                  odd_index_after=odd_part(detp) if detp else None,
                  kernel=[list(n) for n in ns], initial=initial, repair=repair)
    if mf.det():
        for rec in repair['descents']:
            vf, _ = basis(rec['v'])
            gamma = mf.inv()*sp.Matrix(vf)
            nx = matrix(gamma, d)*sp.Matrix(c)
            require(all(dyadic(t) for t in nx), 'actual-cofactor cancellation')
            den = lcm(*(F(z).denominator for z in gamma))
            rec.update(gamma=list(gamma), denominator=den,
                       cofactor_after=list(nx))
    return result


def saturation_repair(e, m, b, primes):
    e = tuple(e)
    f, data = basis(e)
    k, a, d, j, h = data
    x = states(e, m, b)
    require(all(t.denominator == 1 for t in x), 'actual source integers')
    oldrank = (period(e), max(abs(t) for t in x))
    mf = matrix(f, d)
    q = pow(j, -1, k)
    ell = (j*q-1)//k
    pi = [sp.Integer(0)]*k
    pi[0] = -m
    pi[q] = sp.Rational(2)**(h*q-a*ell)
    source_map = b*matrix(pi, d).inv()
    actual = sp.Matrix([x[k-1-(j*i % k)]*f[i] for i in range(k)])
    require(source_map*sp.Matrix(f) == actual, 'source cofactor identity')
    lattice = hermite_normal_form(mf)
    history = [mf.col(i) for i in range(mf.cols)]
    stages = []
    for p in primes:
        # Each strict enlargement divides the top determinantal divisor by
        # a positive power of p, so this terminates without a valuation cap.
        for exponent in count(1):
            cofactor_columns = source_map*lattice
            require(all(dyadic(t) for t in cofactor_columns), 'complete cofactor module')
            scale = lcm(*(F(t).denominator for t in cofactor_columns))
            stack = lattice.col_join(sp.Matrix([[int(t*scale) for t in cofactor_columns.row(i)]
                                                for i in range(k)]))
            ns = mod_kernel(stack, p)
            extra = [lattice*n/p for n in ns]
            require(all(t.q == 1 for v in extra for t in v), 'divided forcing integral')
            require(all(dyadic(t) for v in extra for t in source_map*v), 'divided cofactor integral')
            extra = [sp.Matrix([int(t) for t in v]) for v in extra]
            enlarged = lattice.row_join(sp.Matrix.hstack(*extra)) if extra else lattice
            following = hermite_normal_form(enlarged)
            if following == lattice:
                break
            history.extend(extra)
            reduced = following.T.lll().T
            dirs = history+[reduced.col(i) for i in range(reduced.cols)]
            chosen = selector(dirs, data, m, b, oldrank)
            stages.append(dict(p=p, exponent=exponent, columns=len(dirs),
                               odd_index=odd_part(following.det()) if following.cols == k else None,
                               **chosen))
            lattice = following
    results = {}
    for stage in stages:
        for hit in stage['descents']:
            v = tuple(hit['v'])
            if v in results:
                continue
            record = dict(hit, p=stage['p'], exponent=stage['exponent'])
            if mf.det():
                vf, _ = basis(v)
                gamma = mf.inv()*sp.Matrix(vf)
                require(all(dyadic(t) for t in matrix(gamma, d)*actual), 'final cofactor integrality')
                record.update(gamma=list(gamma), denominator=lcm(*(F(t).denominator for t in gamma)))
            results[v] = record
    return dict(e=e, m=m, b=b, primes=primes, source_rank=oldrank,
                stages=stages, descents=list(results.values()))


def main():
    # All are literal sources already in source_selection's product inputs.
    inputs=json.loads((HERE/'assets/inputs.json').read_text())
    require(len(inputs)==13, 'exact retained source domain')
    fixtures=[(tuple(r['e']),r['m'],r['b'],r['p']) for r in inputs[:-1]]
    near = json.loads((EV/'assets/near_sources.json').read_text())
    retained = {(tuple(r['e']),3,(2**sum(r['e'])-3**len(r['e']))//r['G']) for r in near}
    retained.update({((1,2),3,-1),((1,2),3,1),
                     ((1,1,1,2,1,1,4),3,-1),((1,1,1,2,1,1,4),3,1),
                     ((1,4),5,1),((1,1,5),5,1),((1,3,3),5,1)})
    require(all((e,m,b) in retained for e,m,b,p in fixtures), 'retained inputs only')
    results = []
    for e,m,b,p in fixtures:
        r = run(e,m,b,p)
        results.append(r)
        (ROOT/'one_step.json').write_text(json.dumps(results, indent=2, default=str)+'\n')
        print('source',len(e),m,b,'p',p,'rank',r['matrix_rank'],
              'odd index',r['odd_index_before'],r['odd_index_after'],
              'lower',len(r['initial']['descents']),len(r['repair']['descents']),flush=True)
    repairs = []
    sequences = [r['primes'] for r in inputs[:-1]]
    for (e,m,b,p), primes in zip(fixtures, sequences):
        r = saturation_repair(e,m,b,primes)
        repairs.append(r)
        (ROOT/'saturation.json').write_text(json.dumps(repairs,indent=2,default=str)+'\n')
        print('repair',len(e),m,b,'primes',primes,'stages',len(r['stages']),
              'descents',[(w['v'],w['rank']) for w in r['descents']],flush=True)
    # L2646's existing odd-gcd positive witness, distinct from the
    # separate mass-one denominator-2617 source.  This is not a new census.
    r=inputs[-1]
    odd = saturation_repair(r['e'],r['m'],r['b'],r['primes'])
    (ROOT/'odd_gcd.json').write_text(json.dumps(odd,indent=2,default=str)+'\n')
    print('odd-gcd repair',[(s['p'],s['exponent'],s['odd_index']) for s in odd['stages']],
          'descents',[(w['v'],w['rank'],w['denominator']) for w in odd['descents']],flush=True)
    # The top determinantal divisor of this rank-six source has odd part 7.
    # Saturating its originally tested prime 29 alone cannot change the module.
    singular = saturation_repair((1,1,1,2,1,2,2,2),3,-85,(7,29))
    (ROOT/'singular_repair.json').write_text(json.dumps(singular,indent=2,default=str)+'\n')
    print('singular repair',[(s['p'],s['exponent']) for s in singular['stages']],
          'descents',[(w['v'],w['rank']) for w in singular['descents']],flush=True)


if __name__ == '__main__':
    main()
