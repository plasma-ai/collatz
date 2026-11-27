"""Exact ordered-gap metric family and single-gap current update."""
from fractions import Fraction as F
import json
from common import k, check, OUTPUT
import sources as d
from endpoint import minimum

def source_order_family():
    rows=[]
    for a,eta,Y in ((3,1,26),(3,-1,38),(5,1,22)):
        for h in range(1,13):
            t=2*(2**h-1)
            # First five parities 10110 agree for all h. Cut n=2,N=4,M=5.
            word=[1,0,1,1]+[0]*h+([1,1,0]*20)
            f,J,_=k.c.source_data(word,5,eta)
            check(f[:4]==[0,eta,0,eta*t],'ordered word source')
            z=k.snapshot(f,J,2,4,[0,1,2],a,Y)
            check(z['image_rank']==2 and z['M']==5,'rank and precision retained')
            b=eta*2*a*pow(a*a-8,-1,32)%32
            check((z['a2'],z['b2'],z['c2'])==(1,b,32),'identical complete image')
            check((Y+b)%32==0,'same actual prefix residue')
            root2=k.c.Q.quadratic([1,-Y],[1,-Y],k.mat_list(z['Q']))
            B=2+a*eta*Y
            claimed=F(B*B+a*a*Y**2,4)-F(a**3*eta*Y*B,8*t)+F(a**4*B*B,32*t*t)
            det=F(a*a,4)+F(a**6,64*t*t)
            check(root2==claimed,'all-h root formula')
            check(k.c.Q.fq(z['Q'].det())==det,'all-h determinant formula')
            check(z['price']==Y+F(2,a),'identical original absolute price')
            rows.append(dict(a=a,eta=eta,Y=Y,h=h,t=t,root_norm_sq=str(root2),
                             detQ=str(det),transverse_unit_sq=str(det/root2)))
    return rows


def series(f,Y,a):
    out=[]
    W=F(Y)
    for i,fi in enumerate(f):
        W=(F(a,2)*W if i else W)+fi
        out.append(W)
    return out


def run():
    family=source_order_family()
    total=0
    rows=[]
    for seed,a,eta in ((27,3,1),(97,3,1),(17,3,-1),(7,5,1)):
        Y=(a-2)*seed+eta
        word=d.actual(seed,1000,a,eta)
        f,J,_=k.c.source_data(word,45,eta)
        W=series(f,Y,a)
        gaps=[J[0]]+[J[j]-J[j-1] for j in range(1,len(J))]
        for m in (2,5,9,16,25):
            jp=J[m-1]
            G=F(a,2)*W[m-1]-eta*2**jp
            check(k.v2(G)==J[m],'exact original-gap valuation')
            for delta in (1,2,5):
                z=2**delta
                gp=gaps[:]
                gp[m]+=delta
                changed=[0]*gp[0]
                for j in range(1,len(gp)):
                    changed += [1]+[0]*gp[j]
                changed += [1]*20
                ff,JJ,_=k.c.source_data(changed,42,eta)
                WW=series(ff,Y,a)
                for j in range(43):
                    expected=(f[j] if j<m else
                              z*f[j]+(z-1)*eta*2**jp if j==m else z*f[j])
                    check(ff[j]==expected,'full ordered-source gap update')
                    expectedW=(W[j] if j<m else
                               z*W[j]+(1-z)*F(a,2)**(j-m)*G)
                    check(WW[j]==expectedW,'truncated geometric current-value update')
                    total+=2
                check(k.v2(WW[m])==J[m], 'changed gap violates next ordinal bank integrality')
                check(JJ[m]==J[m]+delta,'new gap allocation retained')
                total+=2
            rows.append(dict(seed=seed,a=a,eta=eta,m=m,J=J[m],
                             exact_gap=gaps[m],G=str(G)))
    # A local metric choice does not select the actual next even gap.
    counter=[]
    for Y in (26,58,90):
        x=Y-1
        prefix=d.actual(x,4,3,1)
        check(prefix==[1,0,1,1],'same fixed bank prefix')
        actualh=d.v2((27*Y+2)//16)
        vals=[]
        for h in (1,2,3):
            t=2*(2**h-1)
            B=2+3*Y
            ell2=F(B*B+9*Y*Y,4)-F(27*Y*B,8*t)+F(81*B*B,32*t*t)
            detQ=F(9,4)+F(729,64*t*t)
            vals.append(dict(h=h,ell2=str(ell2),root_to_transverse_sq=str(ell2**2/detQ)))
        if Y==58:
            check(actualh==1,'actual bank 58 selects one zero')
            check(F(vals[1]['ell2']) < F(vals[0]['ell2']), 'false greedy root-norm selector')
            check(F(vals[1]['root_to_transverse_sq']) < F(vals[0]['root_to_transverse_sq']),
                  'false greedy root/transverse selector')
        counter.append(dict(Y=Y,actualh=actualh,metrics=vals))
    # A full-envelope H1 continuation need not gain at its first mismatch bit.
    word=[1,0]+d.suffix()
    Y=8
    sa,sb=d.source(word,3,1,1)
    rho=d.bank(word,2,3,1)
    w,cost=minimum(rho,2,Y,sa,sb)
    check((sa,sb,rho)==(0,F(2,3),2),'retained exact H1-prefix source')
    check(cost*(Y+sb)==F(52,3),'no positive paid margin at s+1')
    check(len(family) == 36 and len(rows) == 20 and total == 5280,
          'complete declared metric-family and single-gap coverage')
    output=dict(ordered_family=family,gap_identity_checks=total,rows=rows,selector_counterexamples=counter,
                first_mismatch_h1=dict(Y=8,word_prefix='10 then P9',n=1,e=2,
                                       rho=2,s=1,w=w,paid_cost='52/3'))
    (OUTPUT/'gap_family.json').write_text(json.dumps(output,indent=2)+'\n')
    print('ordered gap checks',total,'actual gap samples',len(rows))
    print('bank 58 actual h=1: root norm squared 17689; false selector chooses h=2: 11749')
    print('formal H1 bank 8 first mismatch e=2: paid cost 52/3 > 4')
