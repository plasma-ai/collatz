"""Exact paid norm and entire dual checks for a moving-grade order step."""
import json
from pathlib import Path
import joint_common as H
from joint_common import setup,klass,solve,decode,pair,contact,image,dot,require,fmpq
from common import C

out=[]
H.wc=1<<31
for n in range(59,63):
    H.G=62
    basis,target=klass(setup(n,116),135)
    ans,cert,dual=solve(basis,target)
    require(cert['exact_minimum'] and dual['exact_minimum'],'entire initial minima completed')
    coefficients=decode(ans)
    sh=[H.wc*x for x in ([0]+coefficients[:63]+[0]+coefficients[63:])]+[2*x for x in ans[-2:]]
    H.G=63
    U=pair(decode(sh),63)
    contact(U,H.F,n+1,117)
    require(image(U,63)==tuple(2*x for x in ans[-2:]),'moving-grade original image doubles')
    require(dot(sh,sh)<=4*fmpq(cert['norm2']),'complete coefficient and image norm debit')
    basis2,target2=klass(setup(n+1,117),136)
    ans2,cert2,dual2=solve(basis2,target2,initial=sh)
    require(cert2['exact_minimum'] and dual2['exact_minimum'],'entire transported minima completed')
    require(4*fmpq(dual2['minimum2'])>=fmpq(dual['minimum2']),'entire odd-dual paid transport')
    require(H.guaranteed(136,cert2['norm2'])>=H.guaranteed(135,cert['norm2']),'guaranteed margin transport')
    out.append(dict(n=n,old_norm2=cert['norm2'],new_norm2=cert2['norm2'],old_mu2=dual['minimum2'],new_mu2=dual2['minimum2']))
dest=Path(__file__).resolve().parents[1]/'output'
dest.mkdir(exist_ok=True)
(dest/'moving_grade.json').write_text(json.dumps(out,indent=1))
raise SystemExit(C.finish())
