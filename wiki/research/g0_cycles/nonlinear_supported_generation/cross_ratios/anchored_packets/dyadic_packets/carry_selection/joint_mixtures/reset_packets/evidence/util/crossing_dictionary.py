"""A single crossing anchor with a shared look-ahead guard at every join."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from arithmetic import carry,disc,decode,orbit
from affine import pref

H=(F(39,32),F(19,32));PRE=(1,2,2)


def examine(w):
    p,q=H;D=disc(w);cc=p*carry(w)+q*D
    if cc.denominator!=1:return None
    v=decode(int(cc),len(w),sum(w))
    if v is None:return None
    src=pref(w+PRE);dst=[(a*p,a*q+b) for a,b in pref(v)];guards=[]
    for a,b in dst:
        gg=[j for j,(c,d) in enumerate(src) if c>=a and (c-a)*17+d-b>0]
        if not gg:return dict(word=w,target=v,status='peak_unpaid',D=D)
        guards.append(gg[0])
    return dict(word=w,target=v,status='guarded',D=D,guards=guards)


def main():
    counts={};first={};primitive=[]
    for n in range(3,17):
        for tail in product((1,2),repeat=n-3):
            w=PRE+tail;r=examine(w)
            if r is None:continue
            sign='positive' if r['D']>0 else 'negative'
            key=r['status']+'_'+sign;counts[key]=counts.get(key,0)+1;first.setdefault(key,r)
            if r['status']=='guarded' and len(primitive)<25:primitive.append(r)
    out=dict(H=list(map(str,H)),prefix=PRE,maxn=16,counts=counts,first=first,first_guarded=primitive)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=1));print(json.dumps(out,indent=1))


if __name__=='__main__':main()
