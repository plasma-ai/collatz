"""Joint finite-state additive readout synthesis after odd normalization.

The initial 1 of every odd numeral is removed before h reads the word;
this absorbs a constant initial cost and leaves all readout states free.
The unknown table is unrestricted, with nonnegative rational transition
and terminal costs. A concrete survivor is independently rebuilt in the
fixed weighted-product checker and its potential inequalities are replayed
with exact Fractions. Timeout remains UNKNOWN.
"""
import argparse
import json
import os
import time
from fractions import Fraction
from pathlib import Path

import z3

from util.weighted import product, calibrate, qval, unit_guard
from util.automata import require, union_control


def verify(dt, weights, ud, uf, expanding_only):
    states, edges, terminals, good, pred = product(dt, ud, uf, expanding_only)
    checked = calibrate(dt, ud, uf, edges, terminals, expanding_only)
    ss = z3.Solver()
    ss.set(timeout=30000)
    pp = {i:z3.Real('verify_p%d'%i) for i in good}
    def rat(x):
        return z3.RealVal(str(x.numerator)+'/'+str(x.denominator))
    def delta(terms):
        return sum((weights[i]*c for i,c in terms), Fraction(0))
    ss.add(pp[0] == rat(weights[1]))
    for i,j,terms,b in edges:
        ss.add(pp[j] <= pp[i] + rat(delta(terms)))
    for j,terms,strict in terminals:
        ss.add(pp[j] + rat(delta(terms)) >= strict)
    result = ss.check()
    if result != z3.sat:
        return dict(verdict=str(result), word_calibrations=checked)
    vv = {i:qval(ss.model(),p) for i,p in pp.items()}
    require(vv[0] == weights[1], "Initial potential mismatch")
    for i,j,terms,b in edges:
        require(vv[j] <= vv[i] + delta(terms), "Transition potential mismatch")
    for j,terms,strict in terminals:
        require(vv[j] + delta(terms) >= strict, "Terminal potential mismatch")
    return dict(verdict='certified', word_calibrations=checked,
                product_states=len(states), productive_states=len(good),
                potentials={str(i):str(v) for i,v in vv.items()})


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('k',type=int)
    ap.add_argument('--timeout',type=int,default=60)
    ap.add_argument('--expanding-only',action='store_true')
    ap.add_argument('--units',action='store_true')
    ap.add_argument('--out',required=True)
    ar = ap.parse_args()
    k = ar.k
    started = time.monotonic()
    print(json.dumps(dict(pid=os.getpid(),stage='start',states=k)),flush=True)
    ud, uf, invsize = union_control()
    if ar.units:
        ud,uf=unit_guard(ud,uf)
    base, edges, terminals, good, _ = product([[0,0]],ud,uf,ar.expanding_only)
    ss = z3.Solver()
    ss.set(timeout=ar.timeout*1000,random_seed=0)
    D = [z3.Array('D%d'%b,z3.IntSort(),z3.IntSort()) for b in (0,1)]
    W = [z3.Array('W%d'%b,z3.IntSort(),z3.RealSort()) for b in (0,1)]
    F = z3.Array('F',z3.IntSort(),z3.RealSort())
    P = z3.Array('P',z3.IntSort(),z3.RealSort())
    R = z3.Array('R',z3.IntSort(),z3.BoolSort())
    for q in range(k):
        ss.add(F[q]>=0)
        for b in (0,1):
            ss.add(D[b][q]>=0,D[b][q]<k,W[b][q]>=0)
    def idx(i,p,q):
        return i*k*k+p*k+q
    ss.add(R[idx(0,0,0)],P[idx(0,0,0)]==0)
    for i,j,_,b in edges:
        _,_,carry,seen,us,ut,ex = base[i]
        ob = (3*b+carry)&1
        for p in range(k):
            for q in range(k):
                np = D[b][p]
                # The target's initial 1 is removed just as the source's.
                nq = D[ob][q] if seen else z3.IntVal(q)
                diff = W[b][p] - (W[ob][q] if seen else 0)
                old,new = idx(i,p,q),idx(j,np,nq)
                ss.add(z3.Implies(R[old],z3.And(R[new],P[new]<=P[old]+diff)))
    for i,_,strict in terminals:
        _,_,carry,seen,us,ut,ex = base[i]
        v = 3+carry
        ob,carry = v&1,v>>1
        output = [ob]
        while carry:
            output.append(carry&1)
            carry >>= 1
        for p in range(k):
            for q in range(k):
                diff = W[1][p]
                tq = z3.IntVal(q)
                have = seen
                for bit in output:
                    if have:
                        diff -= W[bit][tq]
                        tq = D[bit][tq]
                    elif bit:
                        have = 1
                require(have, "Positive target has no first one")
                diff += F[D[1][p]]-F[tq]
                old = idx(i,p,q)
                ss.add(z3.Implies(R[old],P[old]+diff>=strict))
    print(json.dumps(dict(pid=os.getpid(),stage='solve',base_states=len(base),
                         active_base_states=len(good),assertions=len(ss.assertions()))),flush=True)
    status = ss.check()
    out = dict(k=k,expanding_only=ar.expanding_only,units=ar.units,verdict=str(status),
               seconds=time.monotonic()-started,base_states=len(base),
               active_base_states=len(good),assertions=len(ss.assertions()))
    if status==z3.sat:
        mm = ss.model()
        dt0 = [[mm.eval(D[b][q],model_completion=True).as_long() for b in (0,1)] for q in range(k)]
        ww0 = [qval(mm,W[b][q]) for q in range(k) for b in (0,1)]
        ff0 = [qval(mm,F[q]) for q in range(k)]
        # Add a real initial state consuming the removed leading 1 at cost 0
        # for the independent full-word implementation.
        dt = [[1,1]] + [[r+1 for r in row] for row in dt0]
        ww = [Fraction(0),Fraction(0)] + ww0 + [Fraction(0)] + ff0
        require(all(w>=0 for w in ww), "Negative proposed weight")
        vv = verify(dt,ww,ud,uf,ar.expanding_only)
        require(vv['verdict']=='certified', f'Uncertified proposed machine: {vv}')
        out.update(transitions=dt,weights=[str(w) for w in ww],verification=vv)
    elif status==z3.unknown:
        out['reason']=ss.reason_unknown()
    Path(ar.out).parent.mkdir(parents=True, exist_ok=True)
    Path(ar.out).write_text(json.dumps(out,indent=2))
    print(json.dumps({key:value for key,value in out.items() if key!='verification'}),flush=True)


if __name__=='__main__':
    main()
