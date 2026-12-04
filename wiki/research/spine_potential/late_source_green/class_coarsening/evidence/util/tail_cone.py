"""Diagnostic shared-boundary cone; actual integer paths, floating weights.

No orbit tail is discarded. Future variables at a shared boundary state
are shared, and the LP deliberately leaves their values unrestricted.
"""
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path
import warnings
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

warnings.filterwarnings('ignore', message='Unrecognized options detected')
OUT = Path(__file__).resolve().parent.parent / 'output'
OUT.mkdir(exist_ok=True)
a = 2 ** -.25
b = 1.5 ** .25

def ceil(x):
    return -((-x.numerator) // x.denominator)

def groups(N):
    selected = defaultdict(list)
    for x in range(ceil(N-1), ceil(2*N-1)):
        if not x & 1:
            continue
        M = ((x+1) & -(x+1)).bit_length()-1
        v = (x+1) >> M
        if 3**M*v % 4 == 3:
            selected[M].append((3**M*v-1)//2)
    result = {}
    for M, A in selected.items():
        NM = (Fraction(3, 2)**M*N+1)/2
        lo, hi = ceil(NM-1), ceil(2*NM-1)
        O = list(range(lo+(lo%2 == 0), hi, 2))
        if not set(A) <= set(O): raise ArithmeticError('image omitted from pool')
        result[M] = (A, O)
    return result

def probe(N, last=160):
    data = groups(Fraction(N))
    originals = sorted(set(y for A, O in data.values() for y in O))
    lookup = {y: i for i, y in enumerate(originals)}
    cur = originals.copy()
    p = np.zeros(len(cur))
    w = np.ones(len(cur))
    masks = {M: (np.array([lookup[y] for y in A]),
                 np.array([lookup[y] for y in O])) for M, (A, O) in data.items()}
    coeff = {M: (b/2)**M*(1+(2/3)**M/N) for M in data}
    worst = {M: 0. for M in data}
    worst_S = 0.
    rows = []
    for h in range(last+1):
        S = 0.
        now = {}
        if h:
            for M, (ia, io) in masks.items():
                xi = 3**M*p[ia].sum()/p[io].sum()
                S += coeff[M]*xi
                worst[M] = max(worst[M], xi)
            worst_S = max(worst_S, S)
        if h in (0, 4, 8, 12, 16, 20, 24, 32, 48, 64, 96, 128, 160):
            future_sum = 0.
            max_independent = 0.
            for M, (ia, io) in masks.items():
                den = defaultdict(float)
                num = defaultdict(float)
                for i in io:
                    den[cur[i]] += w[i]
                for i in ia:
                    num[cur[i]] += 3**M*w[i]
                R = max(num[y]/den[y] for y in num)
                future_sum += coeff[M]*R
                max_independent += coeff[M]*max(worst[M], R)
                now[M] = {'R': R, 'states': len(den), 'max_prefix_ratio': worst[M]}
            # Zero-heavy terminal relaxation, M=1. Homogenize by D:
            # r_i = p_i*t+w_i*u_{cur[i]}, sum r_i=1, 0<=r_i<=5/n.
            ia, io = masks[1]
            states = sorted(set(cur[i] for i in io))
            col = {y: j+1 for j, y in enumerate(states)}
            rr, cc, vv = [], [], []
            obj = np.zeros(1+len(states))
            for j, i in enumerate(io):
                rr += [j, j]
                cc += [0, col[cur[i]]]
                vv += [p[i], w[i]]
            mat = coo_matrix((vv, (rr, cc)), shape=(len(io), len(obj))).tocsr()
            for i in ia:
                obj[0] -= 3*p[i]
                obj[col[cur[i]]] -= 3*w[i]
            eq = np.array(mat.sum(axis=0))
            lp = linprog(obj, A_ub=mat, b_ub=np.full(len(io), 5/len(io)),
                         A_eq=eq, b_eq=[1.], bounds=(0, None), method='highs',
                         options={'threads': 1})
            row = {'h': h, 'S_prefix': S, 'worst_S_prefix': worst_S,
                   'sum_future_envelopes': future_sum,
                   'sum_independent_all_horizon_envelopes': max_independent,
                   'M1_zero_heavy_cone_xi': -float(lp.fun) if lp.success else None,
                   'M1_term_cone': -coeff[1]*float(lp.fun) if lp.success else None,
                   'classes': now}
            rows.append(row)
            print(json.dumps({'N': N, **{k:v for k,v in row.items() if k != 'classes'}}), flush=True)
        if h < last:
            p += w
            for i, x in enumerate(cur):
                w[i] *= b if x&1 else a
                cur[i] = (3*x+1)//2 if x&1 else x//2
    return {'N': N, 'original_count': len(cur), 'rows': rows}

result = [probe(615), probe(1024)]
(OUT/'tail_cone.json').write_text(json.dumps(result, indent=2)+'\n')
