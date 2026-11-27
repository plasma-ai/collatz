"""Full old heads and integral Schur extensions at one matched metric."""
import json
from pathlib import Path
import joint_common as H
from joint_common import setup,klass,solve,split_basis,schur,decode,require,fmpq,fmpz_mat
from common import C

H.G=62;H.wc=1<<31
out=[];previous=None
for n in range(59,63):
    basis,target=klass(setup(n,116),135)
    ans,cert,dual=solve(basis,target,initial=previous['ans'] if previous else None)
    require(cert['exact_minimum'] and dual['exact_minimum'],'entire primal and odd-dual minima completed')
    rec=dict(n=n,N=116,t=135,G=62,weight_bits=31,lambda2=cert['norm2'],mu2=dual['minimum2'],
             coefficients=decode(ans),guaranteed=H.guaranteed(135,cert['norm2']),margin=H.margin_of(ans))
    if previous:
        def quotient(v):
            c=decode(v)
            return [c[n],c[H.G+n]]
        old,ext,quot=split_basis(basis,quotient)
        require(fmpz_mat(old).hnf()==fmpz_mat(previous['basis']).hnf(),'full old lattice equals the two-row quotient kernel')
        w=[fmpq(x,dual['denominator']) for x in dual['numerator']]
        rec.update(quotient_hnf=quot,schur=schur(previous['basis'],ext,previous['target'],w))
    out.append(rec)
    previous=dict(basis=basis,target=target,ans=ans)
dest=Path(__file__).resolve().parents[1]/'output'
dest.mkdir(exist_ok=True)
(dest/'grade_extensions.json').write_text(json.dumps(out,indent=1))
raise SystemExit(C.finish())
