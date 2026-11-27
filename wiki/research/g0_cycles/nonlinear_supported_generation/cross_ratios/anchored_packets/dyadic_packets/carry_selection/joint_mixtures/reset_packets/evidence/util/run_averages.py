"""First test of variable triadic/dyadic dilation on binary source packets."""
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
import json
from arithmetic import carry,disc,decode,orbit
from affine import pref
from anchors import compositions


def anchors(r):
    ans={}
    for N in (2,3,4,6,8):
        for count in (2,3):
            for ph in combinations(range(r+1),count):
                for nums in compositions(N,count):
                    t=sum(F(a,N)*F(3,2)**i for a,i in zip(nums,ph))
                    ans.setdefault(t,dict(phases=ph,nums=nums,den=N))
    return ans


def run(r,maxn):
    aa=anchors(r);tested=0;literals=0;paid=0;first_unpaid=None
    for n in range(r+1,maxn+1):
        for tail in product((1,2),repeat=n-r-1):
            w=(1,)*r+tail+(1,);D=disc(w)
            if D<=0:continue
            C=carry(w);src=pref(w)
            for t,anchor in aa.items():
                tested+=1;cc=t*C+(t-1)*D
                if cc.denominator!=1:continue
                v=decode(int(cc),n,sum(w))
                if v is None:continue
                literals+=1
                dst=[(p*t,p*(t-1)+b) for p,b in pref(v)];guards=[]
                for a,b in dst:
                    gg=[j for j,(c,d) in enumerate(src) if c>=a and (c-a)*17+d-b>0]
                    if not gg:break
                    guards.append(gg[0])
                if len(guards)==len(dst):
                    xs=orbit(w);zs=orbit(v)
                    return dict(r=r,maxn=maxn,anchors=len(aa),tested=tested,literals=literals,
                                word=w,target=v,t=str(t),anchor=anchor,guards=guards,
                                source_min=str(min(xs)),source_max=str(max(xs)),target_max=str(max(zs)))
                if first_unpaid is None:first_unpaid=dict(word=w,target=v,t=str(t),anchor=anchor)
    return dict(r=r,maxn=maxn,anchors=len(aa),tested=tested,literals=literals,found=None,first_unpaid=first_unpaid)


def main():
    rows=[]
    for r in (2,3,4):
        row=run(r,18);rows.append(row);print(json.dumps(row),flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(rows,indent=1))


if __name__=='__main__':main()
