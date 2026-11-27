"""First test of cumulative old-source transport; existing input depths only."""
from .energy import F,M,root_interval,endpoints,step,check
import json

def theta(row,n):
    m,x,o=row
    return F(x*2**n,3**o)

def main():
    for n in range(15):
        rows=endpoints(range(2,3*2**n,3),n)
        old2=step(step(rows))
        prior={m:root_interval(o,n) for m,x,o in rows}
        after={m:root_interval(o,n+2) for m,x,o in old2}
        sl=su=0;bad=[]
        for row in sorted(rows,key=lambda z:theta(z,n)):
            m,x,o=row
            sl+=after[m][0]-prior[m][1];su+=after[m][1]-prior[m][0]
            if sl>0 and not bad:
                bad=[m,str(theta(row,n)),str(F(sl,M)),str(F(su,M))]
        events={}
        for rows_,dep,sign in ((rows,n,-1),(old2,n+2,1)):
            for row in rows_:
                m,x,o=row
                lo,hi=root_interval(o,dep)
                point=theta(row,dep)
                dl,du=events.setdefault(point,[0,0])
                events[point]=[dl+(lo if sign==1 else -hi),du+(hi if sign==1 else -lo)]
        sl=su=0;badactual=[];peak=(F(0),F(0))
        for point,(dl,du) in sorted(events.items()):
            sl+=dl;su+=du
            if sl>0 and not badactual:
                badactual=[str(point),str(F(sl,M)),str(F(su,M))]
            peak=max(peak,(F(sl,M)/point,F(su,M)/point))
        if n==13:
            check(bad[0]==41 and F(bad[2])>F(1,100), 'frozen cumulative counterexample')
            check(bad[1] == '843776/19683', 'literal frozen cumulative cut')
            cut = F(843776,19683)
            whole_cut = [m for m,x,o in rows if F(x*2**n,3**o) <= cut]
            lower = sum(after[m][0]-prior[m][1] for m in whole_cut)
            check(F(lower,M) > F(1,100), 'whole frozen cut including tied phases')
        if n==14:
            check(badactual[0]=='22937600/531441' and F(badactual[1])>F(17,100),
                  'actual carried cumulative counterexample')
        print(json.dumps(dict(n=n,frozen_first_positive=bad,actual_first_positive=badactual,positive_scaled_max=[str(x) for x in peak])),flush=True)
