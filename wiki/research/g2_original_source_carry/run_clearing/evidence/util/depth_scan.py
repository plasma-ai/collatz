"""First larger test of a rational-depth replacement, never a theorem."""
from depth_countertests import rational_depth
from original_sources import OUT
import json

rows=[];bad=[]
for A,cap in ((0,4096),(1,4096),(2,4096),(3,1024),(6,1024),(24,1024),(412,1024)):
    top=None;worst=None
    for q in range(1,cap+1):
        for sgn in (-1,1):
            r=rational_depth(A,q,sgn)
            # A deliberately explicit candidate; a failure is retained, not hidden.
            allowance=3*q.bit_length()+3*(A+1).bit_length()+6
            r['candidate_allowance']=allowance
            if r['D']>allowance:bad.append(r)
            if top is None or r['D']>top['D']:top=r
            if worst is None or r['D']-allowance>worst['D']-worst['candidate_allowance']:worst=r
    rows.append(dict(anchor=A,cap=cap,largest_depth=top,smallest_margin=worst))
    print('done',A,cap,'peak',top,flush=True)
(OUT/'depth_scan.json').write_text(json.dumps(dict(rows=rows,failures=bad),indent=2)+'\n')
print('candidate failures',len(bad),bad[:5])
