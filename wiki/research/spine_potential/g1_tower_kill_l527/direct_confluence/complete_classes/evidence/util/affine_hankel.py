"""Confluent affine Hankel forms on balanced growing-run formal sources.

Every coefficient, determinant and valuation is exact. One fixed two-adic
residue per infinite word is used below its certified precision. The full
contact lift includes all coefficients and the declared weight.
"""
from pathlib import Path
from math import gcd,isqrt,lcm
import json
import joint_common as H
from joint_common import fmpq,fmpq_mat,require
from common import v2

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)

def vpow2den(q):
    den=int(q.denominator)
    require(den&(den-1)==0,'confluent affine coefficients have only dyadic denominators')
    return den.bit_length()-1

def family(c,stages):
    count=max(stages)+20
    d=[None]+[i+8 for i in range(1,count+1)]
    e=[None]+[(3**d[i]).bit_length()-1-d[i]-c for i in range(1,count+1)]
    require(all(x>=1 for x in e[1:]),'every declared even block is nonempty')
    require(all(e[i+1]-e[i] in (0,1) for i in range(1,count)),'bounded even increments')
    aa=[None]+[fmpq(3**d[i],2**(d[i]+1+e[i])) for i in range(1,count+1)]
    bb=[None]+[fmpq(2**e[i]-1,2**(d[i]+1+e[i])) for i in range(1,count+1)]
    pp=[None,fmpq(1,2**d[1])]
    qq=[None,fmpq(0)]
    for i in range(1,count):
        pp.append(aa[i]*pp[-1]);qq.append(aa[i]*qq[-1]+bb[i])
    h=c+1
    odd_power=h*(h-1)*(4*h-5)//6
    require(odd_power>=0,'fixed ternary determinant clearing exponent')
    rows=[]
    for j in stages:
        P=[fmpq(1)];R=[fmpq(0)]
        for ell in range(2*h-2):
            P.append(aa[j+ell]*P[-1])
            R.append(aa[j+ell]*R[-1]+bb[j+ell])
        scales=[P[ell]/aa[j]**ell for ell in range(2*h-1)]
        val=[-v2(z) for z in scales]
        require(all(val[i+2]-2*val[i+1]+val[i]>=1 for i in range(len(val)-2)),
                'strictly convex binary entry valuations')
        M0=fmpq_mat([[R[r+s]/scales[r+s] for s in range(h)] for r in range(h)])
        J=fmpq_mat([[aa[j]**(r+s) for s in range(h)] for r in range(h)])
        scale=3**odd_power
        T0=scale*M0.det()
        T1=scale*(M0+J).det()
        rel=T1-T0
        require(scale*(M0+2*J).det()==T0+2*rel,'complete determinant is affine after rank-one cancellation')
        A=rel*pp[j]
        B=T0+rel*qq[j]
        M=max(vpow2den(A),vpow2den(B))
        a=int(A*2**M);b=int(B*2**M)
        nu=M+h*val[h-1]
        require(a!=0 or b!=0,'nontrivial complete original affine form')
        g=gcd(a,b)
        margin=nu-v2(g)-(abs(a//g)+abs(b//g)).bit_length()
        # Fixed full contact K(10,10), coefficient weight2^10.
        first=2**e[1]-1
        Au=2**10;Av=3**10;Bv=3*2**9*first
        index=Au*Bv
        x=Bv*a-Av*b;y=Au*b
        # Q=x z^10+y, R=y c9 z^9.
        img=(index*a,index*b)
        require((Au*x+Av*y,Bv*y)==img,'complete fixed-contact adjugate image lift')
        norm2=2**20*(x*x+y*y+(y*first)**2)+img[0]**2+img[1]**2
        joint=nu+v2(index)-isqrt(2*norm2).bit_length()
        rows.append(dict(c=c,h=h,j=j,d=d[j],even=e[j],denominator_power=M,
                         determinant_v2=h*val[h-1],cleared_value_v2=nu,
                         ternary_power=odd_power,a=a,b=b,primitive_margin=margin,
                         real_affine_height_log2=(abs(a)+abs(b)).bit_length()-M,
                         lift_index=index,lift_coefficients=[x,y,y*first],
                         joint_norm2=norm2,joint_guaranteed=joint,
                         entry_valuations=val))
    state_precision=max(max(vpow2den(pp[j+ell]),vpow2den(qq[j+ell]))
                        for j in stages for ell in range(2*h-1))+4
    prec=max(max(r['cleared_value_v2'] for r in rows)+4,state_precision)
    modulus=1<<prec
    Cmod=0;k=E=0
    tail=None
    for i in range(1,count+1):
        k+=d[i]
        if k+E>=prec:
            tail=k+E;break
        Cmod-=pow(2,k+E,modulus)*(2**e[i]-1)*pow(3,-k,modulus)
        Cmod%=modulus
        E+=e[i]
    require(tail is not None and tail>=prec,'the entire formal tail lies beyond fixed precision')
    for r in rows:
        require(v2(r['a']*Cmod+r['b'])==r['cleared_value_v2'],
                'unique anti-diagonal valuation at the unchanged formal source')
        j=r['j']
        for ell in range(2*h-1):
            z=pp[j+ell]*Cmod+qq[j+ell]
            require(v2(z)==0,'every normalized state used by the determinant is odd')
        print('DET',{k:r[k] for k in ('c','h','j','determinant_v2','primitive_margin',
                                      'real_affine_height_log2','joint_guaranteed')},flush=True)
    return dict(c=c,h=h,precision=prec,Cmod=Cmod,rows=rows)

if __name__=='__main__':
    out=[]
    for c in (0,1,2,3,4):
        out.append(family(c,(10,20,40,80,160)))
        (HERE/'affine_hankel.json').write_text(json.dumps(out,indent=1))

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
