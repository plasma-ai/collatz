"""Finite remainder for (A^p B^q)^j B^s, arbitrary positive p,q,j,s.

For expanding C=A^p B^q and j>=2, the proof gives K<102.
For contracting C, repeated-block landing directly contradicts j>=2.
The j=1 and s=0 reductions are the retained one-valley exclusion.
"""
from fractions import Fraction



def main():
    require(3**5<2**8, 'log2(3)<8/5')
    require(27**2>2**9, 'log2(27)>9/2')
    require(Fraction(44,21)<Fraction(9,4), 'height coefficient')
    require(Fraction(9,4)*(18433+6*16)+4<65536, 'large K endpoint')
    require(Fraction(27,65536)<1, 'large K derivative using ln2>1/2')
    require(Fraction(44*47+65,21)<102, 'finite K endpoint')
    # Reuse the proven *inequality*, not a cached success marker:
    # every count class is recomputed by the owning evidence entry point.
    rows=0;contracting_rows=0;largest_numerator=0
    examples=[]
    for p in range(1,51):
        for q in range(1,34):
            kc=2*p+3*q;ac=3*p+5*q
            M=3**kc;D=2**ac
            c=11*8**p*(32**q-27**q)//5
            require(5*c==11*8**p*(32**q-27**q), 'C constant')
            for j in range(2,102//kc+1):
                for s in range(1,35):
                    k=j*kc+3*s;a=j*ac+5*s
                    if k>=102:
                        continue
                    delta=2**a-3**k
                    if delta<=0:
                        continue
                    geom=(M**j-D**j)//(M-D)
                    require(geom*(M-D)==M**j-D**j, 'geometric identity')
                    bconst=11*(32**s-27**s)//5
                    nu=27**s*c*geom+bconst*D**j
                    require(nu%delta!=0, 'finite ordinary repeated source')
                    # Independently iterate the original A/B affine rows.
                    nx=0;shift=0
                    for jj in range(j):
                        nx=9**p*nx+5*(9**p-8**p)*2**shift;shift+=3*p
                        nx=27**q*nx+(19*(32**q-27**q)//5)*2**shift;shift+=5*q
                    nx=27**s*nx+(19*(32**s-27**s)//5)*2**shift;shift+=5*s
                    require(nx==4*nu-5*delta and shift==a, 'literal numerator replay')
                    u=Fraction(nu,delta)
                    z=(M-D)*u+c
                    require(u>Fraction(11,5) and z>0, 'minimum position')
                    if M<D:
                        require(z<c<Fraction(11,5)*D<D**j, 'contracting repeat contradiction')
                        contracting_rows+=1
                    else:
                        require(z<2*M*u, 'expanding landing upper bound')
                        rows+=1
                    if (p,q,j,s) in ((2,1,2,1),(3,2,2,1),(1,1,2,1)):
                        examples.append({'p':p,'q':q,'j':j,'s':s,'U_min':str(u),
                                         'landing_shift':str(z),'required_divisor':D**j})
    data={'expanding_finite_presentations':rows,'contracting_controls':contracting_rows,
          'finite_K_exclusive':102,'examples':examples,'ordinary_sources':0}
    return data
