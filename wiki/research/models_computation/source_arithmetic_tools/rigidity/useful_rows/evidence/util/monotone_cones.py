"""Exact certificates for, or against, a monotone-usefulness repair.

Floating LP only locates candidates. Every reported positive cone relation
or strict separator is checked over Q, independently of solver tolerances.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import json
import os
import random
import sys
import warnings

for key in ['OMP_NUM_THREADS', 'OPENBLAS_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS']:
    os.environ[key] = '1'
from scipy.optimize import linprog, OptimizeWarning
from flint import fmpz_mat
warnings.filterwarnings('ignore', category=OptimizeWarning)
HERE = Path(__file__).resolve().parents[1] / "output"
from common import require, realized
from common import full_pair


def integral(values):
    vals = [F(float(x)).limit_denominator(10**7) for x in values]
    D = lcm(*(v.denominator for v in vals))
    zs = [int(v*D) for v in vals]
    g = gcd(*zs)
    return [z//g for z in zs] if g else zs


def cone(word, k, R, include_initial=False):
    B = [[word[r+j+1]-word[r+j] for j in range(k)] for r in range(R)]
    if include_initial:
        B = [word[:k]]+B
    m = len(B)
    fit = linprog([0]*k, A_ub=[[-v for v in row] for row in B],
                  b_ub=[-1]*m, bounds=[(None, None)]*k,
                  method='highs', options={'threads': 1})
    if fit.success:
        v = integral(fit.x)
        require(all(sum(a*b for a,b in zip(row, v)) > 0 for row in B),
                'strict exact separator')
        levels = [sum(v[j]*word[r+j] for j in range(k)) for r in range(R+1)]
        return dict(kind='separator', vector=v, levels=levels)
    fit = linprog([0]*m, A_eq=[list(row) for row in zip(*B)]+[[1]*m],
                  b_eq=[0]*k+[1], bounds=[(0, None)]*m,
                  method='highs', options={'threads': 1})
    require(fit.success, 'one LP alternative supplied a candidate')
    mu = integral(fit.x)
    require(any(mu) and all(t >= 0 for t in mu), 'nonnegative integer candidate')
    require(all(sum(mu[r]*B[r][j] for r in range(m)) == 0 for j in range(k)),
            'exact positive difference relation')
    row = ([mu[r]-mu[r+1] for r in range(R)]+[mu[-1]] if include_initial else
           [-mu[0]]+[mu[r-1]-mu[r] for r in range(1, R)]+[mu[-1]])
    require(all(sum(row[r]*word[r+j] for r in range(R+1)) == 0 for j in range(k)),
            'monotone row exact contact')
    return dict(kind='positive_relation', mu=mu, row=row, l1=sum(map(abs,row)))


def search(include_initial=False):
    rng = random.Random(1729)
    result = []
    for k in range(1, 11):
        words = (product((0,1), repeat=3*k) if k <= 3 else
                 ([rng.randrange(2) for _ in range(3*k)] for _ in range(2000)))
        count, max_norm, found = 0, 0, None
        for w in words:
            word = list(w)
            cert = cone(word, k, 2*k, include_initial)
            count += 1
            if cert['kind'] == 'separator':
                found = dict(word=''.join(map(str,word)), certificate=cert)
                break
            max_norm = max(max_norm, cert['l1'])
        data = dict(k=k, R=2*k, include_initial=include_initial,
                    checked=count, maximum_certified_l1=max_norm,
                    full_enumeration=(k <= 3 and found is None), counterexample=found)
        result.append(data)
        print(json.dumps(data), flush=True)
        if found is not None:
            break
    return result


def complement():
    data = json.loads((HERE/'periodic_quotients.json').read_text())
    out = []
    for k in [96,128]:
        base = list(map(int, next(t['base'] for t in data if t['k'] == k)))
        d = len(base)
        word = [base[i % d] ^ ((i//d) % 2) for i in range(5*k)]
        ys = realized(243,128,word,(115,251,36))
        row = [0]*(d+2)
        row[0],row[1],row[d],row[d+1] = -1,1,-1,1
        cert = full_pair(ys,word,row,243,128,(115,251,36),k)
        require(cert['phi'] == ys[1]-ys[0]+ys[d+1]-ys[d] > 0,
                'complementary pair positive at the same source')
        out.append(dict(k=k, d=d, word=''.join(map(str,word)), certificate=cert))
    return out


def repair_separator():
    k, R = 5, 10
    first = list(map(int, '011110110101000'))
    row = [0]*(R+1)
    row[1], row[8], row[9] = -1, 1, 1
    require(all(sum(row[r]*first[r+j] for r in range(R+1)) == 0 for j in range(k)),
            'initial-state credit repairs the first separator')
    second = list(map(int, '100101011011111'))
    H = fmpz_mat([[second[r+j] for j in range(k)] for r in range(R+1)])
    T, U = H.hnf(transform=True)
    basis = fmpz_mat([[int(U[r,j]) for j in range(R+1)] for r in range(R+1)
                     if all(T[r,j] == 0 for j in range(k))]).lll()
    require(basis*H == fmpz_mat(basis.nrows(), k), 'separator word exact kernel')
    robust = []
    for p,q,chart in [(9,8,(1,5,2)),(243,128,(115,251,36)),
                      (2187,2048,(139,2363,128))]:
        offsets = [F(0)]
        for e in second:
            offsets.append((p*offsets[-1]+(p-q)*e)/q)
        candidates = []
        for lam in basis.tolist():
            lam = list(map(int,lam))
            A = sum(F(v)*F(p,q)**r for r,v in enumerate(lam))
            B = sum(v*offsets[r] for r,v in enumerate(lam))
            if (A > 0 and A+B > 0) or (A < 0 and A+B < 0) or (A == 0 and B != 0):
                candidates.append((sum(map(abs,lam)),lam,A,B))
        require(candidates, 'ratio-aware source-independent repair')
        mass,lam,A,B = min(candidates)
        ys = realized(p,q,second,chart)
        paid = full_pair(ys,second,lam,p,q,chart,k)
        robust.append(dict(p=p,q=q,mass=mass,row=lam,A=str(A),B=str(B),paid=paid))
    extensions = []
    for bit in [0,1]:
        word = second+[bit]*10
        # One source for every horizon in this extension; no cross-source comparison.
        ys = realized(243,128,word,(115,251,36))
        cases = []
        for R1 in [11,12,15,20]:
            cert = cone(word,k,R1,True)
            require(cert['kind'] == 'positive_relation', 'larger horizon repairs the cone')
            paid = full_pair(ys,word,cert['row'],243,128,(115,251,36),k)
            require(paid['phi'] > 0, 'exact positive source value')
            cases.append(dict(R=R1,cone=cert,paid=paid))
        extensions.append(dict(tail=bit,word=''.join(map(str,word)),cases=cases))
    return dict(initial_credit_repair=dict(word=''.join(map(str,first)),row=row),
                positive_cone_separator_word=''.join(map(str,second)),
                ratio_aware_repairs=robust,horizon_repairs=extensions)


if __name__ == '__main__':
    answer = dict(difference_search=search(), positive_search=search(True),
                  complement=complement(), repairs=repair_separator())
    (HERE/'monotone_cones.json').write_text(json.dumps(answer,indent=2)+'\n')
