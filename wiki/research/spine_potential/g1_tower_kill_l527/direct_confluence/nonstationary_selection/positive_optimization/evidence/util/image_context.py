"""Exact source controls and shared arithmetic; finite tests imply no cofinal estimate."""
from pathlib import Path
import sys, json, math, random, time

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
OWNER = ROOT / 'wiki/research/spine_potential/g1_tower_kill_l527/direct_confluence/nonstationary_selection/module_images'
sys.path.insert(0, str(OWNER / 'evidence/util'))
from core import H, S, A
from sources import linear_source, slow_source, residue
from suppliers import build
from flint import fmpq_poly

BITS = 4000

def check(cond, label):
    if not cond:
        raise ArithmeticError(label)

def valuation(n):
    return (n & -n).bit_length() - 1 if n else BITS

def reduced(x, t):
    u, v = (1, -x % (1 << t)), (0, 1 << t)
    norm = lambda w: w[0]**2 + w[1]**2
    if norm(u) > norm(v):
        u, v = v, u
    while True:
        d, dot = norm(u), u[0]*v[0] + u[1]*v[1]
        k = (2*dot + d) // (2*d)
        v = (v[0]-k*u[0], v[1]-k*u[1])
        if norm(v) >= norm(u):
            check(abs(u[0]*v[1]-u[1]*v[0]) == 1 << t, 'full lattice determinant')
            check(2*abs(u[0]*v[0]+u[1]*v[1]) <= norm(u), 'Gauss reduction')
            return u, v
        u, v = v, u

def random_source(seed, limit):
    rng = random.Random(seed)
    cs = [0]*(limit+1)
    odd = even = 0
    while odd <= limit:
        if rng.randrange(2):
            odd += 1
        else:
            cs[odd] += 1 << even
            even += 1
    return cs

def elementary():
    # Any irrational extension of this 12-bit residue gives the same witness.
    x = 1025
    u,v = reduced(x,10)
    w,z = reduced(x,11)
    check(u[0]*w[1] == u[1]*w[0], 'parallel shortest successor counterexample')
    check(math.gcd(*w) == 2, 'nonprimitive shortest successor counterexample')
    print(json.dumps(dict(parallel_counterexample=dict(x_mod_4096=x,T=10,u=u,w=w))))
    # The raw truncation inequality needs strictness only after an even step.
    raw_checks = 0
    for C in range(2,202):
        y = C; a = 1; sigma = 0
        for n in range(120):
            d = valuation(y); odd = y >> d
            g = math.gcd(a,sigma)
            check(a*C+sigma == (1 << n)*y, 'complete original identity')
            check(g & 1 and odd % g == 0, 'complete odd content divides odd endpoint')
            check(a+sigma <= (1 << (n+d))*odd <= C*(a+sigma), 'raw size bounds')
            check(a//g+sigma//g <= (1 << (n+d))*(odd//g) <= C*(a//g+sigma//g), 'primitive size bounds')
            raw_checks += 1
            if y % 2 == 0:
                y = 3*y//2; a *= 3; sigma *= 3
            else:
                y = (y+1)//2; sigma += 1 << n
    # Literal periodic source with no long O runs, contact gain arbitrarily large.
    # F=z/(1-2z), Q=1-2z, R=z. It has exact contact at every order.
    for N in (8,32,128):
        F = fmpq_poly([0]+[1 << (k-1) for k in range(1,N+4)])
        Q,R = fmpq_poly([1,-2]),fmpq_poly([0,1])
        H.contact((Q,R),F,2,N)
    print(json.dumps(dict(raw_identity_checks=raw_checks,pade_count_counterexample='F=z/(1-2z), grade 2, all orders, O-run 1')))
    for k in (8,32,128):
        # (OE)^k OO E, followed by any of the retained formal H1 suffixes.
        # The first discrepancy is before the suffix, so its exact order is fixed.
        coeff=[0]+[1 << (j-1) for j in range(1,k+1)]+[0,1 << k,0]
        F=fmpq_poly(coeff);Q=fmpq_poly([1,-2]);R=fmpq_poly([0,1])
        residual=Q*F-R
        check(all(residual[j]==0 for j in range(k+1)) and residual[k+1]==-(1<<k),
              'nonroot long Pade contact through bounded-run prefix')
        print(json.dumps(dict(nonroot_periodic_prefix=k,contact_order=k+1,
                              grade=2,first_residual_order=2*k+1)))
        for e in (1,2,5):
            extended=coeff[:]
            extended[k+2]=(1<<k)*((1<<e)-1)
            rr=Q*fmpq_poly(extended)-R
            check(rr[k+1]==-(1<<k) and valuation(int(rr[k+2]))==k,
                  'arbitrary extra even suffix keeps the decisive residual order')
    # Integral quotient is an explicit q=1 input; the positive 3x+5 cycle
    # has F=3z/(1-4z), C=6/5, G=(C+F)/(2-3z)=3/[5(1-4z)].
    from fractions import Fraction
    cs,_=H.orbit_data(27,160)
    previous=0
    for k,c in enumerate(cs):
        numerator=(28 if k==0 else 3*previous)+c
        check(numerator%2==0,'all quotient coefficients are ordinary integers')
        previous=numerator//2
    for k in range(40):
        g=Fraction(3*4**k,5)
        c=0 if k==0 else 3*4**(k-1)
        check(2*g-(0 if k==0 else 3*Fraction(3*4**(k-1),5)) == (Fraction(6,5) if k==0 else c),
              'q=5 integral-quotient control')
        check(g.denominator==5,'q=5 quotient is not integral')
    _,pulses=linear_source(5000)
    real_rows=[]
    for i in (8,16,32):
        e=pulses[i]['extra']+1
        real_rows.append(dict(stage=i,depth=pulses[i]['D'],first_even_length=e,
                              after_deep_real_mass_lower=(1<<e)-1))
    print(json.dumps(dict(integral_quotient_checks=161,q5_denominator_checks=40,
                          missing_real_tail_factor=real_rows)))
