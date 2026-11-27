"""Matched bounded-defect jets: exact valuation and the paid stride budget.

This tests a proposed extension of the structured Hankel argument. Negative
budget coefficients are lower estimates before any extra odd content; they
are not upper bounds on primitive gains and do not refute irrationality.
"""
from pathlib import Path

OUTPUT=Path(__file__).resolve().parents[1]/'output'
OUTPUT.mkdir(exist_ok=True)
import json
from math import log2
from flint import fmpz_mat

checks=0


def require(ok,why):
    global checks
    checks+=1
    if not ok:raise AssertionError(why)


def valuation(z):
    require(z!=0,'nonzero integer determinant')
    return (abs(z)&-abs(z)).bit_length()-1


def choose2(k):return k*(k-1)//2


def exact(N,stride,pattern,a=0):
    require(len(pattern)==stride and a%stride==0 and pattern[0]==0,
            'matched complete future jets at every sampled matrix entry')
    eps=lambda k:pattern[k%stride]
    E=[0]
    def extend(k):
        while len(E)<=k:E.append(E[-1]+eps(len(E)))
    extend(a+2*stride*(N-1)+N+1)
    nodes=[]
    for ell in range((N+1)//2):
        base=10*choose2(ell)+38*ell+E[ell]
        nodes.extend([(38+10*ell,base),(43+10*ell,base+28+5*ell)])
    nodes=nodes[:N]
    predicted=sum(t+(a+2*stride*(N-1-j))*s for j,(s,t) in enumerate(nodes))
    maximum=a+2*stride*(N-1)
    B=10*choose2(maximum)+E[maximum]
    precision=B*N+predicted+1
    modulus=2**precision
    five=pow(5,-1,modulus)
    f=[];k=0
    while True:
        extend(k)
        base=10*choose2(k)+38*k+E[k]
        if base>=precision:break
        e0=8*choose2(k)+27*k+E[k]
        e1=8*choose2(k)+30*k+E[k]+15
        t0=(-51*pow(2,base,modulus)*five*pow(3,-e0,modulus))%modulus
        t1=(7*pow(2,base+28+5*k,modulus)*five*pow(3,-e1,modulus))%modulus
        f.append((t0+t1)%modulus);k+=1
    require(k>maximum,'source truncation includes every coefficient head')
    heads=[0]
    for t in f:heads.append((heads[-1]+t)%modulus)
    source=heads[-1]
    mat=[]
    for i in range(N):
        row=[]
        for j in range(N):
            k=a+stride*(i+j)
            d2=10*choose2(k)+E[k]
            d3=8*choose2(k)+E[k]
            row.append((pow(2,B-d2,modulus)*pow(3,d3,modulus)*(source-heads[k]))%modulus)
        mat.append(row)
    det=int(fmpz_mat(mat).det())
    require(valuation(det)==B*N+predicted,'full specialized determinant has predicted finite valuation')
    return dict(N=N,stride=stride,pattern=pattern,a=a,source_precision=precision,
                retained_terms=len(f),scaled_entry_binary_clear=B,
                unscaled_det_valuation=predicted,integer_det_valuation=valuation(det))


def main():
    rows=[]
    for N in (2,4,6):
        for pattern in ([0],[0,1]):rows.append(exact(N,len(pattern),pattern))
    rows.append(exact(4,4,[0,1,1,0]))
    rows.append(exact(4,2,[0,1],a=4))
    budgets=[]
    # With N=2n and a/n -> s, the leading valuation-minus-height
    # estimate is (A-B log2 3)(s^2+4st+16t^2/3)+As+A(1+4t)/3.
    for A,B in ((10,8),(11,9)):
        for t in (1,2,3,4):
            rate=(A-B*log2(3))*16*t*t/3+A*(1+4*t)/3
            derivative=4*t*(A-B*log2(3))+A
            # Exact inequalities log2(3)>19/12 and <8/5 suffice for
            # the signs used in the argument; check them as integers.
            require(3**12>2**19 and 3**5<2**8,'rational logarithm bounds')
            if t>=2:
                # Replace log2(3) by its smaller rational bound to get
                # a strict upper bound for this budget coefficient.
                numerator=(12*A-19*B)*16*t*t+12*A*(1+4*t)
                require(numerator<0,'stride at least two cannot certify a positive cubic margin by this estimate')
                require(4*t*(12*A-19*B)+12*A<0,'nonnegative starting shift only worsens this estimate')
            else:
                require((5*A-8*B)*16+5*A*5>0,'unit-stride coefficient is positive')
            budgets.append(dict(A=A,B=B,stride=t,rate=rate,center_derivative=derivative))
    (OUTPUT/(Path(__file__).stem+'.json')).write_text(json.dumps(dict(checks=checks,rows=rows,budgets=budgets),indent=2)+'\n')
    print('PASS',checks,'matched-jet valuation and exact budget-sign checks',flush=True)
    for row in budgets:print(json.dumps(row),flush=True)


if __name__=='__main__':main()
