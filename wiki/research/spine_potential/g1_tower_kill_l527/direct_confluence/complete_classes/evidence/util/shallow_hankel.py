"""Exact normalized Hankel test on deep runs separated by shallow pairs.

One fixed formal source has stages O^(4i+8) E (O E)^i, i>=1.
All full-prefix coefficients, odd content and joint lift costs are paid.
"""
from pathlib import Path
from math import gcd,isqrt
import json
from joint_common import fmpq,fmpq_mat,require
from common import v2

HERE=Path(__file__).resolve().parents[1]/'output'
HERE.mkdir(parents=True,exist_ok=True)

def dyadic(q):
    d=int(q.denominator)
    require(d&(d-1)==0,'dyadic affine coefficient')
    return d.bit_length()-1

def main():
    stages=(10,20,40,80)
    orders=(2,3,4,6,8,12)
    count=max(stages)+2*max(orders)+10
    aa=[None]+[fmpq(3**(5*i+8),2**(6*i+13)) for i in range(1,count+1)]
    bb=[None]+[(2-fmpq(3,2)*fmpq(3,4)**i)/2**(4*i+12) for i in range(1,count+1)]
    ratio=fmpq(243,64)
    require(all(aa[i+1]/aa[i]==ratio for i in range(1,count)), 'exact stage ratio')
    pp=[None,fmpq(1,2**12)];qq=[None,fmpq(0)]
    for i in range(1,count):
        pp.append(aa[i]*pp[-1]);qq.append(aa[i]*qq[-1]+bb[i])
    rows=[]
    for j in stages:
        for h in orders:
            P=[fmpq(1)];R=[fmpq(0)]
            for ell in range(2*h-2):
                P.append(aa[j+ell]*P[-1])
                R.append(aa[j+ell]*R[-1]+bb[j+ell])
            gamma=[P[ell]/aa[j]**ell for ell in range(2*h-1)]
            require(all(gamma[ell]==ratio**(ell*(ell-1)//2) for ell in range(2*h-1)), 'local clock factors')
            M0=fmpq_mat([[R[r+s]/gamma[r+s] for s in range(h)] for r in range(h)])
            J=fmpq_mat([[aa[j]**(r+s) for s in range(h)] for r in range(h)])
            D=5*h*(h-1)*(4*h-5)//6
            T0=3**D*M0.det();rel=3**D*(M0+J).det()-T0
            require(3**D*(M0+2*J).det()==T0+2*rel,'rank-one affine determinant')
            A=rel*pp[j];B=T0+rel*qq[j]
            M=max(dyadic(A),dyadic(B));a=int(2**M*A);b=int(2**M*B)
            nu=M+3*h*(h-1)*(h-2)
            require(a!=0 or b!=0,'nonzero affine form')
            g=gcd(a,b)
            require(b%3!=0,'constant coefficient is a ternary unit by the unique diagonal term')
            require(a!=0 and int(rel.numerator)%(g>>v2(g))==0,
                    'complete odd content divides the local determinant coefficient')
            primitive=nu-v2(g)-(abs(a//g)+abs(b//g)).bit_length()
            # Fixed K(13,13), F=z^12+O(z^13), wc=2^13.
            Au=2**13;Av=3**13;Bv=3*2**12;index=Au*Bv
            x=Bv*a-Av*b;y=Au*b
            require((Au*x+Av*y,Bv*y)==(index*a,index*b),'complete original-image lift')
            norm2=2**26*(x*x+2*y*y)+index*index*(a*a+b*b)
            joint=nu+v2(index)-isqrt(2*norm2).bit_length()
            # Also divide the entire contact's integer gcd, an admissible improvement.
            full_gcd=gcd(x,y)
            primitive_joint=nu+v2(index)-v2(full_gcd)-isqrt(2*norm2//full_gcd**2).bit_length()
            row=dict(j=j,h=h,a=a,b=b,denominator_power=M,value_v2=nu,
                     affine_height_log2=(abs(a)+abs(b)).bit_length()-M,
                     determinant_v2=nu-M,primitive_margin=primitive,
                     local_affine_coefficient=str(rel),
                     joint_guaranteed=joint,primitive_joint_guaranteed=primitive_joint,
                     odd_content_bits=(g>>v2(g)).bit_length(),lift_coefficients=[x,y,y],
                     joint_norm2=norm2,ternary_power=D)
            rows.append(row)
            print('DEEP',{k:row[k] for k in ('j','h','primitive_margin','joint_guaranteed','primitive_joint_guaranteed','odd_content_bits')},flush=True)
    state_precision=max(max(dyadic(pp[j+ell]),dyadic(qq[j+ell]))
                        for j in stages for ell in range(2*max(orders)-1))+4
    precision=max(state_precision,max(r['value_v2'] for r in rows)+4)
    modulus=1<<precision;Cmod=0;k=E=0;tail=None;term=1
    minv3=pow(modulus,-1,3)
    def odd_step(value):
        value*=2
        value+=(-value*minv3)%3*modulus
        return (value//3)%modulus
    for i in range(1,count+1):
        for _ in range(4*i+8):term=odd_step(term)
        k+=4*i+8
        for s in range(i+1):
            if s:k+=1;term=odd_step(term)
            if k+E>=precision:
                tail=k+E;break
            Cmod=(Cmod-term)%modulus
            E+=1;term=(2*term)%modulus
        if tail is not None:break
    require(tail is not None and tail>=precision,'entire source tail beyond declared precision')
    for r in rows:
        require(v2(r['a']*Cmod+r['b'])==r['value_v2'],'exact anti-diagonal determinant valuation on one source')
        for ell in range(2*r['h']-1):
            require(v2(pp[r['j']+ell]*Cmod+qq[r['j']+ell])==0,'odd normalized deep state')
    (HERE/'shallow_hankel.json').write_text(json.dumps(dict(precision=precision,Cmod=Cmod,rows=rows),indent=1))
    print('All full-prefix and odd-state checks passed.',flush=True)

if __name__=='__main__':main()

if __name__ == "__main__":
    from common import C
    raise SystemExit(C.finish())
