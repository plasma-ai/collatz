"""Complete inverse search before, rather than after, consuming ternary reserve."""
from pathlib import Path
from functools import lru_cache
import json
from core import need
from runtime import OUT
row=next(r for r in json.loads((OUT/'exit_panel.json').read_text()) if r['exit']=='010')
N,A=row['N'],row['A'];rows=[]
for m in (1,2,3,4,6,8):
    # X=2^(N-3m), source H=4*9^m X-4; original R=(2^(36+3m)X+rb)/rd.
    NN=N-3*m;ra,rb,rd=2**(36+3*m),17*2**30-4*3**23,3**23
    @lru_cache(None)
    def pm(d):return pow(2,NN,d)
    def d3(a,b,d):return (a*pm(3*d)+b)%(3*d)==0
    def can(a,b,d):
        need((a*pm(d)+b)%d==0,'native affine integer')
        return b%2==0 and not d3(a,b,d)
    def less(X,Y):
        a,b,d=X;c,e,f=Y;aa,bb=a*f-c*d,b*f-e*d
        need(NN>abs(bb).bit_length()+2,'exact leading coefficient comparison')
        return aa<0 or (aa==0 and bb<0)
    @lru_cache(None)
    def best(e,a,b,d):
        ans=((a,b,d),'') if can(a,b,d) else None;prefix=''
        while True:
            if can(a,b,d) and (ans is None or less((a,b,d),ans[0])):ans=((a,b,d),prefix)
            if e:
                z=best(e-1,2*a,2*b-d,d)
                if z is not None and (ans is None or less(z[0],ans[0])):ans=(z[0],prefix+'E'+z[1])
            if not d3(a,b,d):return ans
            a,b,d=2*a,2*b,3*d;prefix+='O'
    budget=m+12
    z=best(budget,4*9**m,-4,1)
    result=dict(remaining_cycles=m,E_budget=budget,minimum=z,
                original=[ra,rb,rd],paid=less(z[0],(ra,rb,rd)),states=best.cache_info().currsize)
    za,zb,zd=z[0]
    result['equal_original']=(za*rd==ra*zd and zb*rd==rb*zd)
    rows.append(result);print(json.dumps(result),flush=True)
    if result['paid']:break
out=dict(j=row['j'],N=N,A=A,rows=rows)
(OUT/'interrupted_compression.json').write_text(json.dumps(out,indent=2)+'\n')
need(all(r["equal_original"] and not r["paid"] for r in rows),"all six interrupted minima equal original")
