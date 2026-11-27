"""Float discovery with an exact rational primal or Farkas replay.

No infeasibility or feasibility conclusion is returned unless every claimed
inequality or dual identity passes Fraction arithmetic on the integer input.
HiGHS is restricted to one worker. Uncertified results remain UNKNOWN.
"""
import warnings
from fractions import Fraction

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, vstack


def solve(rows, rhs, nvars, timeout):
    ii, jj, vv = [], [], []
    for i,row in enumerate(rows):
        for j,v in row.items():
            if v:
                ii.append(i); jj.append(j); vv.append(v)
    A = coo_matrix((vv,(ii,jj)),shape=(len(rows),nvars)).tocsr()
    b = np.array(rhs,dtype=float)
    opts = dict(time_limit=timeout,threads=1,parallel=False)
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Unrecognized options detected')
        primal = linprog(np.zeros(nvars),A_ub=A,b_ub=b,
                         bounds=[(None,None)]*nvars,method='highs-ds',options=opts)
    if primal.status == 0:
        for den in (1000,1000000,1000000000):
            x = [Fraction(float(v)).limit_denominator(den) for v in primal.x]
            if all(sum((x[j]*v for j,v in row.items()),Fraction(0)) <= r
                   for row,r in zip(rows,rhs)):
                return dict(verdict='SAT_CERTIFIED',primal=[str(v) for v in x],
                            inequalities=len(rows),variables=nvars)
        return dict(verdict='UNKNOWN',reason='Floating primal could not be replayed exactly')
    if primal.status != 2:
        return dict(verdict='UNKNOWN',reason=primal.message)
    E = vstack([A.T,coo_matrix(b.reshape(1,-1))]).tocsr()
    eb = np.zeros(nvars+1); eb[-1] = -1
    with warnings.catch_warnings():
        warnings.filterwarnings('ignore',message='Unrecognized options detected')
        dual = linprog(np.ones(len(rows)),A_eq=E,b_eq=eb,
                       bounds=(0,None),method='highs-ds',options=opts)
    if dual.status != 0:
        return dict(verdict='UNKNOWN',reason='Floating infeasibility without a recovered Farkas vector')
    support = [(i,float(v)) for i,v in enumerate(dual.x) if v>1e-9]
    for scale in (1.0,min(v for i,v in support),max(v for i,v in support)):
        for den in (1000,1000000,1000000000):
            yy = {i:Fraction(v/scale).limit_denominator(den) for i,v in support}
            residual = [Fraction(0)]*nvars
            rsum = Fraction(0)
            for i,y in yy.items():
                rsum += y*rhs[i]
                for j,c in rows[i].items():
                    residual[j] += y*c
            if all(y>=0 for y in yy.values()) and not any(residual) and rsum<0:
                return dict(verdict='UNSAT_CERTIFIED',farkas={str(i):str(y) for i,y in yy.items()},
                            negative_rhs=str(rsum),inequalities=len(rows),variables=nvars)
    return dict(verdict='UNKNOWN',reason='Floating infeasibility; Farkas vector did not replay exactly')
