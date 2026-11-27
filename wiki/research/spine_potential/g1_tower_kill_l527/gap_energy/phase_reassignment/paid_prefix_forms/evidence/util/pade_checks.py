"""Exact finite Padé prices on complete original-source anchor rows.

The solve is unrestricted rational arithmetic. Every denominator prime and
common factor is charged before the two absolute values are compared.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import sys
from flint import fmpq_mat

from bank_checks import fixtures as original_fixtures, controls_and_repairs


def need(ok,msg):
    if not ok: raise ValueError(msg)


def v2(x):
    if isinstance(x,F): return v2(x.numerator)-v2(x.denominator)
    need(x!=0,'valuation needs nonzero input')
    return (abs(x)&-abs(x)).bit_length()-1


def ev(poly,z):
    r=F(0)
    for x in reversed(poly): r=r*z+x
    return r


def valuation_or_none(x):
    return v2(x) if x else None


def min_finite(*xs):
    ys=[x for x in xs if x is not None]
    return min(ys) if ys else None


def rational_solution(matrix,rhs):
    n=len(rhs)
    a=fmpq_mat([[str(x) for x in row]+[str(y)] for row,y in zip(matrix,rhs)])
    r,rank=a.rref()
    x=[F(0)]*n
    for i in range(n):
        pivot=next((j for j in range(n) if r[i,j]),None)
        if pivot is None:
            if r[i,n]: return None,rank
        else:
            x[pivot]=F(str(r[i,n]))
    need(all(sum((a*b for a,b in zip(row,x)),F(0))==y
             for row,y in zip(matrix,rhs)),'full exact rational solve')
    return x,rank


def homogeneous_denominator(c,m,n):
    a=fmpq_mat([[str(c[s-j]) for j in range(n+1)] for s in range(m,m+n)])
    r,rank=a.rref()
    pivots=[]
    for i in range(n):
        pivot=next((j for j in range(n+1) if r[i,j]),None)
        if pivot is not None: pivots.append((i,pivot))
    free=next(j for j in reversed(range(n+1)) if j not in [p for _,p in pivots])
    Q=[F(0)]*(n+1); Q[free]=F(1)
    for i,pivot in pivots: Q[pivot]=-F(str(r[i,free]))
    first=next(x for x in Q if x)
    Q=[x/first for x in Q]
    need(all(sum((Q[j]*c[s-j] for j in range(n+1)),F(0))==0
             for s in range(m,m+n)),'homogeneous signed cancellation')
    return Q,rank


def rows_for_depths(ds,gs,q=3,sign=1):
    need(len(ds)==len(gs)+1,'one endpoint depth')
    rows=[dict(D=d,k=e+g,C=(1<<g)-1,depth=d,next_depth=e,G=g,o=0)
          for d,e,g in zip(ds,ds[1:],gs)]
    phase=clock=carry=0
    for row in rows:
        carry=q**row['D']*carry+sign*row['C']*(1<<clock)
        phase+=row['D']; clock+=row['k']
    mod=1<<(clock+1)
    u=((1<<clock)-carry)*pow(q**phase,-1,mod)%mod
    if q==5:
        want=pow(1<<ds[0],-1,3)
        u+=mod*((want-u)*pow(mod,-1,3)%3)
    need(u>0 and u%2,'finite positive source')
    for row in rows:
        row['u']=u
        num=q**row['D']*u+sign*row['C']
        need(v2(num)==row['k'],'exact finite depth realization')
        u=num>>row['k']; row['v']=u
        need(u>0 and u%2,'odd positive endpoint')
    return rows


def case(name,rows,m,n,q=3,sign=1,prescribed_Q=None):
    N=m+n
    need(len(rows)>=N and m>=n>=1,'finite available prefix and declared Pade shape')
    rows=rows[:N]
    h=min([r['D'] for r in rows]+[r['next_depth'] for r in rows])
    z=F(1<<(h+1),q**h)
    c=[]
    phase=clock=carry=0
    u0=int(rows[0]['u'])
    for i,row in enumerate(rows):
        D,k,C=row['D'],row['k'],int(row['C'])
        need(k>=h+1 and D>=h,'integral coefficient normalization')
        phase+=D
        c.append(C*F(2)**(clock-i*(h+1))*F(q)**((i+1)*h-phase))
        carry=q**D*carry+sign*C*(1<<clock)
        clock+=k
        need(q**D*int(row['u'])+sign*C==int(row['v'])<<k,'actual complete row')
        if q==5:
            need((int(row['u'])<<row['depth'])%3==1
                 and (int(row['v'])<<row['next_depth'])%3==1,'both multiplier-five source charts')
        if i: need(int(row['u'])==int(rows[i-1]['v']),'same source across rows')
    endpoint=int(rows[-1]['v'])
    need(q**phase*u0+carry==endpoint<<clock,'complete original-source affine identity')
    f=ev(c,z)
    need(q**h*u0+sign*f==(1<<clock)*F(q)**(h-phase)*endpoint,'normalized finite identity')
    if prescribed_Q is not None:
        Q=prescribed_Q; rank=None; normalization='explicit periodic polynomial'
    else:
        matrix=[[c[s-j] for j in range(1,n+1)] for s in range(m,m+n)]
        rhs=[-c[s] for s in range(m,m+n)]
        sol,rank=rational_solution(matrix,rhs)
        if sol is None:
            Q,rank=homogeneous_denominator(c,m,n)
            normalization='first nonzero coefficient; Q0=1 inconsistent'
        else:
            Q=[F(1)]+sol
            normalization='Q0=1'
    degree=len(Q)-1
    convolution=lambda s: sum((Q[j]*c[s-j] for j in range(max(0,s-N+1),min(degree,s)+1)),F(0))
    P=[convolution(s) for s in range(m)]
    need(all(convolution(s)==0 for s in range(m,m+n)),'all requested signed cancellations')
    qv,pv=ev(Q,z),ev(P,z)
    residual=qv*f-pv
    den=math.lcm((q**h*qv).denominator,pv.denominator)
    A=int(den*q**h*qv); B=int(den*sign*pv)
    common=math.gcd(A,B)
    need(common>0,'nonzero coefficient pair')
    a,b=A//common,B//common
    need(F(a)==den*q**h*qv/common and F(b)==den*sign*pv/common,'all coefficients paid')
    L=a*u0+b
    endval=clock+v2(qv) if qv else None
    resval=valuation_or_none(residual)
    raw=min_finite(endval,resval)
    V=raw+v2(den)-v2(common) if raw is not None else None
    if V is not None:
        need(L==0 or v2(L)>=V,'guaranteed valuation after full clearing')
        if endval!=resval:
            need(L!=0 and v2(L)==V,'unique least finite contribution')
    positive_integer_root=(a!=0 and (-b)%a==0 and (-b)//a>0)
    M=max(abs(a),abs(b))
    need(abs(L)<=M*(u0+1),'same full norm on both sides')
    if L and V is not None and V>=0:
        need((1<<V)<=M*(u0+1),'same-integer comparison')
    odd=den>>v2(den)
    thirds=0
    while odd%q==0:
        odd//=q; thirds+=1
    result=dict(name=name,N=N,m=m,n=n,h=h,rank=rank,status='constructed',
        K=clock,phase=phase,A=str(a),B=str(b),linear_form=str(L),
        source=str(u0),source_bits=u0.bit_length(),endpoint=str(endpoint),
        denominator=str(den),denominator_v2=v2(den),denominator_vq=thirds,
        outside_denominator=str(odd),outside_denominator_bits=odd.bit_length(),
        common=str(common),endpoint_v2=endval,residual_v2=resval,V=V,
        exact_L_v2=v2(L) if L else None,height_bits=M.bit_length(),
        nonzero_all_positive_integers=not positive_integer_root,
        paid_gain=V-math.log2(M) if V is not None else None,
        normalization=normalization,Q_degree=degree,Q_shift=next(j for j,x in enumerate(Q) if x),
        Q=[str(x) for x in Q],P=[str(x) for x in P])
    print(name,'N',N,'rank',rank,'V',V,'height',M.bit_length(),
          'gain',round(result['paid_gain'],3) if V is not None else None,
          'outside bits',odd.bit_length(),'all positive',not positive_integer_root,flush=True)
    return result


def fixtures():
    ans=[]
    for fixture in original_fixtures():
        rows=fixture['path']
        for N in ([5,10,15,19] if fixture['name']=='deep' else [2]):
            n=max(1,2*N//5); m=N-n
            ans.append(case(fixture['name'],rows,m,n))
    return ans


def sequences():
    ans=[]
    for N in (10,20,30,40):
        for name,depth,gaps in (
            ('ramp',lambda i:16+i,lambda d:1),
            ('stairs6',lambda i:16+i//6,lambda d:1),
            ('perturbed_ramp',lambda i:16+i+(i.bit_count()%2),lambda d:1),
            ('logarithmic',lambda i:16+(i+1).bit_length()-1+(i.bit_count()%2),lambda d:1),
            ('moment_tape',lambda i:4+(i+1).bit_length()-1+(i.bit_count()%2),lambda d:d//2),
        ):
            ds=[depth(i) for i in range(N+1)]
            gs=[gaps(d) for d in ds[:-1]]
            rows=rows_for_depths(ds,gs)
            n=2*N//5; m=N-n
            ans.append(case(name,rows,m,n))
    return ans


def periodic():
    from ramp_checks import gaussian
    out=[]
    t=F(2,3)
    for p in (1,2,6):
        for n in (2,4,8,16):
            m=2*p*n; N=m+n; h=16
            ga=gaussian(n,t)
            Q=[F(0)]*(p*n+1)
            for j in range(n+1):
                exponent=(m+1)*j+j*(j-1)//2-p*j*(j+1)//2
                need(exponent>=0,'all sparse phase corrections integral in t')
                Q[p*j]=(-1)**j*t**exponent*ga[j]
            ds=[h+i//p for i in range(N+1)]
            rows=rows_for_depths(ds,[1]*N)
            result=case('sparse_stairs'+str(p),rows,m,n,prescribed_Q=Q)
            S=lambda s: p*(s//p)*(s//p-1)//2+(s//p)*(s%p+1)
            E=S(m-1)+n*(n+1)//2
            H=E+h*(m-1)
            V=S(N)-n*(n+1)//2+N*(h+1)
            need(result['endpoint_v2']>result['residual_v2'],'complete endpoint stays above residual')
            need(result['residual_v2']==V,'explicit periodic residual price')
            qv=ev(Q,F(1<<(h+1),3**h))
            need(abs(qv)<=F(6,5),'periodic ordinary coefficient bound')
            need(3**H%int(result['denominator'])==0,'no hidden periodic denominator')
            result.update(upper_height_exponent=H,unreduced_V=V,
                          guaranteed_gap=V-math.log2(3)*(H+h))
            out.append(result)
    return out


def dense_periodic():
    out=[]
    for N in (60,80,120):
        for p in (2,6):
            ds=[16+i//p for i in range(N+1)]
            rows=rows_for_depths(ds,[1]*N)
            for n in (N//4,2*N//5,N//2-1):
                out.append(case('stairs'+str(p),rows,N-n,n))
    return out


def controls():
    out=[]
    for record in controls_and_repairs()['controls']:
        rows=[dict(r,depth=r['d'],next_depth=r['dp']) for r in record['rows']]
        q,sign,seed=record['q'],record['sign'],record['seed']
        for N in (5,10,min(20,len(rows))):
            n=2*N//5
            out.append(case(f'control_q{q}_s{sign}_seed{seed}',rows,N-n,n,q=q,sign=sign))
    need(F(9*(7-7),4096)==0,'Delta at the retained u=7 diagnostic')
    return out
