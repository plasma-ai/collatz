"""Paid CRT centers for the positive Christoffel construction."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json

from flint import fmpz, fmpz_mat
from source_moments import CHECKER, OUTPUT, ramp_nodes, burst_nodes, certificate, check


def crt(a, m, b, n):
    return (a + m * ((b-a)*pow(m,-1,n) % n)) % (m*n), m*n


def center_candidates(rows, n, power, pattern):
    primes = set()
    for i in range(n+1):
        for j in range(i+1,n+1):
            gap=rows[j][0]-rows[i][0]
            primes.update(int(p) for p,e in fmpz(3**gap-2**gap).factor())
    a,m=3,4
    specs=[]
    for k,p in enumerate(sorted(primes)):
        groups={}
        for i,(s,e,c) in enumerate(rows[:n+1]):
            groups.setdefault(pow(2,s,p)*pow(pow(3,s,p),-1,p)%p,[]).append(i)
        groups=[g for g in groups.values() if len(g)>1]
        check(groups, 'prime gives a genuine node collision')
        group=groups[(k if pattern=='mixed' else 0) % len(groups)]
        i=group[-1] if pattern=='last' else group[0]
        modulus=p**power
        s=rows[i][0]
        residue=pow(2,s,modulus)*pow(pow(3,s,modulus),-1,modulus)%modulus
        a,m=crt(a,m,residue,modulus)
        specs.append((p,power,i))
    basis=fmpz_mat([[m,0],[a,1]]).lll()
    candidates={Q(a),Q(a-m)}
    for x in range(-5,6):
        for y in range(-5,6):
            A=x*int(basis[0,0])+y*int(basis[1,0])
            B=x*int(basis[0,1])+y*int(basis[1,1])
            if not B or B%2==0 or B%3==0:
                continue
            g=gcd(A,B)
            if gcd(g,m)!=1:
                continue
            A//=g; B//=g
            if (A-a*B)%m==0:
                candidates.add(Q(A,B))
    # Retain both integer representatives and the six cheapest rational centers.
    candidates=sorted(candidates,key=lambda z:max(abs(z.numerator),z.denominator))[:6]+[Q(a),Q(a-m)]
    return list(dict.fromkeys(candidates)),m,specs


records=[]
for name,rows in [('ramp',ramp_nodes(30)),('curved',burst_nodes(30))]:
    for n in (2,3,4):
        for power in (1,2):
            for pattern in ('first','last','mixed'):
                centers,modulus,specs=center_candidates(rows,n,power,pattern)
                for center in centers:
                    rec=certificate(name,rows,n,n+1,center)
                    rec.update(center_modulus_bits=modulus.bit_length(),
                               center_height_bits=max(abs(center.numerator),center.denominator).bit_length(),
                               congruences=specs,pattern=pattern,power=power)
                    records.append(rec)
        local=[r for r in records if r['name']==name and r['n']==n]
        best=max(local,key=lambda r:r['gain_bits'])
        print(json.dumps({k:v for k,v in best.items() if k not in ('exact_image','exact_actual_value','congruences')}),flush=True)
(OUTPUT / (Path(__file__).stem + '.json')).write_text(json.dumps(records,indent=2)+'\n')
print('PASS:',len(records),'paid centered certificates, exact CRT and full primitive normalization')

if __name__ == '__main__':
    raise SystemExit(CHECKER.finish())
