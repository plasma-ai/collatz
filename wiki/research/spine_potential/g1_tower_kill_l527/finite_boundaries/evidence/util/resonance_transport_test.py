"""Exact finite first test of strong-record transport; no all-exponent bound."""
from fractions import Fraction
from pathlib import Path
import json

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
CHECKS = 0


def check(ok, label):
    global CHECKS
    CHECKS += 1
    if not ok:
        raise AssertionError(label)


def v2(n):
    check(n != 0, 'nonzero valuation input')
    return (abs(n) & -abs(n)).bit_length()-1


def quality(a, K, c):
    exponent = 2*K-a
    if exponent >= 0:
        return Fraction(2**exponent, c*c)
    return Fraction(1, 2**(-exponent)*c*c)


def records(M, a_max, multiplier=3):
    out = {}
    for a in range(a_max+1):
        q = multiplier**a*M
        for K in range(1, q.bit_length()+1):
            c = (2**K-q) % 2**(K+1)
            check(c > 0 and c%2 and v2(q+c)==K, 'least exact offset')
            score = quality(a,K,c)
            if score>4:
                check(c<q, 'strong offset is below the numerator')
                out[(a,K,c)] = score
    return out


def hop(M, M1, d, k, A, a_max=20, multiplier=3):
    check(2**k*M1 == multiplier**d*M+A, 'exact affine edge')
    current=records(M1,a_max,multiplier)
    ancestor=records(M,a_max+d,multiplier)
    counts={'future':len(current), 'survives':0, 'lost':0, 'nonpositive_offset':0,
            'wrapped':0, 'canonical_survives':0, 'recovered_by_wrap':0, 'canonical_collisions':0}
    images=set()
    canonical_images=set()
    for (a,K,c),score in current.items():
        C=multiplier**a*A+2**k*c
        if C<=0:
            counts['nonpositive_offset']+=1
            continue
        check(v2(multiplier**(a+d)*M+C)==K+k,'valuation transport')
        pull=quality(a+d,K+k,C)
        check(pull == score*Fraction(2**(2*k),2**d)*Fraction(c*c,C*C),
              'full exact paid quality')
        least=(2**(K+k)-multiplier**(a+d)*M) % 2**(K+k+1)
        if C!=least:
            counts['wrapped']+=1
        canonical_quality=quality(a+d,K+k,least)
        if canonical_quality>4:
            counts['canonical_survives']+=1
            key=(a+d,K+k,least)
            check(key in ancestor and ancestor[key]==canonical_quality,'canonical ancestor record')
            if key in canonical_images:
                counts['canonical_collisions']+=1
            canonical_images.add(key)
            if pull<=4:
                counts['recovered_by_wrap']+=1
        if pull>4:
            counts['survives']+=1
            check(C==least,'strong ancestor has no modular wrap')
            key=(a+d,K+k,C)
            check(key in ancestor and ancestor[key]==pull,'exact surviving record')
            check(key not in images,'injective transport')
            images.add(key)
        else:
            counts['lost']+=1
    return counts


def main():
    rows=[]
    rows.append({'family':'seed_7_bank_reset','banks':[1,7],
                 'counts':hop(1,7,3,2,1)})
    for t in (1,2,3):
        N,K=216*t+1,162*t
        m0=(2**N-2**K-1)//81
        m1=(2**(N-3)-2**(K-3)+1)//9
        rows.append({'family':'two_scale_depth_2','N':N,'K':K,
                     'counts':hop(m0,m1,2,3,1)})
    A,B,r=9,8,2
    C=[0,1,17,217]
    N,K=2581,972
    banks=[(B**(r-j)*(2**N-2**K)-C[r-j+1])//A**(r-j+1)
           for j in range(r+1)]
    for j in range(r):
        rows.append({'family':'interior_gap_depth_2','hop':j,
                     'counts':hop(banks[j],banks[j+1],2,3,1,a_max=12)})
    for p,sign,cycle in ((3,1,[1]),(3,-1,[5,7]),(5,1,[1,3]),(5,1,[13,33,83])):
        totals=[]
        for j,m in enumerate(cycle):
            m1=cycle[(j+1)%len(cycle)]
            k=v2(p*m+sign)
            totals.append(hop(m,m1,1,k,sign,a_max=12,multiplier=p))
        rows.append({'family':'signed_cyclic_control','multiplier':p,
                     'offset':sign,'cycle':cycle,'hop_counts':totals})
    # Compose actual seed-seven anchor resets, including its eventual cycle.
    initial_bank=1
    x=7
    D=Ktotal=Atotal=0
    first_d=first_toll=None
    for j in range(8):
        d=v2(x+1)
        M=(x+1)//2**d
        even=3**d*M-1
        g=v2(even)
        x=even//2**g
        dnext=v2(x+1)
        M1=(x+1)//2**dnext
        toll=2**g-1
        k=g+dnext
        Atotal=3**d*Atotal+2**Ktotal*toll
        D+=d
        Ktotal+=k
        if first_d is None:
            first_d,first_toll=d,toll
        check(Atotal*3**first_d >= first_toll*3**D,'positive carry ratio lower bound')
        counts=hop(initial_bank,M1,D,Ktotal,Atotal,a_max=12)
        # For M=1, first d=3,toll=1 the exact squared raw upper bound is 28^2/2^D.
        if Fraction(28**2,2**D)<=4:
            check(counts['survives']==0,'all raw pullbacks eventually below cutoff')
        rows.append({'family':'actual_seed_7_composed','prefix':j+1,'D':D,
                     'K':Ktotal,'bank':M1,'counts':counts})
    # Weak positive scores are infinite, already at a=0, M=1.
    for K in range(1,40):
        check(quality(0,K,2**K-1)>1,'weak records do not form a finite resource')
    result={'checks':CHECKS,'kappa':'1/2','cutoff':'quality>1',
            'rows':rows,'scope':'Exact finite a ranges only (20 on first rows, 12 on the interior-gap and cyclic controls). The cutoff is expressed logarithmically; stored comparisons use squared rational qualities. No arithmetic gain beyond the paid pullback was found or claimed.'}
    (BASE/'resonance_transport_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
