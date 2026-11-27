"""Exact finite residue counts, with an explicitly numerical FFT diagnostic."""
from math import comb, gcd, isqrt
from pathlib import Path
import json

import numpy as np

from .checks import require


def check_all():
    asset = json.loads((Path(__file__).resolve().parents[1]/'assets/reference_witnesses.json').read_text())
    case = asset['fourier_inputs']
    m, n = case['m'], case['n']
    require((m,n) == (19,12) and case['primes'] == [20231,151903], 'finite residue-count domain')
    require(gcd(m,n) == 1, 'all tested words are primitive')
    total = comb(m,n)
    require(total == 50388 and 2**m < 2**63, 'exact integer-array count range')
    report=[]
    for prime in case['primes']:
        require(prime > 3 and all(prime % d for d in range(2,isqrt(prime)+1)), 'retained divisor is prime')
        require(pow(2,422*m+n,prime) == pow(3,266*m+n,prime), 'prime divides full closing divisor')
        require(total < m*prime, 'main term below primitive rotation threshold')
        require(prime*prime+prime < 2**63, 'residue permutation index range')
        index=np.arange(prime,dtype=np.int64)
        dist={0:np.zeros(prime,dtype=np.int64)}
        dist[0][0]=1
        for length in range(m):
            new={}
            for weight,vec in dist.items():
                Q=pow(2,422*length+weight,prime)
                for bit in (0,1):
                    j=weight+bit
                    if j > n or length+1-j > m-n:
                        continue
                    mul=pow(3,266+bit,prime)
                    add=pow(2,422+bit,prime)*Q % prime
                    target=(index*mul+add) % prime
                    if j not in new:
                        new[j]=np.zeros(prime,dtype=np.int64)
                    np.add.at(new[j],target,vec)
            dist=new
        frequency=dist[n]
        require(int(frequency.sum()) == total and bool((frequency >= 0).all()), 'complete exact residue distribution')
        require(int(frequency[0]) == 0, 'finite zero-residue count')
        # This diagnostic has no certified rounding bound and carries no
        # asymptotic theorem.  All preceding counts use exact int64 additions.
        transform=np.fft.fft(frequency)
        error=float(np.abs(transform[1:]).sum()/prime)
        report.append({'prime':prime,'zero_count':int(frequency[0]),
                       'numerical_triangle_error':error})
    return report
