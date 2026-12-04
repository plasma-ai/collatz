"""Reduce the evaluated cancellation lattice, retaining exact polynomial lifts.

This tests a stronger height objective than reducing the coefficient vectors.
No lattice reduction is asserted to prove uniform nonvanishing.
"""
from fractions import Fraction as F
from pathlib import Path
import contextlib
import io
import json
import math
import sys
from flint import fmpz_mat

import stair_lattice as sl

pc = sl.pc
HERE = Path(__file__).parent
OUTPUT = HERE.parent / 'output'
OUTPUT.mkdir(exist_ok=True)


def floor_sum(n,m,a,b):
    """Exact sum floor((a*i+b)/m), 0<=i<n, for nonnegative inputs."""
    total=0
    while True:
        total+=(n-1)*n*(a//m)//2+n*(b//m)
        a%=m; b%=m
        y=a*n+b
        if y<m:
            return total
        n=y//m; b=y%m; m,a=a,m


def rectangle_count(A,B,residue,modulus):
    """Number of 1<=a<=A, 1<=b<=B with b=residue*a modulo modulus.

    The callers keep A,B<modulus, so each a has at most one b.
    """
    return (floor_sum(A,modulus,residue,residue+modulus-1)
            -floor_sum(A,modulus,residue,residue+modulus-B-1))


def positive_minimum(residue,modulus):
    """Certified least max(a,b) for strictly positive congruence pairs."""
    sl.need(0<residue<modulus and math.gcd(residue,modulus)==1,'unit residue')
    lo,hi=0,modulus-1
    while hi-lo>1:
        mid=(hi+lo)//2
        if rectangle_count(mid,mid,residue,modulus): hi=mid
        else: lo=mid
    M=hi
    sl.need(rectangle_count(M-1,M-1,residue,modulus)==0,'minimum has no predecessor')
    sl.need(rectangle_count(M,M,residue,modulus)>0,'minimum has a point')
    lo,hi=0,M
    while hi-lo>1:
        mid=(hi+lo)//2
        if rectangle_count(mid,M,residue,modulus): hi=mid
        else: lo=mid
    a=hi; b=residue*a%modulus
    sl.need(0<a<=M and 0<b<=M and max(a,b)==M,'exact positive witness')
    return a,b


def evaluate_polynomials(Q, m, N, z, t):
    c = [t**sl.exponent(s) for s in range(N)]
    P = [sum((Q[j]*c[s-j] for j in range(min(s, len(Q)-1)+1)), F(0))
         for s in range(m)]
    return pc.ev(Q,z), pc.ev(P,z)


def sample(n,r,m,h=16,q=3,sign=1):
    b, basis, meta = sl.kernel(m,r,n,q=q)
    t=F(2,q); z=2*t**h; N=m+r
    Qs=[[t**b[j]*int(basis[i,j]) for j in range(n+1)]
        for i in range(basis.nrows())]
    values=[evaluate_polynomials(Q,m,N,z,t) for Q in Qs]
    D=math.lcm(*(x.denominator for row in values for x in row))
    M=fmpz_mat([[int(D*q**h*a),int(D*sign*c)] for a,c in values])
    H,T=M.hnf(transform=True)
    sl.need(T*M==H,'full image HNF')
    nz=[i for i in range(H.nrows()) if any(H[i,j] for j in range(2))]
    sl.need(len(nz)==2,'evaluated rank two')
    G=math.gcd(*(int(H[i,j]) for i in nz for j in range(2)))
    B=fmpz_mat([[H[i,j]//G for j in range(2)] for i in nz])
    red,U=B.lll(transform=True)
    lifts=U*fmpz_mat([[T[i,j] for j in range(T.ncols())] for i in nz])
    sl.need(lifts*M==G*red,'retain exact polynomial lift')
    rows=pc.rows_for_depths([h+i//2 for i in range(N+1)],[1]*N,q=q,sign=sign)
    results=[]
    for i in range(2):
        Q=[sum((int(lifts[i,j])*Qs[j][k] for j in range(len(Qs))),F(0))
           for k in range(n+1)]
        with contextlib.redirect_stdout(io.StringIO()):
            result=pc.case('evaluated_stair_lattice',rows,m,r,q=q,sign=sign,prescribed_Q=Q)
        pair=[int(red[i,j]) for j in range(2)]
        g=math.gcd(*pair)
        sl.need([int(result['A']),int(result['B'])]==[x//g for x in pair],
                'same primitive pair as complete finite comparator')
        result['image_pair_gcd']=str(g)
        result['kernel_lift']=list(map(str,[int(lifts[i,j]) for j in range(lifts.ncols())]))
        result['raw_max_coefficient_bits']=max(abs(x.numerator).bit_length() for x in Q)
        results.append(result)
    det=abs(int(B.det()))
    v=pc.v2(det)
    # Localize only at odd integers. Its full rational coefficients are kept
    # in the polynomial lift; no absolute coefficient is silently dropped.
    alpha,beta,gamma=int(B[0,0]),int(B[0,1]),int(B[1,1])
    sl.need(B[1,0]==0 and alpha%2 and pc.v2(gamma)==v,'binary image chart')
    modulus=1<<v
    residue=beta*pow(alpha,-1,modulus)%modulus
    sl.need(sum(row['k'] for row in rows)>v and (rows[0]['u']+residue)%modulus==0,
            'image residue is certified by the same complete original prefix')
    pa,pb=positive_minimum(residue,modulus)
    c1=F(pa,alpha); c2=F(pb-c1*beta,gamma)
    sl.need(c1.denominator%2 and c2.denominator%2,'odd localization only')
    l=[c1*int(T[nz[0],j])+c2*int(T[nz[1],j]) for j in range(T.ncols())]
    Q=[sum((l[j]*Qs[j][k] for j in range(len(Qs))),F(0)) for k in range(n+1)]
    with contextlib.redirect_stdout(io.StringIO()):
        positive=pc.case('positive_evaluated_lattice',rows,m,r,q=q,sign=sign,prescribed_Q=Q)
    pg=math.gcd(pa,pb)
    sl.need([int(positive['A']),int(positive['B'])]==[pa//pg,pb//pg], 'positive pair lift')
    sl.need(int(positive['A'])>0 and int(positive['B'])>0 and int(positive['linear_form'])>0,
            'nonvanishing for every positive source')
    positive.update(modulus=str(modulus),residue=str(residue),raw_pair=list(map(str,[pa,pb])),
                    minimum_height=str(max(pa,pb)),raw_target_gain=v-math.log2(max(pa,pb)),
                    kernel_lift=list(map(str,l)),image_lift_coefficients=list(map(str,[c1,c2])))
    rec=dict(n=n,r=r,m=m,h=h,q=q,sign=sign,N=N,
             image_denominator=str(D),image_common=str(G),image_hnf=[[str(H[i,j]) for j in range(2)] for i in nz],
             normalized_image_det=str(det),normalized_image_det_v2=v,
             normalized_image_det_odd=str(det>>v),results=results,positive=positive)
    print('image',n,r,m,h,q,sign,'detbits',det.bit_length(), 'detv2',v,
          'gains',[round(x['paid_gain'],4) for x in results],
          'distinct',[x['endpoint_v2']!=x['residual_v2'] for x in results],flush=True)
    print('positive minimum',positive['V'],positive['height_bits'],round(positive['paid_gain'],4),
          'rawtarget',round(positive['raw_target_gain'],4),flush=True)
    return rec


if __name__=='__main__':
    for k in range(1,8):
        mod=1<<k
        for residue in range(1,mod,2):
            a,b=positive_minimum(residue,mod)
            brute=min(max(x,residue*x%mod) for x in range(1,mod))
            sl.need(max(a,b)==brute,'independent small exact optimum')
    for k in [8,16,64,256]:
        mod=1<<k
        a,b=positive_minimum(mod-1,mod)
        sl.need((a,b)==(mod//2,mod//2),'fixed positive source counterexample')
    out=[]
    cases=[(8,5,8),(12,8,12),(16,10,16),(24,16,24),(32,21,32)]
    for n,r,m in cases:
        out.append(sample(n,r,m))
        (OUTPUT/'stair_image.json').write_text(json.dumps(out,indent=1)+'\n')
    for q,sign in [(3,-1),(5,1)]:
        out.append(sample(12,8,12,q=q,sign=sign))
        (OUTPUT/'stair_image.json').write_text(json.dumps(out,indent=1)+'\n')
