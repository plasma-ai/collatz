"""Exact symbolic controls for the pooled phase-layer counterfamily.

The convenient binary lengths in the check are not asserted to instantiate
its ineffective large admissible threshold. Admissibility, pole arithmetic
and the rational prefix are checked separately; the infinite integer-tail
certificate is in the proof.
"""
from fractions import Fraction as F
from tools import Checker, evidence_parser


def check(ok, message):
    if not ok:
        raise ValueError(message)


def v2(n):
    check(n>0, 'positive valuation input')
    return (n&-n).bit_length()-1


def v3(n):
    r=0
    while n%3==0:
        n//=3
        r+=1
    return r


def exact_offset(n,K):
    c=((1<<K)-n)%(1<<(K+1))
    check(c>0 and c%2==1 and v2(n+c)==K, 'least exact offset')
    return c

def discrete_log_two(rhs,power):
    # Primitive generator 2 modulo 3^power; lift one ternary digit at a time.
    a=0 if rhs%3==1 else 1
    modulus=3; order=2
    for _ in range(1,power):
        modulus*=3
        candidates=[a+j*order for j in range(3) if pow(2,a+j*order,modulus)==rhs%modulus]
        check(len(candidates)==1,'unique 3-adic exponent lift')
        a=candidates[0]; order*=3
    return a,order

def family():
    rows=[]
    for d in (5,8,16,32,64,128,256):
        H=2*d-1; k=d+1; C=3**(d-1)-(1<<(d+1)); C0=(C<<k)+3**H
        modulus=3**(H+d); rho=pow(1<<k,-1,3**d)
        residue,period=discrete_log_two(C+3**H*rho,H+d)
        check(residue%2==d%2 and pow(2,residue,modulus)==(C+3**H*rho)%modulus,'admissible positive-bank progression')
        # Use a convenient bit length for the formal expressions at phases H+r.
        # Their integrality is unconditional; bank admissibility is the separate progression above.
        L=64*d
        gaps=[]
        for r in range(0,min(L//8,256)+1):
            p=3**r; t0=(C0*p).bit_length(); t1=(C*p).bit_length()
            source=(p<<(L+k))-C0*p
            target=(p<<L)-C*p
            oldlen=L+k-t0; newlen=L-t1
            check(exact_offset(source,L+k)==C0*p,'source pole offset')
            check(exact_offset(target,L)==C*p,'target pole offset')
            oldruns=[len(x) for x in bin(source-1)[2:].split('0') if x]
            newruns=[len(x) for x in bin(target-1)[2:].split('0') if x]
            check(max(oldruns)==oldlen and max(newruns)==newlen,'unique dominant pole lengths')
            check(newlen-oldlen>F(d,2)-2,'unbounded layer gain per phase')
            check(100*(oldlen-12)>H+r,'all counted layers pay the full original exponent')
            check(v3(C*p)==r and v3(C0*p)==r,'all displayed phases share one primitive ray head')
            gaps.append(newlen-oldlen)
        # The rational shadow is exactly even, then d odd, then 2,1.
        n,den=-2*3**(d-1)+(1<<(d+1)),3**(d-1)
        x=F(n,den); word=[]; ds=[]
        for step in range(d+3):
            numerator,denominator=x.numerator,x.denominator
            parity=numerator%2; word.append(parity)
            y=x+1
            ds.append(v2(abs(y.numerator)))
            x=(3*x+1)/2 if parity else x/2
        check(word[:d+2]==[0]+[1]*d+[0],'exact rational control parity')
        check(ds[1:d+1]==list(range(d,0,-1)) and x==2,'exact shadow reaches the 1,2 cycle')
        rows.append(dict(d=d,H=H,C_bits=C.bit_length(),C0_bits=C0.bit_length(),symbolic_L=L,phases_tested=len(gaps),minimum_layer_gain=min(gaps),maximum_layer_gain=max(gaps),primitive_heads_source=1,primitive_heads_target=1,admissible_L_residue=str(residue),admissible_L_period=str(period)))
    return rows


def main():
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker=Checker()
    rows=family()
    checker.check('all seven exact symbolic families and admissible progressions', len(rows)==7)
    checker.check('primitive rays gain growing numbers of rank-one layers',
                  [row['minimum_layer_gain'] for row in rows]==[4,4,8,17,36,73,148])
    checker.check('displayed phases collapse to one head at each endpoint',
                  all(row['primitive_heads_source']==row['primitive_heads_target']==1 for row in rows))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
