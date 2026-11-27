"""Exact arithmetic for the all-two insertion obstruction on a native source.

The universal proof is in L13143. This checks its primality,
order, height bound, literal source, and finite ordinary consumers.
"""
from math import isqrt, gcd
from pathlib import Path
from triple_spans import source, charge, require
import json

from locations import ASSETS, OUTPUT

HERE = OUTPUT


def prime_factors(n):
    out=[]; p=2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0: n//=p
        p+=1
    if n>1: out.append(n)
    return out


def check(ww):
    word,x,c,d=source(ww)
    require(charge(word,x,3)==[c]*len(x),'native source rows')
    require(c==14303 and d==5077565 and min(x)>c,'declared source')
    require(all(c%p for p in range(2,isqrt(c)+1)),'prime forcing')
    t=4*pow(3,-1,c)%c; order=7151
    require(pow(t,order,c)==1,'claimed order annihilates')
    factors=prime_factors(order)
    require(all(pow(t,order//p,c)!=1 for p in factors),'exact order')
    radius=max(max(x)-c-1,c-1)
    run=0
    while 4**(run+1)<=radius: run+=1
    total=len(x)*run
    require(total<order,'every positive padding count avoids the conductor')
    bound=(min(x)-1)//c
    tests=[]
    for n in range(1,bound+1,2):
        z=n; steps=0; maximum=z
        while z!=1:
            require(steps<10000,'finite ordinary check bound')
            z=3*z+1
            while z%2==0: z//=2
            maximum=max(maximum,z); steps+=1
        tests.append({'start':n,'odd_steps_to_one':steps,'maximum_odd_state':maximum})
    a=sum(word); k=len(word)
    require(all(gcd(c,2**(a+2*r)-3**(k+r))==1 for r in range(1,total+1)),
            'independent exact determinant conductor check')
    # One-site insertion of any same-count word with smaller affine
    # numerator: the new full native divisor is G*(2^A+3^K), larger
    # than the whole possible positive numerator difference.
    cofactor=2**a+3**k
    require(max(x)<cofactor,'single-site complete-copy insertion bound')
    out={'source_word':word,'source_states':x,'forcing':c,'D':d,
         'order_4_over_3':order,'order_prime_factors':factors,
         'strict_state_radius':radius,'individual_run_cap':run,
         'total_nonempty_padding_cap':total,'ordinary_minimum_cap':bound,
         'ordinary_checks':tests,'same_count_copy_cofactor':cofactor,
         'single_site_strict_affine_contraction_excluded':True}
    print(json.dumps({k:v for k,v in out.items() if k not in
          ('source_states','source_word','ordinary_checks')},indent=2))
    return out


def main():
    target=json.loads((HERE/'minplus_profiles.json').read_text())[0]['best']['target_word']
    out=[check([1]*8+[2,2]+[1]*5+[3,7]),check(target)]
    (HERE/'padding_barrier.json').write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':main()
