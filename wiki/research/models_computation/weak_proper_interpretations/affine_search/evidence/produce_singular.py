"""First test of the singular mixed-mode repair, with forced rank deficiency.

F has zero last row and v_last=1. This enforces a drift component outside
the image of F. The earlier backward-recurrence exclusion does not apply.
All finite slacks and necessary norm-plateau conditions are fitted together.
Numerical failure is not a class exclusion.
"""
from pathlib import Path
import json
import time
import numpy as np
from scipy.optimize import least_squares

HERE=Path(__file__).resolve().parent
OUT=HERE/"output"
OUT.mkdir(parents=True,exist_ok=True)
rng=np.random.default_rng(8287)
started=time.monotonic()
records=[]
for d in (2,3,4):
    nf=(d-1)*d
    nc=nf+d
    ns=nc+d-1
    size=ns+d
    src=np.arange(2,65)
    dst=np.where(src%2,(3*src+1)//2,src//2)
    mm=np.arange(1,49)
    tt=3*mm+2
    limit=int(tt.max())
    delta=np.array([int(a).bit_length()-int(b).bit_length() for a,b in zip(src,dst)])
    for trial in range(12):
        x=rng.normal(0,.7,size)
        x[:nf]+=np.eye(d)[:-1].ravel()
        cache={}

        def evaluate(x):
            if "x" in cache and np.array_equal(x,cache["x"]):
                return cache["val"],cache["jac"]
            F=np.zeros((d,d))
            F[:-1]=x[:nf].reshape(d-1,d)
            c=x[nf:nc]
            v=np.r_[x[nc:ns],1.]
            dv=np.zeros((d,size))
            dv[:-1,nc:ns]=np.eye(d-1)
            z=np.zeros((limit+1,d))
            dz=np.zeros((limit+1,d,size))
            z[1]=x[ns:]
            dz[1,:,ns:]=np.eye(d)

            def linear(xx,jj):
                out=F@xx
                jout=F@jj
                for i in range(d-1):
                    jout[i,i*d:(i+1)*d]+=xx
                return out,jout

            for n in range(2,limit+1):
                if n%2:
                    z[n]=z[n//2]+v
                    dz[n]=dz[n//2]+dv
                else:
                    z[n],dz[n]=linear(z[n//2],dz[n//2])
                    z[n]+=c
                    dz[n,:,nf:nc]+=np.eye(d)
            qq=(z*z).sum(axis=1)
            dq=2*np.einsum("nd,ndk->nk",z,dz)
            sl=delta+qq[src]-qq[dst]
            ds=dq[src]-dq[dst]
            dif=z[tt]-z[mm]
            dd=dz[tt]-dz[mm]
            tail=v@v-dif@v
            dt=2*v@dv-np.einsum("md,dk->mk",dif,dv)-np.einsum("d,mdk->mk",v,dd)
            vv,jv=v.copy(),dv.copy()
            norms=[vv@vv]
            deriv=[2*vv@jv]
            for _ in range(3):
                vv,jv=linear(vv,jv)
                norms.append(vv@vv)
                deriv.append(2*vv@jv)
            normsl=norms[1]-norms[0]
            normds=deriv[1]-deriv[0]
            eq=np.array([norms[2]-norms[1],norms[3]-norms[1]])
            deq=np.array([deriv[2]-deriv[1],deriv[3]-deriv[1]])
            vals=(sl,tail,normsl,eq)
            jacs=(ds,dt,normds,deq)
            cache.update(x=x.copy(),val=vals,jac=jacs)
            return vals,jacs

        def fun(x):
            (sl,tail,normsl,eq),_=evaluate(x)
            return np.r_[np.maximum(0,.01-sl),np.maximum(0,-tail),
                          max(0,-normsl),eq,1e-5*x]

        def jac(x):
            (sl,tail,normsl,eq),(ds,dt,normds,deq)=evaluate(x)
            return np.vstack([-ds*(sl<.01)[:,None],-dt*(tail<0)[:,None],
                              -normds*(normsl<0),deq,1e-5*np.eye(size)])

        fit=least_squares(fun,x,jac=jac,bounds=(-12,12),max_nfev=900,
                          ftol=1e-10,xtol=1e-10,gtol=1e-10)
        (sl,tail,normsl,eq),_=evaluate(fit.x)
        rec=dict(dimension=d,trial=trial,min_slack=float(sl.min()),
                 min_tail=float(tail.min()),norm_even=float(normsl),
                 max_plateau_error=float(np.abs(eq).max()),nfev=int(fit.nfev),
                 parameters=fit.x.tolist())
        records.append(rec)
        print(json.dumps({k:v for k,v in rec.items() if k!="parameters"}),flush=True)

summary=dict(attempts=len(records),seconds=time.monotonic()-started,
             successes=sum(r["min_slack"]>=0 and r["min_tail"]>=0
                           and r["norm_even"]>=0 and r["max_plateau_error"]<1e-9
                           for r in records),
             scope="Finite numerical first test; no exact infeasibility or invariant certificate.")
(OUT/"singular_translation_fit.json").write_text(json.dumps(dict(summary=summary,records=records),indent=1))
print(json.dumps(summary),flush=True)
