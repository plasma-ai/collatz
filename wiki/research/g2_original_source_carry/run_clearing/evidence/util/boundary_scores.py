"""First finite test of charging complete odd runs across state boundaries.

It certifies only bursts closed inside the prescribed word. No last-word
boundary is called a bound on the unseen future.
"""
from original_sources import F,OUT,req,fullD
from depth_countertests import rational_depth
import json

data=json.loads((OUT/'growing_guards.json').read_text())
w=data['output'];rows=data['runs'];starts=[];cur=42;refs=[]
for i,row in enumerate(rows):
    starts.append(cur)
    sg=-1 if i%2==0 else 1;q=-row['e']
    AA=F(row['shadow'])-sg*F(1,3**q)
    req(AA.denominator==1 and AA>=0,'retained integer plus signed unit reference')
    ref=rational_depth(int(AA),q,sg);refs.append(ref)
    part=w[cur:cur+3*row['r']]
    req('0' in part,'every tested run separates cross-boundary bursts')
    cur+=3*row['r']
req(cur==len(w),'all run clocks')
boundary=[]
for b in starts[1:]:
    l=0;r=0
    while b-l-1>=0 and w[b-l-1]=='1':l+=1
    while b+r<len(w) and w[b+r]=='1':r+=1
    boundary.append(dict(clock=b,left=l,right=r,closed=b+r<len(w)))
checks=[]
for i,row in enumerate(rows):
    c=row['source_clock'];cert=fullD(row['A']+1)
    for j in range(i+1,len(rows)):
        cert=max(cert,refs[j]['D']-2*(starts[j]-c))
    for b in boundary:
        if b['clock']>=c and b['closed']:
            start=max(c,b['clock']-b['left']);end=b['clock']+b['right']
            cert=max(cert,3*(end-start)-2*(start-c))
    finite=0
    for t in range(c,len(w)):
        end=t
        while end<len(w) and w[end]=='1':end+=1
        if end<len(w):finite=max(finite,3*(end-t)-2*(t-c))
    req(finite<=cert,'finite boundary charge covers every closed burst')
    checks.append(dict(j=i+1,closed_burst_max=finite,finite_certificate=cert,
                       actual_full_D=row['source_full_D']))
res=dict(boundaries=boundary,reference_depths=refs,checks=checks,
         scope='Only bursts closed in the prescribed finite word; actual full D is separately computed.')
(OUT/'boundary_scores.json').write_text(json.dumps(res,indent=2)+'\n')
print('boundary tests',len(boundary),'max crossing run',max(b['left']+b['right'] for b in boundary))
print(checks)
