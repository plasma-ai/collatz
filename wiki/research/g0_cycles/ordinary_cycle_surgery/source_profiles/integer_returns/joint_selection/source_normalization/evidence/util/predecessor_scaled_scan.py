"""All inverse heights near source phases, without materializing the fibres."""
from __future__ import annotations
import bisect
import json
import sys
from fractions import Fraction
from quotient_graph_probe import HERE, OUTPUT, source, require
from nonbinary_predecessor_probe import retract, step

sys.set_int_max_str_digits(0)


def scan(w):
    c,xs,D=source(w)
    base=[];levels=[]
    for x in xs:
        r,a,k=retract(x,c)
        require(r>c,'all minimal predecessors above the base')
        base.append(3*x+c);levels.append(k)
    require(min(base)>100*c,'relative window bound')
    B=max(y.bit_length() for y in base)
    norms=[(B-y.bit_length())//2 for y in base]
    aligned=[y << (2*n) for y,n in zip(base,norms)]
    require(all((1 << (B-2)) <= y < (1 << B) for y in aligned),'one factor-four band')
    copies=sorted((y << (2*s),i,s) for i,y in enumerate(aligned) for s in range(3))
    keys=[r[0] for r in copies]
    off=[];exact=0;examined=0
    for j,(y,n) in enumerate(zip(aligned,norms)):
        target=4*y;radius=(24*c) << (2*n)
        lo=bisect.bisect_right(keys,target-radius)
        hi=bisect.bisect_left(keys,target+radius)
        for _,i,s in copies[lo:hi]:
            ell=norms[i]-n+s-1
            if ell < -levels[i]:continue
            z=(base[i] << (2*ell)) if ell>=0 else base[i] >> (-2*ell)
            require((z-c)%3==0,'paid inverse candidate')
            z=(z-c)//3
            if z<=c:continue
            require(abs(z-xs[j])<2*c,'interval query fidelity')
            require(step(z,c)[0]==xs[(i+1)%len(xs)],'literal inverse candidate')
            examined+=1
            if z==xs[j]:
                require(i==j and ell==0,'cycle injectivity')
                exact+=1
            else:
                off.append(dict(source=i,target=j,height=ell,error_ratio=str(Fraction(z-xs[j],c))))
    # Count the full finite family relevant to such a near return, without storing it.
    ceiling=3*max(xs)+7*c
    total=0
    for x in xs:
        r,a,k=retract(x,c)
        p=3*r+c
        t=max(0,(ceiling.bit_length()-p.bit_length())//2)
        while t>=0 and p << (2*t) >= ceiling:t-=1
        while p << (2*(t+1)) < ceiling:t+=1
        total+=max(0,t+1)
    require(exact==len(xs),'every original source phase is retained')
    return dict(K=len(w),A=sum(w),G=D//c,source_bits=B,
                full_bounded_predecessor_count=total,
                scaled_copies=len(copies),examined_window_candidates=examined,
                exact_original_phases=exact,off_source_near_candidates=off)


def main():
    outputs=[]
    for name in ['nonbinary_predecessor_word.json','quotient_large_control_word.json']:
        w=json.loads((HERE/name).read_text())['word']
        r=scan(w)|{'input':name}
        outputs.append(r)
        print({k:v for k,v in r.items() if k!='off_source_near_candidates'},flush=True)
        print('off-source near count',len(r['off_source_near_candidates']),flush=True)
    prior=json.loads((OUTPUT / "nonbinary_predecessor_repair.json").read_text())
    require(outputs[0]['full_bounded_predecessor_count']==prior['bounded_seeds'], 'independent direct count')
    require(len(outputs[0]['off_source_near_candidates'])==len(prior['near_off_seeds']), 'independent direct scan')
    (OUTPUT / "predecessor_scaled_scan_result.json").write_text(json.dumps(outputs,indent=2)+'\n')


if __name__=='__main__':main()
