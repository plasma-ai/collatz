"""Complete terminal E^s O^v payment test using least Hensel exponents.

The fixed intermediate y must satisfy y>=n+1 and n+1<2**N. Payment
forces 1<=s<v<N. A least exponent reaching N closes ALL later v.
The finite precision cap is not a proof: failure to reach a closing
condition raises an exception and produces no complete verdict.
"""
from fractions import Fraction as F
from math import lcm
from .common import write_result
from .full_normal_form import N, need, sign


def terminal(A,B,D,label,precision=None):
    precision=precision or N.bit_length()+16
    # y=(A*2**N+B)/D, D a pure power of3 in this application.
    need(sign(F(A,D)-F(512,729),F(B,D)+F(400,729))>=0,
         'the actual intermediate is at least n+1')
    k=0;dd=D
    while dd%3==0:
        dd//=3;k+=1
    need(dd==1,'declared pure ternary denominator')
    mod=3**precision
    raw=(A*pow(2,N,mod*D)+B)%(mod*D)
    need(raw%D==0,'whole intermediate is an ordinary integer')
    ymod=(raw//D)%mod
    if ymod%3==0:
        return {'label':label,'A':A,'B':B,'D':D,'complete':True,
                'reason':'3 divides y, so no final O is ever legal','payers':[]}
    a=1 if ymod%3==1 else 2
    period=2;power=3;z=(pow(2,a,mod)*ymod)%mod;g=4
    digits=[];tested=[];checkpoints=[];payers=[]
    closed=None
    for v in range(1,precision+1):
        need((z+1)%power==0,'current least exponent satisfies its whole guard')
        need(1<=a<=period,'least positive exponent range')
        if a>=N:
            closed={'v':v,'least_s':str(a),'least_s_bits':a.bit_length(),
                    'reason':'least_s>=N; monotonic least exponents close all later v'}
            break
        if v>=N:
            closed={'v':v,'least_s':str(a),'reason':'v>=N; q+1>=2**v exceeds original price'}
            break
        if a<v:
            # These are the only exponents not rejected by the exact s<v bound.
            qa=F(2**(a+v)*A,D*power)
            qb=F(2**v*(2**a*B+D),D*power)
            relation=sign(qa-F(512,729),qb+F(400,729))
            row={'v':v,'least_s':a,'q_plus_one_A':str(qa),'q_plus_one_B':str(qb),
                 'relation_to_original':relation}
            tested.append(row)
            if relation<0:payers.append(row)
        if v<=8 or v%500==0:
            # Separate modular-power replay at selected precisions.
            direct_raw=(A*pow(2,N,power*D)+B)%(power*D)
            need(direct_raw%D==0,'checkpoint intermediate denominator')
            need((pow(2,a,power)*(direct_raw//D)+1)%power==0,'independent checkpoint exponent replay')
            checkpoints.append({'v':v,'least_s_bits':a.bit_length()})
        if v==precision:
            break
        nextpower=power*3
        choices=[t for t in range(3) if ((z%nextpower)*pow(g,t,nextpower)+1)%nextpower==0]
        need(len(choices)==1,'unique next ternary digit for primitive root2')
        t=choices[0]
        digits.append(t)
        a+=t*period
        z=(z*pow(g,t,mod))%mod
        g=pow(g,3,mod)
        period*=3;power=nextpower
    need(closed is not None,'precision cap reached before an all-parameter closing condition')
    # Directly check the final residue at the stopping precision.
    v=closed['v'];p=3**v
    final_raw=(A*pow(2,N,p*D)+B)%(p*D)
    need(final_raw%D==0 and (pow(2,a,p)*(final_raw//D)+1)%p==0,'final independent modular replay')
    return {'label':label,'A':A,'B':B,'D':D,'complete':True,'closed':closed,
            'payers':payers,'price_tests':tested,'lift_digits':digits,
            'checkpoints':checkpoints,
            'scope':'every s>=1,v>=1 at this exact positive ordinary intermediate; no choice of a different first block'}


def intermediates():
    # All genuinely separated first blocks r<=3: derive the actual y,
    # rather than trusting a transcription of its constant coefficient.
    cases=[]
    for r,m,u in [(1,0,1),(1,0,2),(2,1,1),(2,1,2),(2,1,3),(3,0,1)]:
        a=F(2**(r+u)*3**m,2**m*3**u)
        b=-F(2**u*(2**r-1),3**u)-1
        D=lcm(a.denominator,b.denominator)
        A=int(a*D);B=int(b*D)
        need(raw_guard(A,B,D),'derived intermediate is native')
        cases.append((A,B,D,f'r{r}_m{m}_u{u}'))
    return cases


def raw_guard(A,B,D):
    return (A*pow(2,N,D)+B)%D==0


def run():
    cases=intermediates()
    rows=[]
    for A,B,D,label in cases:
        row=terminal(A,B,D,label)
        rows.append(row)
    result={'N_formula':'527+243*2^3940*(7429+2^2048)', 'rows':rows}
    write_result('hensel_terminal', result)
    return result
