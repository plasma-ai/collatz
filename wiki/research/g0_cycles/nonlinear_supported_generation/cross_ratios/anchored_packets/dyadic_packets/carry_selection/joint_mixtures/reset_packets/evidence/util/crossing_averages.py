"""Fixed affine anchors crossing an exponent-2 step; binary packet first test."""
from fractions import Fraction as F
from itertools import combinations,product
from pathlib import Path
import json
from arithmetic import carry,disc,decode,orbit
from affine import pref
from anchors import compositions


def anchors(pre):
    pp=pref(pre);ans={}
    for N in (2,3,4,6,8):
        for r in (2,3):
            for ph in combinations(range(len(pp)),r):
                for nums in compositions(N,r):
                    a=sum(F(t,N)*pp[i][0] for t,i in zip(nums,ph))
                    b=sum(F(t,N)*pp[i][1] for t,i in zip(nums,ph))
                    ans.setdefault((a,b),dict(phases=ph,nums=nums,den=N))
    return ans


def run(pre,maxn):
    aa=anchors(pre);tested=0;literals=0;nonrotation=0;first_unpaid=None
    for n in range(len(pre)+1,maxn+1):
        for tail in product((1,2),repeat=n-len(pre)):
            w=pre+tail;D=disc(w)
            if D<=0:continue
            C=carry(w);src=pref(w)
            rots={w[i:]+w[:i] for i in range(len(w))}
            for (p,q),anchor in aa.items():
                tested+=1;cc=p*C+q*D
                if cc.denominator!=1:continue
                v=decode(int(cc),n,sum(w))
                if v is None:continue
                literals+=1
                if v in rots:continue
                nonrotation+=1
                dst=[(a*p,a*q+b) for a,b in pref(v)];guards=[]
                for a,b in dst:
                    gg=[j for j,(c,d) in enumerate(src) if c>=a and (c-a)*17+d-b>0]
                    if not gg:break
                    guards.append(gg[0])
                if len(guards)==len(dst):
                    xs=orbit(w);zs=orbit(v)
                    return dict(prefix=pre,maxn=maxn,anchors=len(aa),tested=tested,literals=literals,
                                nonrotation=nonrotation,word=w,target=v,H=list(map(str,(p,q))),anchor=anchor,
                                guards=guards,source_min=str(min(xs)),source_max=str(max(xs)),target_max=str(max(zs)))
                if first_unpaid is None:first_unpaid=dict(word=w,target=v,H=list(map(str,(p,q))),anchor=anchor)
    return dict(prefix=pre,maxn=maxn,anchors=len(aa),tested=tested,literals=literals,
                nonrotation=nonrotation,found=None,first_unpaid=first_unpaid)


def main():
    rows=[]
    for pre in ((1,2),(1,1,2),(1,2,2)):
        row=run(pre,16);rows.append(row);print(json.dumps(row),flush=True)
    (Path(__file__).resolve().parents[1] / 'output' / (Path(__file__).stem + '.json')).write_text(json.dumps(rows,indent=1))


if __name__=='__main__':main()
