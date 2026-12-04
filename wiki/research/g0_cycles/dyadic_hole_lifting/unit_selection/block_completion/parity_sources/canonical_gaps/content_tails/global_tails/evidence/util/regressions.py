"""Replay the non-shared-label top deletion and exact control cycles."""
import json
from window_probe import ASSETS, OUTPUT, build, triangle, analyze, strip, need

w=json.loads((ASSETS/'word_15601_1.json').read_text())
D,n,h=build(w)
A=[0]
for a in w:
    A.append(A[-1]+a)
E=sum(w)
mc=(len(w)-1)//2-(E-(E%6 or 6))//6
rows=[]
for labs in ([22,40,43],[6,34,50]):
    v,tri=triangle(n,h,labs)
    z=sum(c*n[t] for t,c in v)
    rows.append((strip(z),v,z,tri))
res=analyze(w,D,n,h,A,mc,rows)
need(res['shared_labels']==0,'all six labels are distinct')
need(res['theta']=='8/27','largest-term deletion without shared labels')
need(0<abs(rows[0][0]-rows[1][0])<2*D,'exact actual close norm gap')
need(any(r['constant']!='0' for r in res['deleted']),'deleted affine constant is nonzero')

cycles=[]
for q,c,start in [(3,-1,5),(3,-1,17),(5,1,13),(5,1,17)]:
    x=start
    seen=[]
    while x not in seen:
        seen.append(x)
        z=q*x+c
        need(z>0,'positive control state')
        while z%2==0:
            z//=2
        x=z
    need(x==start,'control returns to prescribed start')
    cycles.append(dict(q=q,c=c,states=seen))

out=dict(nonshared_top_loss=res,control_cycles=cycles)
(OUTPUT/'regressions.json').write_text(json.dumps(out,indent=1))
print(json.dumps(out),flush=True)
