"""Simultaneous gap changes and exact propagation of the first bank defect."""
from fractions import Fraction as F
import json
from common import k, check, OUTPUT
import sources as d
from gap_family import series

def from_gaps(g):
    result=[0]*g[0]
    for e in g[1:]:
        result += [1]+[0]*e
    return result+[1]*100


def run():
    checks=0
    rows=[]
    for seed,a,eta in ((27,3,1),(97,3,1),(4095,3,1),(17,3,-1),(7,5,1)):
        Y=(a-2)*seed+eta
        f,J,_=k.c.source_data(d.actual(seed,2400,a,eta),60,eta)
        W=series(f,Y,a)
        gaps=[J[0]]+[J[i]-J[i-1] for i in range(1,len(J))]
        for m in (2,5,11,18):
            variants=[(1,2,-1),(3,-1,2),(-1,2,1)]
            for delta,tail1,tail2 in variants:
                if gaps[m]+delta<0:
                    continue
                g=gaps[:]
                g[m]+=delta
                g[m+2]=max(0,g[m+2]+tail1)
                g[m+4]=max(0,g[m+4]+tail2)
                altered=from_gaps(g)
                ff,JJ,_=k.c.source_data(altered,55,eta)
                WW=series(ff,Y,a)
                zprev=F(1)
                correction=F(0)
                first_p=min(J[m],JJ[m])
                for j in range(1,56):
                    z=F(2)**(JJ[j]-J[j])
                    G=F(a,2)*W[j-1]-eta*2**J[j-1]
                    expect=z*f[j]+(z-zprev)*eta*2**J[j-1]
                    correction=F(a,2)*correction+(z-zprev)*G
                    check(ff[j]==expect,'simultaneous source-gap formula')
                    check(WW[j]==z*W[j]-correction,'simultaneous current correction')
                    check(k.v2(G)==J[j],'every original exact gap valuation')
                    checks+=3
                    if j>=m:
                        check(k.v2(WW[j])==first_p-(j-m),'first defect propagates without repair')
                        check(k.v2(F(2,a)**j*WW[j])==m+first_p,
                              'all later partial bank sums have the same exact valuation')
                        checks+=2
                    zprev=z
                agreement=m+first_p
                rho=d.bank(altered,agreement+20,a,eta)
                check(d.v2(rho-Y)==agreement,'independent parity-bank mismatch')
                checks+=1
                rows.append(dict(seed=seed,a=a,eta=eta,m=m,delta=delta,
                                 changes={str(i):g[i]-gaps[i] for i in range(len(g)) if g[i]!=gaps[i]},
                                 exact_mismatch=agreement,
                                 terminal_valuation=k.v2(WW[55])))
    # The source-free binary run itself has an exact complete-content rule.
    runs=[]
    for seed,a,eta in ((27,3,1),(4095,3,1),(17,3,-1),(7,5,1)):
        Y=(a-2)*seed+eta
        word=d.actual(seed,500,a,eta)
        u,v=1,0
        R=F(Y)
        start=0
        start_R=R
        start_u,start_v=u,v
        i=0
        while i<len(word):
            if word[i]:
                j=i
                while j<len(word) and word[j]:
                    j+=1
                if j==len(word):
                    break
                depth=j-i
                start=i
                start_R=R
                start_u,start_v=u,v
                from math import gcd
                initial_content=gcd(u,v)
                for elapsed in range(depth):
                    gg=gcd(u,v)
                    check(gg==initial_content*a**elapsed,'exact odd content inside a maximal run')
                    check(F(2**(start+depth),1)/F(Y*u+v,gg)==F(2**depth*initial_content,start_R),
                          'primitive true ratio is invariant along one run')
                    checks+=2
                    u,v=a*u,a*v
                    R=F(a,2)*R
                    i+=1
                runs.append(dict(seed=seed,a=a,eta=eta,start=start,depth=depth,
                                 initial_content=str(initial_content)))
            else:
                v+=eta*2**i
                R=(R+eta)/2
                i+=1
            check(F(Y*u+v,2**i)==R,'full original-bank chart row')
            checks+=1
    check(checks == 16441 and len(rows) == 49 and len(runs) == 678,
          'complete joint-gap and maximal-run coverage')
    out=dict(checks=checks,variants=len(rows),rows=rows,run_content_checks=runs)
    (OUTPUT/'joint_gaps.json').write_text(json.dumps(out,indent=2)+'\n')
    print('exact checks',checks,'joint gap variants',len(rows),'maximal runs',len(runs))
