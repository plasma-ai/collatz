"""Exact threshold and already-declared prime-obstruction stress case."""
from nonvanishing_paths import OUTPUT, ROOT, SUPPORT
from checks import require
from itertools import combinations
from math import comb, gcd
from pathlib import Path
import json

K=11680
require((2**55299*K**17 < 3**(3*K+3)), 'prime_count: 2**55299*K**17 < 3**(3*K+3)')
require((18**17 < 27*17**17), 'prime_count: 18**17 < 27*17**17')
# The ratio 27*(K/(K+1))**17 is increasing, so the comparison persists.

A,K=23,14
D=2**A-3**K
primes=(79,45641)
require((D==primes[0]*primes[1] and gcd(A,K)==1), 'prime_count: D==primes[0]*primes[1] and gcd(A,K)==1')
coeff=[3**(K-1-j) for j in range(K)]
pow2=[2**j for j in range(A)]
counts={p:0 for p in primes}
witness={}
both=0
N=0
for cuts in combinations(range(1,A),K-1):
    B=(0,)+cuts
    S=sum(c*pow2[b] for c,b in zip(coeff,B))
    N+=1
    for p in primes:
        if S%p==0:
            counts[p]+=1
            if p not in witness:
                bounds=B+(A,)
                word=[bounds[i+1]-bounds[i] for i in range(K)]
                witness[p]={'word':word,'S':S,'D':D,'other_prime_remainder':S%(D//p)}
                # All odd-rooted rotations have zero numerator modulo p.
                ss=S
                for e in word:
                    require(((3*ss+D)%(2**e)==0), 'prime_count: (3*ss+D)%(2**e)==0')
                    ss=(3*ss+D)//2**e
                    require((ss%p==0), 'prime_count: ss%p==0')
                require((ss==S), 'prime_count: ss==S')
    both+=S%D==0
require((N==comb(A-1,K-1)==497420), 'prime_count: N==comb(A-1,K-1)==497420')
require((all(v>0 and v%K==0 for v in counts.values())), 'prime_count: all(v>0 and v%K==0 for v in counts.values())')
require((both==0), 'prime_count: both==0')
require((primes[1]*K>N), 'prime_count: primes[1]*K>N')  # Expected-count-below-orbit-size is insufficient.
out={'threshold_K':11680,'A':A,'K':K,'D':D,'N':N,
    'zero_counts':counts,'zero_orbit_counts':{p:v//K for p,v in counts.items()},
    'joint_zero_count':both,'prime_zero_witnesses':witness}
(OUTPUT/'prime_count.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
