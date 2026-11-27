"""One specified affine template, not a boundary-graph census."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
from arithmetic import carry, disc, decode, orbit, need
from affine import pref

P,C,Q=47,23,24


def examine(w):
    D=disc(w);raw=P*carry(w)+C*D
    if raw%Q:return dict(word=w,status='nonintegral_carry',raw=raw)
    c=raw//Q;v=decode(c,len(w),sum(w))
    if v is None:return dict(word=w,status='nonliteral',carry=c,D=D)
    src=pref(w);dst=[(p*F(P,Q),p*F(C,Q)+t) for p,t in pref(v)]
    guards=[]
    for a,b in dst:
        good=[]
        for j,(aa,bb) in enumerate(src):
            if aa>=a and (aa-a)*17+bb-b>0:good.append(j)
        if not good:return dict(word=w,target=v,status='peak_unpaid',carry=c,D=D)
        guards.append(good[0])
    need(len(w)==len(v) and sum(w)==sum(v), 'clocks')
    return dict(word=w,target=v,status='guarded',carry=c,D=D,guards=guards)


def main():
    out={}
    for name,alphabet,maxlen in [('binary',(1,2),16),('ternary',(1,2,3),11)]:
        counts={};first={};good=[]
        for n in range(4,maxlen+1):
            for tail in product(alphabet,repeat=n-3):
                w=(1,1,1)+tail
                if w[-1]%2==0 or disc(w)<=0:continue
                r=examine(w);s=r['status'];counts[s]=counts.get(s,0)+1
                first.setdefault(s,r)
                if s=='guarded' and len(good)<12:good.append(r)
        out[name]=dict(maxlen=maxlen,counts=counts,first=first,first_guarded=good)
    out['short_core']=examine(tuple(map(int,'111312123')))
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(out,indent=1))
    print(json.dumps(out,indent=1))


if __name__=='__main__':main()
