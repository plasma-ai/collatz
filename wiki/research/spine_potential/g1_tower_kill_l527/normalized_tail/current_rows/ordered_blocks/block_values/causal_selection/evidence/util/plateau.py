"""Exact fixed-depth calibration of the completed-witness ray family."""
from itertools import combinations
from optimizer import Q, best, anchors
from unit import unit_minimum
from common import check

def run(k):
    A,B,m=3**k,2**k,323
    x=Q(B,A)
    Y=(4*B*m-2)//3
    check(3*Y+2==4*B*m,'one original integer bank')
    check(k%4096==12 and 100*B<A,'family parameter range')
    h=[Q(1),Q(4,3),Q(8,3)*x,Q(32,9)*x,Q(512,243)*x,Q(16384,19683)*x]
    S=[Q(0),Q(2,3),Q(2,3)+Q(4,3)*x,Q(2,3)+Q(28,9)*x,
       Q(2,3)+Q(1012,243)*x,Q(2,3)+Q(90164,19683)*x]
    ts=[0,2,k+3,k+5,k+9,k+14]
    Os=[0,1,k+1,k+2,k+5,k+9]
    ds=[1,k,1,3,4,1]
    word=[1,0]+[1]*k+[0,1,0]+[1]*3+[0]+[1]*4+[0,1,0]
    R,O,v=Y,0,0
    rows=[]
    precision={}
    for t,b in enumerate(word):
        check(b==(R%2==0),'actual full word')
        if t in ts:
            j=ts.index(t)
            check(O==Os[j] and (R&-R).bit_length()-1==ds[j],'actual exact anchor')
            check(Q(2**t,3**O)==h[j] and Q(v,3**O)==S[j],'full source coordinates')
            rows.append(dict(t=t,O=O,R=R,d=ds[j],h=h[j],S=S[j]))
        if b:
            R=3*R//2
            O+=1
            v*=3
        else:
            R=(R+1)//2
            v+=2**t
        check(2**(t+1)*R==3**O*Y+v,'full chart identity')
        if t+1 in (k+8,k+15):
            M=2**(t+1)
            rho=-v*pow(3**O,-1,M)%M
            check(rho==Y%M,'independent causal prefix precision')
            precision[t+1]=rho
    check(3*ds[4]-2*(ts[4]-ts[3]-ds[3])==10,'finite qualifying clearance')
    z=[12*x/(2-3*x),-21*x/(2-3*x),6/(2-3*x)]
    N=(6+33*x)/(2-3*x)
    check(sum(z)==3 and sum(S[j]*z[j] for j in range(3))==2,'old primitive ray lift')
    check(sum(h[j]*z[j] for j in range(3))==0 and sum(abs(q) for q in z)==N,'ray cost')
    alpha=(5+3*x)/(2-3*x)
    beta=(-9+24*x)/(2*(2-3*x))
    gamma=-(3+6*x)/(2-3*x)
    dual=[alpha+beta*s+gamma*q for s,q in zip(S,h)]
    check(dual[:3]==[1,-1,1] and all(abs(q)<=1 for q in dual),'whole-window dual certificate')
    check(3*alpha+2*beta==N,'exact global ray norm')
    check(max(abs(3*s-2) for s in S)==2,'off-ray norm lower bound')
    check(N<4,'uniform ray cost')
    if k>=14:
        check(8192*N<2*B,'off-ray lattice exclusion at both precisions')
    old,new=best(rows,3,Y),best(rows,5,Y)
    check(old['D']==64*N and new['D']==8192*N,'complete minima on the same ray')
    check(old['eff']==new['eff']==k+2,'no fresh effective precision')
    gain=new['r']/old['r']
    check(gain==(Y+S[3])/(Y+S[5])<1,'sharp nested source-price loss')
    check(new['r']*(Y+S[5])==old['r']*(Y+S[3]),'no gain after charging price')
    uold,unew=unit_minimum(rows,3,Y),unit_minimum(rows,5,Y)
    check(uold['D']>=2*B and unew['D']>=2*B,'unit-value rays pay the off-ray price')
    check(unew['r']>uold['r'],'first test of primitive unit-value repair')
    if k==12:
        from fractions import Fraction as F
        from fraction_optimizer import minimum, triple_coords
        hs=[F(str(q)) for q in h]
        ss=[F(str(q)) for q in S]
        for n,answer in ((3,old),(5,new)):
            vals=[]
            for J in combinations(range(n+1),3):
                cc=triple_coords(hs,ss,J)
                if cc:
                    w,D=minimum(Y,rows[n]['t']+rows[n]['d'],cc)
                    vals.append(D)
            check(str(min(vals))==str(answer['D']),'independent Fraction global minimum')
        orbit=anchors(Y-1)
        score=3*rows[3]['d']-2*rows[3]['t']
        pd=all(3*r['d']-2*r['t']<=score for r in orbit[4:])
        check(pd, 'base ray counterexample is present-dominated')
    else:
        pd=None
    return dict(k=k,seed=str(Y-1),old_ratio=str(old['r']),new_ratio=str(new['r']),
                gain=str(gain),primitive=(3,2),effective=k+2,old_E=k+8,new_E=k+15,
                pd_base=pd,unit_old_ratio=str(uold['r']),unit_new_ratio=str(unew['r']),
                unit_gain_float=float(unew['r']/uold['r']),
                unit_old_effective=uold['E'],unit_new_effective=unew['E'])
