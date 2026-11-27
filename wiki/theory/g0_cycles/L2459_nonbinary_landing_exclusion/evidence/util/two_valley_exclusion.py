"""Complete finite remainder for A^r B^s A^t B^u, all exponents positive.

The proof reduces any ordinary source to K<145. The 21845 count
separations here are exact, including the certifications of the floors.
"""
from decimal import Decimal, localcontext



def main():
    # Infinite part constants: U1<=U0^(9/8), hence K<3log2(U0)+3.
    require(9**8<8**9 and 27**2>2**9 and 25<32, 'height powers')
    require((65536-3)//3 > 18433+6*16, 'large K endpoint')
    require(65536>36, 'large K derivative with ln2>1/2')
    # At fixed S, only the greatest positive-conductor R need be tested.
    # Smaller R makes the fractional conductor still larger.
    with localcontext() as ctx:
        ctx.prec=70
        alpha=(Decimal(32)/27).ln()/(Decimal(9)/8).ln()
        q=1;last=0
        for s in range(1,21846):
            r=int(alpha*s)
            q*=3**(2*(r-last)+3);last=r
            p=2**(3*r+5*s);d=p-q
            require(d>0 and 9*q>8*p, 'greatest positive R')
            require(d*2**32>=p, 'finite conductor separation')
    # Umin<11S*2^32/27<2^47 and therefore K<144.
    require(21845<2**15 and 11<27, 'minimum upper bound')
    counts=0;words=0;integers=[];closest=None
    for R in range(1,73):
        for S in range(1,49):
            k=2*R+3*S;a=3*R+5*S
            if k>=145:
                continue
            delta=2**a-3**k
            if delta<=0:
                continue
            counts+=1
            # One valley is included independently, not delegated.
            c=11*(32**S-27**S)//5
            require(5*c==11*(32**S-27**S), 'B-run numerator')
            nu=8**R*c
            require(nu%delta!=0, 'one-valley ordinary source')
            words+=1
            if R<2 or S<2:
                continue
            for r in range(1,R):
                t=R-r
                for s in range(1,S):
                    u=S-s
                    c1=8**r*(11*(32**s-27**s)//5)
                    c2=8**t*(11*(32**u-27**u)//5)
                    m2=9**t*27**u;d1=8**r*32**s
                    nu=m2*c1+c2*d1
                    words+=1
                    if nu%delta==0:
                        integers.append([r,s,t,u,nu//delta])
                    # Independent literal shortcut numerator for every row.
                    ns=0;shift=0
                    for rr,ss in ((r,s),(t,u)):
                        # A^rr: N=5*(9^rr-8^rr), denominator8^rr.
                        ns=9**rr*ns+5*(9**rr-8**rr)*2**shift
                        shift+=3*rr
                        # B^ss: N=(19/5)*(32^ss-27^ss).
                        ns=27**ss*ns+(19*(32**ss-27**ss)//5)*2**shift
                        shift+=5*ss
                    require(ns==4*nu-5*delta and shift==a, 'independent numerator identity')
    require(not integers, 'ordinary two-valley counterexample')
    data={'separation_max_S':21845,'separation_denominator':2**32,
          'coarse_max_K_exclusive':65536,'finite_max_K_exclusive':145,
          'positive_count_cells':counts,'presented_words_checked':words,
          'ordinary_sources':integers}
    return data
