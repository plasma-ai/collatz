"""Exact scope tests for a forward repair of the modulo-three inverse obstruction."""

import json
from fractions import Fraction as Q
from .common import output_path

from .multijump_test import need


def joins(x, endpoint):
    n=x
    odds=0
    for t in range(10000):
        if n == endpoint:
            return t,odds,Q(2**t,3**odds)
        if n == 1:
            return None
        bit=n%2
        odds += bit
        n=(3*n+1)//2 if bit else n//2
    raise RuntimeError('finite first-test trajectory did not terminate')


def forward_case(n):
    need(n%6 == 3, 'odd source divisible by three')
    q=(3*n+1)//2
    need(q%9 == 5, 'forward residue is five modulo nine')
    # Every inverse edge from a multiple of three is a doubling edge.
    for k in range(20):
        x=2**k*n
        need((2*x-1)%3 != 0, 'odd inverse is unavailable')
        need(k == 0 or x%2 == 0, 'nonempty inverse word misses odd phase')
    candidates=[]
    hits=[]
    for x in range(395,12*(q+1),206):
        candidates.append(x)
        hit=joins(x,q)
        if hit is None or hit[2] > 12:
            continue
        length,odds,price=hit
        m=-17+9*(x+17)//206
        need((x+17)%206 == 0 and m > 0, 'literal positive phase companion')
        need(Q(m+1,n+1) < Q(81,103), 'full original forward price is paid')
        hits.append(dict(ancestor=x,clock=length,odds=odds,inverse_price=str(price),
                         original_price=str(Q(3,2)*price),companion=m))
    return dict(original=n,forward=q,unshifted_odd_guard=(n%206 == 189),
                candidates=len(candidates),paid_hits=hits)


def lower_ceiling(s):
    need(s%102 == 89, 'same phase exponent')
    k=2
    while 2*Q(4,3)**(k+1)*Q(2,3)**s <= 12:
        k += 1
    modulus=3**s
    lift=(-4*pow(103*2**(2*k+1),-1,modulus))%modulus
    if lift%2:
        lift += modulus
    n=1+103*3**k*lift
    word='EO'*(k-2)+'EEEOO'+'O'*s
    x=n
    price=Q(1)
    peak=price
    for char in word:
        if char == 'E':
            x *= 2
            price *= 2
        else:
            need((2*x-1)%3 == 0, 'each tuned division is literal')
            x=(2*x-1)//3
            price *= Q(2,3)
        peak=max(peak,price)
    need(x%206 == 189 and x >= 395, 'same target phase at lower final ceiling')
    need(9 < price <= 12, 'exact lowered ceiling')
    need(n%9 == 1, 'tuned source is not the shifted multiple-of-three source')
    return dict(s=s,k=k,original=str(n),lift=str(lift),endpoint=str(x),
                price=str(price),peak=str(peak),original_mod9=n%9)


def main():
    cases=[forward_case(n) for n in (3,9,27,33,81,189,243,729,2187)]
    tuned=[lower_ceiling(s) for s in (89,191)]
    result=dict(forward_cases=cases,lower_ceiling_tuned=tuned,
                scope='finite convergent controls; no prescribed divergent-source acquisition theorem')
    output_path(__file__).write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(dict(forward_cases=cases,tuned=[{k:v for k,v in t.items() if k in ('s','k','original_mod9')} for t in tuned]),indent=2))


if __name__ == '__main__':
    main()
