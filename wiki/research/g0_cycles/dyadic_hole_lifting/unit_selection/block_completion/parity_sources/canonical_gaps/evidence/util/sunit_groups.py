"""Actual five gap recipes: cyclic short cuts, exact monomial reduction and two-sign-group heights."""
from pathlib import Path
import json,sys,math
from fractions import Fraction as F
import gmpy2 as g
from gmpy2 import mpz,mpq
sys.path.insert(0,str(Path(__file__).resolve().parent))
from branch_census import src,need,BASE,OUT
from forms import canonical,val,strip
cases=json.loads((BASE/'assets/gap_witnesses.json').read_text());out=[]
for case in cases:
    K,E,seed=case['K'],case['E'],case['seed'];s=src(K,E,seed,80);w=s['w'];D=s['D'];ns={i:x for i,x in enumerate(s['n'])};hs={i:x for i,x in enumerate(s['h'])}
    z=ns[0]
    for i in range(K-1,K-5,-1):
        z=((mpz(1)<<w[i])*z-D)//3;ns[i]=z;h=z.bit_length()-D.bit_length()
        if (z<D<<h) if h>=0 else (z<<-h<D):h-=1
        hs[i]=h
    ss={'n':ns,'h':hs};labs=[case['first'],case['second']];cs=[canonical(ss,x) for x in labs]
    T=[sum((c*ns[t] for t,c in z.items()),mpz(0)) for z in cs];br=[(val(z,2),val(z,3)) for z in T]
    us=[mpq(1 if z>0 else -1,(mpz(1)<<a)*mpz(3)**b) for z,(a,b) in zip(T,br)]
    active=sorted(set(t for z in cs for t,c in z.items() if c));gg=[(active[(i+1)%len(active)]-active[i])%K for i in range(len(active))];r=active[(max(range(len(gg)),key=lambda i:gg[i])+1)%len(active)]
    A={r:0};at=r
    for j in range(1,max((t-r)%K for t in active)+1):A[(r+j)%K]=A[at]+w[at];at=(at+1)%K
    raw={}
    for sign,u,vec in [(1,us[0],cs[0]),(-1,us[1],cs[1])]:
        for t,c in vec.items():
            if c:raw[t]=raw.get(t,mpq(0))+sign*u*c
    raw={t:c for t,c in raw.items() if c}
    R=sum((c*mpq(mpz(3)**((t-r)%K),mpz(1)<<A[t]) for t,c in raw.items()),mpq(0));need(R!=0,'nonalias')
    terms=[]
    for t,c in sorted(raw.items(),key=lambda z:(z[0]-r)%K):
        v2=val(c.numerator,2)-val(c.denominator,2);v3=val(c.numerator,3)-val(c.denominator,3)
        rem=c/mpq((mpz(2)**v2 if v2>=0 else mpq(1,mpz(2)**(-v2)))*(mpz(3)**v3 if v3>=0 else mpq(1,mpz(3)**(-v3))))
        terms.append(dict(label=t,coefficient=str(rem),e2=v2-A[t],e3=v3+(t-r)%K))
    plus=sum((c*mpq(mpz(3)**((t-r)%K),mpz(1)<<A[t]) for t,c in raw.items() if c>0),mpq(0));minus=-sum((c*mpq(mpz(3)**((t-r)%K),mpz(1)<<A[t]) for t,c in raw.items() if c<0),mpq(0))
    need(plus>0 and minus>0,'both signs')
    def prim(x):
        a=val(x.numerator,2)-val(x.denominator,2);b=val(x.numerator,3)-val(x.denominator,3)
        return mpq(strip(x.numerator),strip(x.denominator)),a,b
    pp,a,b=prim(plus);mm,c,d=prim(minus);ratio=pp/mm
    out.append(dict(K=K,seed=seed,reference=r,arc_span=max((t-r)%K for t in active),terms=terms,raw_monomials=len(terms),two_sign_ratio=str(ratio),ratio_height_bits=max(ratio.numerator.bit_length(),ratio.denominator.bit_length()),ratio_e2=a-c,ratio_e3=b-d,relative_cancellation=float(abs(R)/max(plus,minus))))
(OUT/'sunit_groups.json').write_text(json.dumps(out,indent=1));print(json.dumps(out,indent=1))
