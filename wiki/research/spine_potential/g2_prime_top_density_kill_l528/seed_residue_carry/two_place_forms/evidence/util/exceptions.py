"""The pole counterexample, its arithmetic repair, and signed zero forms."""
from fractions import Fraction as F
from math import gcd

from .stage_period import affine,square_word
from .hankel import need,v2
from .macro_relations import kernel


def run():
    paired=[]
    for digits_text,deposit,epsilon in (("1101110",287,1),("1110110",251,0)):
        word=list(map(int,digits_text))
        need(affine(word)==(243,deposit,128),"GE_bin literal block map")
        # Polynomial coefficients after x=36m+31 and x'=36m'+31.
        need(243*31+deposit-128*31==36*(106+epsilon),
             "GE_bin normalized affine deposit")
        for a,b in ((3,-1),(5,1)):
            A,B,Q=affine(word,a,b)
            need(A==a**5 and Q==128,"control paired slope")
            if a==3:
                need(B==-deposit,"signed paired deposit")
            paired.append(dict(word=digits_text,multiplier=a,offset=b,A=A,B=B,Q=Q))
    digits=[0,1,0,0,1,1,1]
    f=[1,0,1,-1]
    need(all(sum(f[i]*digits[j+i] for i in range(4))==0 for j in range(4)),
         "seven binary coefficients satisfy the cubic relation")
    # Its recurrence continues with 2, so a finite binary prefix does not
    # certify a bounded real continuation.
    need(digits[4]+digits[6]==2,"next recurrence coefficient is nonbinary")
    def U(z): return z-z*z
    def V(z): return 1-z-z**3
    left,right=F(17,25),F(69,100)
    need(V(left)>0>V(right) and U(left)>0 and U(right)>0,
         "a noncancelled real pole inside the permitted interval")
    # Explicit ordinary positive common root in an abstract two-digit
    # recurrence. These are not the L4902 stage deposits.
    p,q,c,d=3,2,3,-2
    states=[1]
    for bit in digits:
        top=p*states[-1]+c+d*bit
        need(top%q==0,"toy retains one ordinary source")
        states.append(top//q)
    vs=[(p-q)*x+c for x in states]
    need(sum(f[i]*vs[i] for i in range(4))==0,
         "positive-integer annihilator root really occurs in the abstract class")
    whole_kernel=kernel([digits[j:j+5] for j in range(3)],5)
    need(all(sum(g[i]*vs[i] for i in range(5))==0 for g in whole_kernel),
         "every bank form vanishes at the toy positive integer source")
    records=[]
    for a,b in ((3,1),(3,-1),(5,1)):
        for D in (8,9,11,20,40,80,128):
            p,c,q=affine(square_word(D,True),a,b)
            _,c1,_=affine(square_word(D,False),a,b)
            d=c1-c
            need(d == -b*(1<<(2*D+2))*a**(4*D+6),"signed two-prime commutator formula")
            K=p**3-p*p*q-q**3
            need(gcd(K,q*(p-q)*d)==1,"pole denominator coprime to the complete divisibility numerator")
            ell=q.bit_length()-1
            need(v2(p**3-1)<ell and v2(p**3+1)<ell,
                 "K cannot equal either unit")
            need(abs(K)>1,"nonunit cubic denominator")
            root=-F(c,p-q)-F(d*q*(p-q),K)
            need(root.denominator>1,"this potential common root is not an ordinary integer")
            records.append(dict(multiplier=a,offset=b,D=D,
                                plus_valuation=v2(p**3-1),minus_valuation=v2(p**3+1),ell=ell,
                                positive_root=root>0,denominator_bits=root.denominator.bit_length()))
    # If a true signed cycle is used as the macro word, its translated
    # value v=(p-q)x+c is zero, so the consumer has no nonzero witness.
    signed=[]
    for n in (5,17):
        word=[];x=n
        for _ in range(100):
            bit=x%2;word.append(bit)
            x=(3*x-1)//2 if bit else x//2
            if x==n:break
        else: raise ArithmeticError("signed cycle did not close")
        p,c,q=affine(word,3,-1)
        need((p-q)*n+c==0,"signed cycle zero forms survive")
        signed.append(dict(source=n,length=len(word),p=p,q=q,c=c))
    result=dict(paired_controls=paired,
                pole=dict(digits=digits,f=f,bracket=[str(left),str(right)],next_digit=2),
                abstract_positive_root=dict(p=3,q=2,c=3,d=-2,source=1,states=states),
                repaired_fixture_checks=records,signed_cycles=signed)
    return result
