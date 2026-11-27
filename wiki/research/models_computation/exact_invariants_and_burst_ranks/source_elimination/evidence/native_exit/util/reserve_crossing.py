"""Complete finite E-budget after a compressed native negative-five inverse run."""
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
import json,sys
from core import need,val
from runtime import OUT
tag=''
if len(sys.argv)>1:
    tag='_'+sys.argv[1]
    data=next(row for row in json.loads((OUT/'exit_panel.json').read_text()) if row['exit']==sys.argv[1])
else:
    data=json.loads((OUT/'symbolic_source.json').read_text())
N=data['N'];A=data['A']
need(N%3==0 and A==2*N//3+2 and A%2==0,'exact original exponent relation')
# Z=2^N. Actual original R=(2^36 Z+17*2^30)/3^23-4.
ra,rb,rd=2**36,17*2**30-4*3**23,3**23

def sign_aff(a,b):
    if a==0:return (b>0)-(b<0)
    need(N>abs(b).bit_length()+2,'leading sign exact at the actual huge N')
    return (a>0)-(a<0)

def compare(X,Y):
    a,b,d=X;c,e,f=Y
    return sign_aff(a*f-c*d,b*f-e*d)

@lru_cache(None)
def powmod(d):return pow(2,N,d)

def div3(a,b,d):
    return (a*powmod(3*d)+b)%(3*d)==0

def can(a,b,d):
    need((a*powmod(d)+b)%d==0,'actual integral affine source')
    return b%2==0 and not div3(a,b,d)

@lru_cache(None)
def best(e,a,b,d):
    hit=((a,b,d),'') if can(a,b,d) else None
    prefix=''
    while True:
        if can(a,b,d) and (hit is None or compare((a,b,d),hit[0])<0):
            hit=((a,b,d),prefix)
        if e:
            r=best(e-1,2*a,2*b-d,d)
            if r is not None and (hit is None or compare(r[0],hit[0])<0):
                hit=(r[0],prefix+'E'+r[1])
        if not div3(a,b,d):return hit
        a,b,d=2*a,2*b,3*d;prefix+='O'

rows=[]
for budget in range(21):
    r=best(budget,4,-4,1)
    row={'budget':budget,'best':r,'paid':r is not None and compare(r[0],(ra,rb,rd))<0,
         'states':best.cache_info().currsize}
    rows.append(row);print(json.dumps(row),flush=True)
    if row['paid']:break
out=dict(N=N,A=A,original=[ra,rb,rd],start=[4,-4,1],rows=rows)
(OUT/('reserve_crossing'+tag+'.json')).write_text(json.dumps(out,indent=2)+'\n')
need(len(rows)==21 and not any(r["paid"] for r in rows),"complete twenty-budget failure")
need(all(compare(r["best"][0],(ra,rb,rd))==0 for r in rows[11:]),"minimum is original from budget11")
