"""Exact four-child majorization constants and actual cut tests."""
import json
from .energy import F,check,kap,root_interval,endpoints
from .rows import prod
from .cuts import row_energy,isum,sub,compact



def main():
    p=F(4,7)
    check(F(4,3)**4>3,'c=3^(1/4)<4/3 hence p<4/7')
    top=[F(0),p*p,p,2*p-p*p,F(1)]
    eta=F(8,9)
    for ell in (1,2,3):
        candidates=[]
        for first in (ell,ell+1):
            for second in (ell,ell+1):
                value=(4*top[first-1]/first)*(4*top[second]/second)
                check(value<eta,('all ideal strip counts',ell,first,second))
                candidates.append(value)
        print(json.dumps(dict(strip=ell,maximum=str(max(candidates)),strict_upper=str(eta))),flush=True)

    # Complete arithmetic packets, including the known signed-current failure.
    for n in (0,1,4,8,14):
        rows=endpoints(range(2,3*2**n,3),n)
        full=endpoints(range(2,3*2**(n+2),3),n+2)
        wi={m:root_interval(o,n) for m,x,o in rows}
        wa={m:root_interval(o,n+2) for m,x,o in full}
        parent={m:2+3*(((m-2)//3)%(2**n)) for m,x,o in full}
        wf={m:((kap[0]**2*wi[parent[m]][0]).__floor__(),
               (kap[1]**2*wi[parent[m]][1]).__ceil__()) for m,x,o in full}
        ideal=[(m+3*2**n*j,F(x+3**(o+1)*j,4),o) for j in range(4) for m,x,o in rows]
        initial=row_energy(rows,n,wi)
        actual=row_energy(full,n+2,wa)
        reference=row_energy(ideal,n+2,wf)
        for cut in (2,5,31,47,95):
            before=isum(e for m,e in initial.items() if m<=cut)
            ideal_cut=isum(e for m,e in reference.items() if parent[m]<=cut)
            strip=sub(ideal_cut,prod((kap[0]**4,kap[1]**4),before))
            leakage=isum(e for m,e in actual.items() if parent[m]<=cut<m)
            check(leakage[1]<eta*strip[0],('literal fresh leakage domination',n,cut))
            print(json.dumps(dict(n=n,cut=cut,strip=compact(strip),leakage=compact(leakage),
                  margin_lower=str(F(((eta*strip[0]-leakage[1])*10**16).__floor__(),10**16)))),flush=True)
