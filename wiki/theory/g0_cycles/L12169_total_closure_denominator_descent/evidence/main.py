"""Finite author checks of affine families and denominator controls.

Inputs are the exact words and coefficients below. Integer/rational arithmetic,
eight prime/order checks, 400 word identities and 240 positive ordinary source
windows with exact rational target valuations; expected runtime a few seconds.
No closed source or periodic partial graph is constructed. The prose proof
supplies the universal denominator theorem. No output files are written.
Run from the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L12169_total_closure_denominator_descent/evidence/main.py
"""
from fractions import Fraction as F
import json
from math import isqrt

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

def need(ok, why):
    if not CHECKER.check(why, bool(ok)):
        raise RuntimeError(why)

def rho(w):
    total, clock = 0, 0
    for i, exponent in enumerate(w):
        total += 3 ** (len(w) - 1 - i) * 2**clock
        clock += exponent
    return total

def ordmod(x, p):
    power = x % p
    order = 1
    while power != 1:
        power = power * x % p
        order += 1
        need(order < p, 'order exists')
    return order

def v2(x):
    x = F(x)
    need(x != 0, 'finite valuation')
    def val(n):
        n = abs(n)
        return (n & -n).bit_length()-1
    return val(x.numerator)-val(x.denominator)

evidence_parser(__doc__, quick=False).parse_args()

g, R = 1004872583, 1398020
need(2**40 - 3**25 == 251*g, 'conductor identity')
primes = [5,211,53,4621,79,4057,745181,555029]
orders = []
for p in primes:
    need(p >= 2 and all(p % d for d in range(2,isqrt(p)+1)), 'prime input')
    a = ordmod(3*pow(2,-1,p), p)
    b = ordmod(pow(2,40,p)*pow(pow(3,25,p),-1,p), p)
    need(R % a == 0 and b % 2 == 0 and g % p != 0, 'free prime conditions')
    orders.append([p,a,b])

gamma0 = F(53*2**26,3**13)
kappa0 = 3**21*gamma0
pA = (1,1,1,1,1,1,2,5,3,1,3,3,2)
pB = (4,2,1,3,1,1,1,1,1,1,3,2,2)
sA = (3,1,1,1,2,1,1,1)
sB = (1,1,3,2,1,1,1,3)
rows = []
checks = 0
windows = 0
for label,scale in [('physical',F(1)), ('divide5',F(1,5)),
                    ('divide53_squared',F(1,53**2)),
                    ('repair5',1+F(2**11,5)),
                    ('repair53',1+F(2**11,53**2))]:
    kappa = kappa0*scale
    for tag,p,s in [('A',pA,sA),('B',pB,sB)]:
        c = 4
        Yin = (1296*kappa-251*3**(25-len(p))*(rho(p)+2**sum(p)))/3**25
        Yout = (1296*kappa+251*2**(40-sum(s))*(rho(s)-3**len(s)))/2**40
        din = (Yin-16*kappa/3**21)/251
        dout = (Yout-16*kappa/3**21)/251
        for r in range(1,41):
            w = p+(1,)*(r+c)+s
            need(len(w)==25+r and sum(w)==40+r, 'clocks')
            need(251*rho(w)==1296*kappa*(3**r-2**r)+2**(40+r)*Yout-3**(25+r)*Yin, 'W identity')
            checks += 1
            if label.startswith('repair') or label=='physical':
                ell, B = 4+r, 40+r
                dyadic = (-2**ell*g*pow(3**(21+ell),-1,2**B)) % 2**B
                residue = 16*pow(251,-1,3**21) % 3**21
                N = dyadic+2**B*((residue-dyadic)*pow(2**B,-1,3**21) % 3**21)
                Nnext = F(3**(21+ell)*N+2**ell*g,2**B)
                need(N > 0 and Nnext > 0 and Nnext.denominator==1 and v2(N)==ell, 'ordinary source window')
                need(N % 3**21 == residue and Nnext % 3**21 == residue, 'inverse source residues')
                z = kappa/3**21*N+din
                need(z>0 and v2(z)==0, 'positive odd rational start')
                for exponent in w:
                    need(v2(3*z+1)==exponent, 'exact local target valuation')
                    z=(3*z+1)/2**exponent
                need(z==kappa/3**21*Nnext+dout and v2(z)==0, 'local target endpoint')
                windows += 1
        expected_v = -8 if label == 'divide5' else -7 if label == 'divide53_squared' else 0
        need(v2(dout) == expected_v, 'successor valuation control')
        if label=='physical':
            need((Yin,Yout)==((27781,29287) if tag=='A' else (29287,27781)), 'physical control')
        if '5' in label and '53' not in label:
            need(din.denominator % 5 != 0 and dout.denominator % 5 == 0, 'new denominator at successor')
        if '53' in label:
            need(din.denominator % 53 != 0 and dout.denominator % 53 == 0, '53 denominator at successor')
        rows.append(dict(label=label, state=tag, Yin=str(Yin), Yout=str(Yout), delta_in=str(din), delta_out=str(dout), successor_v2=v2(dout)))

need(checks == 400 and windows == 240, 'full finite coverage')
out = dict(identity_checks=checks, local_windows=windows, gamma0=str(gamma0), kappa0=str(kappa0), free_prime_orders=orders, transitions=rows)
print(json.dumps(out,indent=2))

raise SystemExit(CHECKER.finish())
