"""Test aligned collapse and the exact obstruction to reusing content truncation.

The constructed aligned zero-sum form is not claimed to be canonical.
"""
import json
from pathlib import Path
from math import lcm,gcd
from functools import reduce
from transport_checks import Source,Q,Z,need,tail,form,gi

HERE=Path(__file__).resolve().parents[1] / 'output'
ASSETS=HERE.parent / 'assets'
HERE.mkdir(exist_ok=True)


def normalize(src,labels,coeff):
    n=sum(coeff[i]*src.nums[i] for i in labels)
    need(n!=0,'nonzero aligned example')
    s=int(abs(n).bit_scan1());t=0;rem=abs(n)>>s
    while rem%3==0:rem//=3;t+=1
    u=Q(1 if n>0 else -1,(Z(1)<<s)*Z(3)**t)
    return dict(labels=labels,coeff=coeff,s=s,t=t,u=u,value=Q(rem,src.D))


def main():
    d=json.loads((ASSETS/'actual_sign_input.json').read_text())
    src=Source(d['word']);labels=(260,280,300)
    C=[tail(src,i) for i in labels]
    raw=[C[1]-C[2],C[2]-C[0],C[0]-C[1]]
    den=lcm(*(int(v.denominator) for v in raw))
    cs=[int(v*den) for v in raw];gg=reduce(gcd,cs)
    cs=[Z(c//gg) for c in cs];cf=dict(zip(labels,cs))
    f=normalize(src,labels,cf)
    need(sum(cs)==0 and sum(c*tail(src,i) for i,c in cf.items())==0,'backward aligned zero-sum form')
    x0=Q(src.nums[0],src.D)
    n=f['value']/x0
    need(n.denominator==1 and n>0 and n.numerator%2 and n.numerator%3,'aligned norm is n*x0, n positive and prime to six')
    g=form(src,(20,21,23))
    gam={i:-g['u']*c for i,c in g['coeff'].items()}
    gam[0]=gam.get(0,Q(0))+n
    lam=sum(c*src.mu(0,i) for i,c in gam.items())
    upper=sum(c*src.mu(0,i) for i,c in gam.items() if i!=0)
    w0=src.P*lam+upper/3
    rhs=-sum(c*tail(src,i) for i,c in gam.items() if i!=0)
    need(f['value']-g['value']-src.F0*w0==rhs,'collapsed aligned coefficient disappears from GI constants')
    actual=form(src,labels)
    is_canonical=(actual is not None and (actual['coeff']==cf or actual['coeff']=={i:-c for i,c in cf.items()}))
    out=dict(labels=labels,coefficients={str(i):str(c) for i,c in cf.items()},
             actual_unit=str(f['u']),contents=[f['s'],f['t']],n=str(n),
             canonical=is_canonical,second_labels=list(g['labels']),
             scope='aligned-collapse identity only; constructed first form is not supplied as an original canonical member')
    (HERE/'aligned_collapse_checks_results.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':main()
