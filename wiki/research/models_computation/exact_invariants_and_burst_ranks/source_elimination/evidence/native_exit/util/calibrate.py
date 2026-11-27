from pathlib import Path
import json
from core import inv,minimum,trace,need,T

from runtime import OUT
rows=[]
for R,t0,expected in [(1820,46,(57,1052)),(28,16,(59,16))]:
    states,word=trace(R-1,expected[0]+1)
    found=None
    for t in range(t0,expected[0]+1):
        for d in range(9):
            q,w=minimum(d,states[t]+1)
            if q is not None and q<R:
                rec=inv(states[t]+1,w)
                need(rec['Q']==q,'minimum witness')
                found=dict(R=R,t=t,y=states[t],budget=d,**rec,
                           source_word=word[:t],donor_word=w[::-1])
                break
        if found:break
    need(found is not None and found['t']==expected[0],'known first clock recovered')
    rows.append(found)
    minimum.cache_clear()
known=inv(5691,'EEOOOOEOOOOOEOO')
need(known['Q']==1052,'known donor')
need(inv(168,'EEOEOOOOEOOO')['Q']==104,'separated-block regression')
for R in (28,1820):
    for H in range(2,301):
        for w in ('E','O'):
            if w=='O' and H%3:continue
            r=inv(H,w);S=R-H
            rhs=2*S-(R-1) if w=='E' else 2*S+R
            need(r['d']*R-r['a']*H+r['b']==rhs,'slack recurrence')
result=dict(calibrations=rows,known=known)
(OUT/'calibration.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
