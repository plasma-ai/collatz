"""Exact prime-square host thresholds for the balanced rational terminal."""
import json
from fractions import Fraction
from pathlib import Path

from sympy import discrete_log, factorint, n_order


def need(test, label):
    if not test:
        raise AssertionError(label)


D = 1738366812781
PRIMES = (39409, 44110909)
rows = []
orders = []
for p in PRIMES:
    r = int(n_order(2,p))
    factors = {int(q): int(e) for q,e in factorint(r).items()}
    need(pow(2,r,p) == 1, 'order divides r')
    need(all(pow(2,r//q,p) != 1 for q in factors), 'exact order')
    lam = ((pow(2,r,p*p)-1)//p)%p
    need(lam != 0, 'non-Wieferich order lift')
    orders.append(dict(prime=p,order=r,factors=factors,lift=lam))
    for k in range(1,30):
        a1 = int(discrete_log(p,pow(3,k,p),2))
        need(0 <= a1 < r and pow(2,a1,p) == pow(3,k,p), 'discrete logarithm')
        z = pow(3,k,p*p)*pow(pow(2,a1,p*p),-1,p*p)%(p*p)
        need(z%p == 1, 'lift domain')
        t = ((z-1)//p)*pow(lam,-1,p)%p
        a2 = a1+r*t
        need(0 < a2 < r*p, 'least positive square exponent')
        need(pow(2,a2,p*p) == pow(3,k,p*p), 'square host')
        # The order is r*p by the nonzero lift; a2 is the unique residue
        # in that interval. Compute the actual S-part at this first host.
        vals = {}
        for q in PRIMES:
            e = 0
            while pow(2,a2,q**(e+1)) == pow(3,k,q**(e+1)):
                e += 1
                need(e <= 20, 'valuation search guard')
            vals[str(q)] = e
        conductor_bound = 1
        for q in PRIMES:
            conductor_bound *= q**vals[str(q)]
        max_a = ((3+conductor_bound)**k).bit_length()-1
        need(a2 > max_a, 'first square host fails actual conductor bound')
        rows.append(dict(prime=p,k=k,a1=a1,a2=a2,valuations=vals,
                         conductor_bound=conductor_bound,allowed_a_max=max_a))

minimum_ratio = min(Fraction(row['a2'],row['k']) for row in rows)
need(minimum_ratio == 4226000, 'uniform A/K threshold')
need(D+3 < 2**41, 'simple logarithmic majorant')
degree_limit = int(minimum_ratio)//41
need(degree_limit == 103073 and 41*degree_limit <= minimum_ratio, 'degree threshold')
result = dict(D=D,orders=orders,hosts=rows,minimum_ratio=str(minimum_ratio),
              polynomial_degree_excluded_through=degree_limit,
              first_host_count=len(rows),all_first_hosts_fail_actual_bound=True)
(Path(__file__).resolve().parents[1] / 'output' / 'prime_powers.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k != 'hosts'},indent=2))
print('least square host:', min(rows,key=lambda row: row['a2']))
