"""Complete-window affine fits with necessary infinite-tail inequalities.

This is exploratory numerical synthesis, never an infeasibility proof.
Every saved positive fit is rationalized and checked on its entire finite
window, its tail tests, and a larger literal window.
"""
from pathlib import Path
from fractions import Fraction as Q
import json
import time
import numpy as np
from scipy.optimize import least_squares

HERE = Path(__file__).resolve().parent
OUT=HERE/"output"
OUT.mkdir(parents=True,exist_ok=True)
rng = np.random.default_rng(8285)
started = time.monotonic()
records = []
candidates = []


def run(kind, d, mu, trials=8):
    # Parameters F, c0, c1 (expanding only), s. T is held exact.
    T = np.eye(d) if kind == "translation" else np.diag([mu] + [-.5]*(d-1))
    size = d*d + (2 if kind == "translation" else 3)*d
    c1fixed = np.eye(d)[0]
    for trial in range(trials):
        if time.monotonic()-started > 180:
            return
        window, tail_m = 64, 48
        src = np.arange(2, window+1)
        dst = np.where(src % 2, (3*src+1)//2, src//2)
        mm = np.arange(1, tail_m+1)
        tt = 3*mm+2
        limit = max(int(dst.max()), int(tt.max()))
        delta = np.array([int(a).bit_length()-int(b).bit_length()
                          for a, b in zip(src, dst)])
        v = np.r_[(np.eye(d)+rng.normal(0,.4,(d,d))).ravel(),
                  rng.normal(0,.6,size-d*d)]
        cache = {}

        def evaluate(x):
            if "x" in cache and np.array_equal(x,cache["x"]):
                return cache["sl"],cache["ds"],cache["tail"],cache["dt"]
            F = x[:d*d].reshape(d,d)
            c0 = x[d*d:d*d+d]
            c1 = c1fixed if kind == "translation" else x[d*d+d:d*d+2*d]
            z = np.zeros((limit+1,d))
            jac = np.zeros((limit+1,d,size))
            z[1] = x[-d:]
            jac[1,:,-d:] = np.eye(d)
            for n in range(2,limit+1):
                p = n//2
                A, c = (T,c1) if n%2 else (F,c0)
                z[n] = A@z[p]+c
                jac[n] = A@jac[p]
                if not n%2:
                    for i in range(d):
                        jac[n,i,i*d:(i+1)*d] += z[p]
                        jac[n,i,d*d+i] += 1
                elif kind != "translation":
                    for i in range(d):
                        jac[n,i,d*d+d+i] += 1
            qq = (z*z).sum(axis=1)
            dq = 2*np.einsum("nd,ndk->nk",z,jac)
            sl = delta+qq[src]-qq[dst]
            ds = dq[src]-dq[dst]
            if kind == "translation":
                tail = 1+z[mm,0]-z[tt,0]
                dt = jac[mm,0]-jac[tt,0]
            else:
                u = z[:,0]+c1[0]/(mu-1)
                du = jac[:,0].copy()
                du[:,d*d+d] += 1/(mu-1)
                tail = mu*mu*u[mm]**2-u[tt]**2
                dt = 2*mu*mu*u[mm,None]*du[mm]-2*u[tt,None]*du[tt]
            cache.update(x=x.copy(),sl=sl,ds=ds,tail=tail,dt=dt)
            return sl,ds,tail,dt

        def fun(x):
            sl,ds,tail,dt = evaluate(x)
            return np.r_[np.maximum(0,.01-sl), np.maximum(0,-tail), 1e-5*x]

        def jac(x):
            sl,ds,tail,dt = evaluate(x)
            return np.vstack([-ds*(sl<.01)[:,None],-dt*(tail<0)[:,None],
                              1e-5*np.eye(size)])

        fit = least_squares(fun,v,jac=jac,bounds=(-10,10),max_nfev=500,
                            ftol=1e-9,xtol=1e-9,gtol=1e-9)
        sl,ds,tail,dt = evaluate(fit.x)
        rec = dict(kind=kind,dimension=d,mu=mu,trial=trial,
                   literal_window=window,tail_prefix_limit=tail_m,
                   min_slack=float(sl.min()),min_tail=float(tail.min()),
                   nfev=int(fit.nfev),parameters=fit.x.tolist())
        records.append(rec)
        print(json.dumps({k:v for k,v in rec.items() if k!="parameters"}),flush=True)
        if sl.min()>.001 and tail.min()>-1e-8:
            vals = [Q(float(a)).limit_denominator(10**6) for a in fit.x]
            F = [vals[i*d:(i+1)*d] for i in range(d)]
            c0 = vals[d*d:d*d+d]
            c1 = [Q(int(i==0)) for i in range(d)] if kind=="translation" else vals[d*d+d:d*d+2*d]
            tq = [[Q(str(T[i,j])) for j in range(d)] for i in range(d)]
            state = {1:vals[-d:]}

            def z(n):
                if n not in state:
                    p = z(n//2)
                    A,c = (tq,c1) if n%2 else (F,c0)
                    state[n] = [sum(a*b for a,b in zip(row,p))+cc for row,cc in zip(A,c)]
                return state[n]

            def w(n):
                return n.bit_length()-1+sum(a*a for a in z(n))

            def ts(m):
                if kind=="translation":
                    return 1+z(m)[0]-z(3*m+2)[0]
                u=z(m)[0]+c1[0]/(Q(str(mu))-1)
                vv=z(3*m+2)[0]+c1[0]/(Q(str(mu))-1)
                return Q(str(mu))**2*u*u-vv*vv

            exact = all(w(int(a))>=w(int(b)) for a,b in zip(src,dst))
            exact_tail = all(ts(m)>=0 for m in range(1,tail_m+1))
            literal_failure = next((n for n in range(2,4097)
                                    if w(n)<w(n//2 if n%2==0 else (3*n+1)//2)),None)
            tail_failure = next((m for m in range(1,4097) if ts(m)<0),None)
            candidates.append(dict(record=len(records)-1,parameters=list(map(str,vals)),
                                   finite_exact=exact,tail_exact=exact_tail,
                                   first_literal_failure=literal_failure,
                                   first_tail_failure=tail_failure))
            print("exact",json.dumps(candidates[-1]),flush=True)


for d in (2,3):
    run("translation",d,1,6)
    for mu in (1.1,1.5,2.0):
        run("expanding",d,mu,4)

summary = dict(attempts=len(records),rational_fits=len(candidates),
               seconds=time.monotonic()-started,
               scope="Finite numerical search with exact postchecks only; no class exclusion or invariant sets.")
(OUT/"tail_filtered_fit.json").write_text(json.dumps(dict(summary=summary,records=records,candidates=candidates),indent=1))
print(json.dumps(summary),flush=True)
