"""First test: Fourier absolute values plus cyclic orbit granularity.

Parseval's lower floor is one, not the minimum positive number of raw words
in a rotation-invariant zero fiber. For coprime (A,K), this number is A.
The exact Cauchy bound Z<=sqrt(E) suffices whenever E<A^2.
"""
from checks import require
import circuit_paths
import itertools
import json
import math
from collections import Counter
from pathlib import Path

HERE=circuit_paths.OUTPUT


def test(A,K,mu=3,c=1):
    D=abs(2**A-mu**K)
    require(D > 0 and math.gcd(A, K) == 1, 'fourier_orbits.py: D > 0 and math.gcd(A, K) == 1')
    hist=Counter()
    words=[]
    for combo in itertools.combinations(range(A),K):
        S=c*sum(mu**(K-1-j)*2**b for j,b in enumerate(combo))
        hist[S%D]+=1
        word=tuple(int(i in combo) for i in range(A))
        words.append((word,S%D))
    N=math.comb(A,K);E=sum(z*z for z in hist.values());Z=hist[0]
    require(Z % A == 0, 'fourier_orbits.py: Z % A == 0')
    table=dict(words)
    for w,r in words:
        rotation=w[1:]+w[:1]
        require((r == 0) == (table[rotation] == 0), 'fourier_orbits.py: (r == 0) == (table[rotation] == 0)')
    require(not E < A * A or Z == 0, 'fourier_orbits.py: not E < A * A or Z == 0')
    return {'A':A,'K':K,'mu':mu,'c':c,'D':D,'N':N,'E':E,'Z':Z,
            'rotation_granularity':A,'absolute_Cauchy_bound_excludes':E<A*A}


def main():
    rows=[test(3,1),test(5,2),test(7,2),test(3,2,c=-1),test(7,3,mu=5)]
    require([(r['N'], r['E'], r['Z']) for r in rows]
            == [(3, 3, 0), (10, 12, 0), (21, 21, 0), (3, 9, 3), (35, 421, 14)],
            'exact Fourier histogram witness counts')
    # On the retained (27,17) class, even the best possible collision count
    # exceeds A^2. This exact size test rejects this particular Cauchy repair.
    N=math.comb(27,17)
    require(N > 27 ** 2, 'fourier_orbits.py: N > 27 ** 2')
    # Sufficient, not necessary, least-window threshold: 19/5 with height 4.
    R=19*pow(5,-1,8)%8
    require(R == 7 and R > 4 and (8 < 5 * 4), 'fourier_orbits.py: R == 7 and R > 4 and (8 < 5 * 4)')
    out={'examples':rows,'retained_27_17_Cauchy_first_test':{'N':N,'A_squared':27**2,'E_lower_bound':N},
         'window_threshold_counterexample':{'x':'19/5','H':4,'modulus':8,'least_residue':R,'qH':20}}
    (HERE/'fourier_orbits.json').write_text(json.dumps(out,indent=2))
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
