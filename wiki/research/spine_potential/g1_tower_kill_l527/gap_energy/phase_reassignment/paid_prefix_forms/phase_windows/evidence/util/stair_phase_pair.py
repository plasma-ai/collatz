"""Two actual stair phases, with the connector and both finite residuals.

Reuses one Q,P at z and tz; then reduces the joint evaluated lattice.
Every local form is converted to the same initial integer bank.
"""
from fractions import Fraction as F
from pathlib import Path
import contextlib
import io
import json
import math
from flint import fmpz_mat
import stair_image as si

sl=si.sl; pc=si.pc; HERE=Path(__file__).parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def P_for(Q,m,q):
    t=F(2,q)
    return [sum((Q[j]*t**sl.exponent(s-j) for j in range(min(s,len(Q)-1)+1)),F(0))
            for s in range(m)]


def primitive_form(aa,bb,endpoint,residual,source):
    den=math.lcm(aa.denominator,bb.denominator)
    A=int(aa*den); B=int(bb*den); g=math.gcd(A,B)
    sl.need(g>0,'nonzero evaluated coefficient pair')
    a,b=A//g,B//g
    e=pc.valuation_or_none(endpoint); r=pc.valuation_or_none(residual)
    V=pc.min_finite(e,r)+pc.v2(den)-pc.v2(g)
    L=a*source+b
    sl.need(F(L)==den*(endpoint-residual)/g,'one complete original source')
    if e!=r: sl.need(L!=0 and pc.v2(L)==V,'strict residual nonvanishing')
    M=max(abs(a),abs(b))
    sl.need(abs(L)<=M*(source+1),'same full norm')
    if L and V>=0: sl.need(1<<V<=M*(source+1),'same integer product comparison')
    return dict(a=str(a),b=str(b),den=str(den),gcd=str(g),V=V,
                height_bits=M.bit_length(),gain=V-math.log2(M),
                endpoint_v2=e,residual_v2=r,linear_form=str(L),
                endpoint=str(endpoint),residual=str(residual))


def price(Q,m,r,rows,h=16,q=3,sign=1):
    P=P_for(Q,m,q); N=m+r
    z=2*F(2,q)**h; t=F(2,q); u0=rows[0]['u']
    out=[]
    # The source connector is q^(2h)u0+sign(q^h+2^(h+1))=2^(2h+3)u2.
    connector_phase=2*h; connector_clock=2*h+3
    connector_carry=q**h+(1<<(h+1))
    sl.need(q**connector_phase*u0+sign*connector_carry
            ==(1<<connector_clock)*rows[2]['u'],'exact two-row connector')
    for offset in [0,2]:
        local_h=h+offset//2; w=z*t**(offset//2)
        qv,pv=pc.ev(Q,w),pc.ev(P,w)
        local=rows[offset:offset+N]
        phase=sum(row['D'] for row in local); clock=sum(row['k'] for row in local)
        fn=sum((t**sl.exponent(i)*w**i for i in range(N)),F(0))
        endpoint=qv*(1<<clock)*F(q)**(local_h-phase)*local[-1]['v']
        residual=sign*(qv*fn-pv)
        aa=q**local_h*qv; bb=sign*pv
        if offset:
            # Multiplying by t*z^2 is an exact odd-rational normalization of
            # the integer connector; no bank is restarted here.
            scale=t*z*z
            aa=q**h*qv
            bb=sign*((1+z)*qv+scale*pv)
            endpoint*=scale; residual*=scale
        out.append(primitive_form(aa,bb,endpoint,residual,u0))
    det=int(out[0]['a'])*int(out[1]['b'])-int(out[1]['a'])*int(out[0]['b'])
    return dict(forms=out,determinant=str(det),nonzero_determinant=bool(det),
                Q=list(map(str,Q)),P=list(map(str,P)),source=str(u0),
                connector=dict(P=connector_phase,K=connector_clock,C=str(connector_carry),
                               source=str(u0),endpoint=str(rows[2]['u'])))


def sample(n,r,m,h=16,q=3,sign=1):
    powers,basis,_=sl.kernel(m,r,n,q=q)
    Qs=[[F(2,q)**powers[j]*int(basis[i,j]) for j in range(n+1)] for i in range(basis.nrows())]
    rows=pc.rows_for_depths([h+i//2 for i in range(m+r+3)],[1]*(m+r+2),q=q,sign=sign)
    z=2*F(2,q)**h; t=F(2,q)
    vals=[]
    for Q in Qs:
        P=P_for(Q,m,q)
        x0,y0=pc.ev(Q,z),pc.ev(P,z)
        x1,y1=pc.ev(Q,t*z),pc.ev(P,t*z)
        vals.append([q**h*x0,sign*y0,q**h*x1,sign*((1+z)*x1+t*z*z*y1)])
    D=math.lcm(*(v.denominator for row in vals for v in row))
    A=fmpz_mat([[int(D*v) for v in row] for row in vals])
    H,T=A.hnf(transform=True)
    nz=[i for i in range(H.nrows()) if any(H[i,j] for j in range(4))]
    G=math.gcd(*(int(H[i,j]) for i in nz for j in range(4)))
    B=fmpz_mat([[H[i,j]//G for j in range(4)] for i in nz])
    red,U=B.lll(transform=True)
    lifts=U*fmpz_mat([[T[i,j] for j in range(T.ncols())] for i in nz])
    sl.need(lifts*A==G*red,'full joint lattice lift')
    pairs=[]
    for i in range(red.nrows()):
        Q=[sum((int(lifts[i,j])*Qs[j][k] for j in range(len(Qs))),F(0)) for k in range(n+1)]
        if any(red[i,j] for j in (0,1)) and any(red[i,j] for j in (2,3)):
            pairs.append(price(Q,m,r,rows,h,q,sign))
    # Compare with reuse of the exactly optimized positive one-phase form.
    with contextlib.redirect_stdout(io.StringIO()):
        previous=si.sample(n,r,m,h,q,sign)
    reused=price(list(map(F,previous['positive']['Q'])),m,r,rows,h,q,sign)
    record=dict(n=n,r=r,m=m,h=h,q=q,sign=sign,rank=len(nz),
                joint_denominator=str(D),joint_common=str(G),pairs=pairs,reused=reused)
    print('paired',n,r,m,q,sign,'rank',len(nz),'reuse',
          [round(f['gain'],3) for f in reused['forms']],
          'joint',[[round(f['gain'],3) for f in p['forms']] for p in pairs],
          'det',[p['nonzero_determinant'] for p in pairs],flush=True)
    return record


if __name__=='__main__':
    out=[]
    for n,r,m,q,sign in [(12,8,12,3,1),(24,16,24,3,1),(12,8,12,3,-1),(12,8,12,5,1)]:
        out.append(sample(n,r,m,q=q,sign=sign))
        (OUTPUT/'stair_phase_pair.json').write_text(json.dumps(out,indent=1)+'\n')
