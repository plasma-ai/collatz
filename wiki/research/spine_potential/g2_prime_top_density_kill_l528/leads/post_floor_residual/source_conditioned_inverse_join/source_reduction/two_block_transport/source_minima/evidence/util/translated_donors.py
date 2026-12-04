"""One-sided completion tests, allowing unequal intermediate odd counts.

The initial comparison m=n-d has slope 1. A global completion minimizer
chosen least by its integer height is contradicted even by L(m)=L(n).
For a finite word the sign of L_t(m)-L_t(n) is cylinder-independent.
"""
from itertools import product
from fractions import Fraction as F
from arithmetic import source,T,require


def screen(max_blocks=12):
    ds=(2,4,6,8,16,32,64,128,256)
    failures={}; first_portfolio_fail=None; cases=0; survivors={d:0 for d in ds}
    for bits in product("01",repeat=max_blocks-3):
        W="000"+"".join(bits)
        n=source(W)
        success=[]
        for d in ds:
            m=n-d
            require(m>0,"physical donor")
            x=n;y=m;O=P=0;first=None
            for t in range(3*max_blocks):
                O+=x%2;P+=y%2;x=T(x);y=T(y)
                if y*3**O>x*3**P:
                    first=dict(t=t+1,x=x,y=y,O=O,P=P,
                               original_completion=str(F(x*2**(t+1),3**O)),
                               donor_completion=str(F(y*2**(t+1),3**P)))
                    break
            if first is None:
                success.append(d);survivors[d]+=1
            else:
                failures.setdefault(d,dict(n=n,m=m,blocks=W,first_failure=first))
        cases+=1
        if not success and first_portfolio_fail is None:
            first_portfolio_fail=dict(n=n,blocks=W)
    return dict(blocks=max_blocks,cases=cases,offsets=list(ds),
                successes_per_offset=survivors,first_failures=failures,
                first_portfolio_failure=first_portfolio_fail)
