"""Jointly priced phase window with an algebraic nonvanishing certificate.

If deg Q<=n, deg P<m and QF-P vanishes to order m+r, then
Q(X)((1+X)Q(tX)+tX^2 P(tX))-P(X)Q(tX) is nonzero and,
after division by X^(m+r), has degree <=n-r+1. Therefore a window
of n-r+2 adjacent phase pairs contains a nonzero determinant.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from flint import fmpz_mat
import stair_phase_pair as sp

sl=sp.sl; pc=sp.pc; HERE=Path(__file__).parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def mul(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return out


def add(a,b,scale=1):
    out=a+[F(0)]*max(0,len(b)-len(a))
    for i,x in enumerate(b):out[i]+=scale*x
    return out


def determinant_polynomial(Q,P,t):
    Qs=[x*t**i for i,x in enumerate(Q)]
    Ps=[x*t**i for i,x in enumerate(P)]
    D=add(mul(Q,add(mul([F(1),F(1)],Qs),[F(0),F(0)]+[t*x for x in Ps])),mul(P,Qs),-1)
    while D and D[-1]==0:D.pop()
    return D


def phase_values(Q,P,h,q,sign,J):
    z=2*F(2,q)**h;t=F(2,q);out=[]
    for j in range(J+1):
        w=z*t**j;Qv,Pv=pc.ev(Q,w),pc.ev(P,w)
        S=sum((t**sl.exponent(i)*z**i for i in range(2*j)),F(0))
        T=t**(j*j)*z**(2*j)
        out.append([q**h*Qv,sign*(S*Qv+T*Pv)])
    return out


def price(Q,m,r,rows,h,q,sign,J):
    P=sp.P_for(Q,m,q);N=m+r; t=F(2,q);z=2*t**h
    dp=determinant_polynomial(Q,P,t)
    sl.need(dp and all(x==0 for x in dp[:N]),'nonzero formal determinant with requested order')
    sl.need(len(dp)-1-N<=len(Q)-1-r+1,'reduced determinant degree bound')
    vals=phase_values(Q,P,h,q,sign,J);forms=[]
    for j,(aa,bb) in enumerate(vals):
        if not aa and not bb:
            forms.append(None);continue
        w=z*t**j;Qv,Pv=pc.ev(Q,w),pc.ev(P,w)
        T=t**(j*j)*z**(2*j)
        local=rows[2*j:2*j+N]
        phase=sum(x['D'] for x in local);clock=sum(x['k'] for x in local)
        endpoint=T*Qv*(1<<clock)*F(q)**(h+j-phase)*local[-1]['v']
        residual=sign*T*(Qv*sum((t**sl.exponent(i)*w**i for i in range(N)),F(0))-Pv)
        forms.append(sp.primitive_form(aa,bb,endpoint,residual,rows[0]['u']))
    pairs=[]
    for j in range(J):
        formal=pc.ev(dp,z*t**j)
        # The global determinant has an extra nonzero connector factor.
        a,b=vals[j];c,d=vals[j+1]
        det=a*d-c*b
        sl.need(bool(det)==bool(formal),'formal and original-bank determinants agree on nonvanishing')
        if det:
            pairs.append(dict(phase=j,determinant=str(det),
                              guaranteed_gain=min(forms[j]['gain'],forms[j+1]['gain'])))
    sl.need(pairs,'root count supplies a nonzero adjacent pair')
    best=max(pairs,key=lambda x:x['guaranteed_gain'])
    certificate=math.floor(best['guaranteed_gain'])
    for form in forms[best['phase']:best['phase']+2]:
        exponent=form['V']-certificate
        M=max(abs(int(form['a'])),abs(int(form['b'])))
        sl.need(exponent>=0 and M<(1<<exponent), 'exact selected-pair gain certificate')
    best['integer_lower_gain']=certificate
    return dict(Q=list(map(str,Q)),P=list(map(str,P)),forms=forms,pairs=pairs,
                determinant_polynomial=list(map(str,dp)),best=best,
                source=str(rows[0]['u']))


def sample(n,r,m,h=16,q=3,sign=1,weighted=False,normalize_phases=False):
    powers,basis,_=sl.kernel(m,r,n,q=q)
    Qs=[[F(2,q)**powers[j]*int(basis[i,j]) for j in range(n+1)] for i in range(basis.nrows())]
    J=n-r+2;N=m+r
    rows=pc.rows_for_depths([h+i//2 for i in range(N+2*J+1)],[1]*(N+2*J),q=q,sign=sign)
    vs=[sum(phase_values(Q,sp.P_for(Q,m,q),h,q,sign,J),[]) for Q in Qs]
    D=math.lcm(*(x.denominator for row in vs for x in row))
    A=fmpz_mat([[int(D*x) for x in row] for row in vs])
    G=math.gcd(*(int(x) for row in A.tolist() for x in row))
    phase_gcds=[(math.gcd(*(int(A[i,k]) for i in range(A.nrows()) for k in (2*j,2*j+1))) or 1)
                if normalize_phases else G for j in range(J+1)]
    B=fmpz_mat([[A[i,j]//phase_gcds[j//2] for j in range(A.ncols())] for i in range(A.nrows())])
    valuations=[]
    z=2*F(2,q)**h;t=F(2,q)
    for j in range(J+1):
        NN=N+2*j; K=sl.exponent(NN)+(h+1)*NN
        f=sum((t**sl.exponent(i)*z**i for i in range(NN)),F(0))/q**h
        bounds=[]
        for row in vs:
            a,b=row[2*j:2*j+2]
            endpoint_v=K+pc.v2(a) if a else None
            residual_v=pc.valuation_or_none(sign*a*f-b)
            v=pc.min_finite(endpoint_v,residual_v)
            if v is not None: bounds.append(v+pc.v2(D)-pc.v2(phase_gcds[j]))
        valuations.append(min(bounds) if bounds else 0)
    weights=[(max(valuations)-v if weighted else 0) for v in valuations]
    BB=fmpz_mat([[B[i,j]*(1<<weights[j//2]) for j in range(B.ncols())] for i in range(B.nrows())])
    red,U=BB.lll(transform=True)
    sl.need(U*BB==red,'joint window exact weighted lift')
    gramdet=int((BB*BB.transpose()).det());dim=BB.nrows()
    sl.need(gramdet>0,'phase-window evaluation is injective')
    vol_gain=max(valuations)-0.5*math.log2(dim)-math.log2(gramdet)/(2*dim) if weighted else None
    certified=None
    if weighted:
        certified=math.floor(vol_gain)-1
        power=2*(max(valuations)-certified)*dim
        sl.need(power>=0 and gramdet*dim**dim<(1<<power),'exact determinant certificate')
    candidates=[]
    for i in range(red.nrows()):
        Q=[sum((int(U[i,j])*Qs[j][k] for j in range(len(Qs))),F(0)) for k in range(n+1)]
        candidate=price(Q,m,r,rows,h,q,sign,J)
        if weighted:
            uniform=max(valuations)-math.log2(max(abs(int(red[i,j])) for j in range(red.ncols())))
            candidate['uniform_bound']=uniform
            sl.need(all(form is None or form['gain']>=uniform-1e-8 for form in candidate['forms']),
                    'every primitive paid phase respects uniform norm bound')
        candidates.append(candidate)
    best=max(candidates,key=lambda x:x['best']['guaranteed_gain'])
    rec=dict(n=n,r=r,m=m,h=h,q=q,sign=sign,J=J,denominator=str(D),common=str(G),
             weighted=weighted,guaranteed_raw_valuations=valuations,weight_exponents=weights,
             normalize_phases=normalize_phases,phase_gcds=list(map(str,phase_gcds)),
             gram_determinant=str(gramdet),dimension=dim,volume_gain=vol_gain,
             certified_volume_gain=certified,
             candidates=candidates,best_index=candidates.index(best))
    print('window',n,r,m,q,sign,'weighted',weighted,'pairs',J,'phase',best['best']['phase'],
          'margin',round(best['best']['guaranteed_gain'],4),
          'volume',round(vol_gain,4) if vol_gain is not None else None,
          'uniform',round(best.get('uniform_bound',0),4),flush=True)
    return rec


if __name__=='__main__':
    domain=sys.argv[1] if len(sys.argv)>1 else 'base'
    ordinary=[(12,8,12,3,1),(24,16,24,3,1),(32,21,32,3,1),(48,32,48,3,1),
              (12,8,12,3,-1),(12,8,12,5,1)]
    domains={
        'base': ([(8,5,8,3,1),(12,8,12,3,1),(24,16,24,3,1),
                  (12,8,12,3,-1),(12,8,12,5,1)],False,False,'stair_phase_window.json'),
        'extension': ([(32,21,32,3,1),(48,32,48,3,1)],False,False,'stair_phase_window_extension.json'),
        'weighted': (ordinary,True,False,'stair_phase_window_weighted.json'),
        'refunded': (ordinary,True,True,'stair_phase_window_refunded.json'),
        'ratios': ([(24,r,m,3,1) for r in (12,18,20,22) for m in (24,36)]+[(48,36,48,3,1)],
                   True,True,'stair_phase_window_ratios.json'),
    }
    cases,weighted,refunded,filename=domains[domain]
    out=[]
    for n,r,m,q,sign in cases:
        out.append(sample(n,r,m,q=q,sign=sign,weighted=weighted,normalize_phases=refunded))
        (OUTPUT/filename).write_text(json.dumps(out,indent=1)+'\n')
