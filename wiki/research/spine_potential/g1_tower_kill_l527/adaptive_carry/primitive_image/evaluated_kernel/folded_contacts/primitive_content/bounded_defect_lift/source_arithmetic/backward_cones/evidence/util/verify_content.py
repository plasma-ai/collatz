"""Cross-check modular content bounds against literal letters and rational determinants."""
import json
import math
from fractions import Fraction as Q
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)
from flint import fmpq, fmpq_mat, fmpz_mat
from content_bound import heads_mod, build_blocks


def require(condition,message):
    if not checker.check(message, bool(condition)):
        raise AssertionError(message)


def literal_heads(maxk):
    word='1110'
    cuts={4:0}
    for i in range(2*maxk):
        word+='1'*(7+5*i+i.bit_count()%2)+'0'+'11010'*(5+i)
        if i%2:
            cuts[len(word)]=(i+1)//2
    heads=[]
    carry,odds=0,0
    for t,letter in enumerate(word):
        if letter=='1':
            carry=3*carry+2**t
            odds+=1
        if t+1 in cuts:
            k=cuts[t+1]
            require(odds==16*k*k+37*k+3,"literal exponent")
            heads.append(Q(carry+2**(t+1),3**(16*k*k+37*k)))
    return heads


def run():
    checks=0
    for N in (4,6):
        heads=literal_heads(2*N-1)
        lam=Q(3**32,2**40)
        for j in range(1,N):
            mod=3**(32*j)-2**(40*j)
            via_blocks=heads_mod(2*N-1,mod,build_blocks(2*N-1))
            for x,y in zip(heads,via_blocks):
                require(x.numerator*pow(x.denominator,-1,mod)%mod==y,"literal heads equal block heads")
        # Direct rational Gaussian determinant versus the unit-scaled matrix.
        for x in (0,1):
            raw=fmpq_mat(N,N,[fmpq((lam**((1+i+j)*(i+j)//2)*(27*x+heads[1+i+j])).numerator,
                                   (lam**((1+i+j)*(i+j)//2)*(27*x+heads[1+i+j])).denominator)
                                  for i in range(N) for j in range(N)]).det()
            stripped=fmpq_mat(N,N,[fmpq((lam**(i*j)*(27*x+heads[1+i+j])).numerator,
                                        (lam**(i*j)*(27*x+heads[1+i+j])).denominator)
                                       for i in range(N) for j in range(N)]).det()
            exp=sum((1+i)*i//2 for i in range(N))+sum(j*(j-1)//2+j for j in range(N))
            require(raw==stripped*fmpq(lam.numerator,lam.denominator)**exp,"row and column stripping identity")
            checks+=1
    # Every stored leading-factor witness eliminates all its primes.
    constants_alone=[]
    for N in (4,6,10,18,34):
        rec=json.loads(OUTPUT.joinpath(f'content_bound_N{N}.json').read_text())
        require(len(rec['rows'])==N-1 and rec['all_prime_content_one'],"complete factor list")
        constant_only=True
        for j,row in enumerate(rec['rows'],1):
            delta=3**(32*j)-2**(40*j)
            require(j==row['j'] and int(row['modulus'])==delta,"exact leading factor")
            require(row['evaluations'][0]['x']==0,"first evaluation is constant coefficient")
            constant_only &= math.gcd(delta,int(row['evaluations'][0]['determinant_mod']))==1
            require(math.gcd(delta,*(int(e['determinant_mod']) for e in row['evaluations']))==1,"all content primes eliminated")
            checks+=1
        if constant_only:
            constants_alone.append(N)
    W=fmpz_mat(32,32,[3-((i+j).bit_count()%2) for i in range(32) for j in range(32)])
    wdet=int(W.det())
    require(wdet!=0,"nonzero residual determinant")
    omega=0
    reduced=abs(wdet)
    while reduced%3==0:
        omega+=1
        reduced//=3
    require(omega<10,"qualified ternary face applies at N=34")
    N=34
    l=Q(19,12)
    require(3**12>2**19,"rigorous logarithm lower bound")
    W2=fmpz_mat(N,N,[3-((1+i+j).bit_count()%2) for i in range(N) for j in range(N)])
    require(W2.det()%2!=0,"qualified binary face applies")
    S=sum((1+2*i)*(2*i)//2 for i in range(N))
    H=40*S+87*N*N+11*N
    k3=-37*N*N-38*N+31+omega
    bound=H-(32*S+3*N-k3)*l+Q(N,100)
    require(bound<0,"rigorous negative N=34 gain upper bound with C6=1")
    out=dict(checks=checks,order=34,W0_32_det=wdet,W0_32_valuation3=omega,
             ternary_unit_selection=(omega==0),H=H,k3=k3,
             content_one_orders=[4,6,10,18,34],constant_alone_orders=constants_alone,gain_upper_bound=str(bound),
             gain_upper_bound_decimal=float(bound))
    (OUTPUT / (Path(__file__).stem+'.json')).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    run()
