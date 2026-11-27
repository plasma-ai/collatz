"""Exact finite arithmetic checks for the inverse transport construction."""

from fractions import Fraction
from util.common import Q, height, pi, require, shortcut, valuation


def example(d, s, lift=0):
    mod3 = 3**(s+1)
    u3 = (3**s-2)*pow(4**d, -1, mod3) % mod3
    u2 = 10*pow(3**d, -1, 16) % 16
    u = u3+mod3*((u2-u3)*pow(mod3, -1, 16) % 16)+16*mod3*lift
    t = 2+3**d*u
    x = pi(t-1)
    require(x[0] == 2 and 3**x[0]*x[1] % 4 == 3, 'positive core source')
    require(valuation(t-2, 3) == d and valuation(2+4**d*u, 3) == s,
            'coupled exact valuations')
    p = (s+1, (1+2**(2*d-1)*u)//3**s)
    rho = Fraction(2**(2*d+s), 3**(d+s))
    require(height(p)+1 == rho*t+2*Fraction(2, 3)**s*(1-Fraction(4, 3)**d),
            'exact height identity')
    y = height(p)
    word = '1'*(s+1)+'0'+'10'*(d-1)
    for letter in word:
        require(y % 2 == int(letter), 'literal canonical excursion word')
        y = shortcut(y)
    require(y == t-1, 'head reaches original source')
    z = p
    for _ in range(d):
        z = Q(z)
    require(z == x, 'quotient d-step merger')
    N = 3**s*p[1]-1
    require(valuation(N, 2) == 2*d and N//2**(2*d-1) == u,
            'injective full incoming recovery')
    if rho < 1:
        require(s >= 1 and height(p) < height(x), 'contractive canonical head')
    paid = 2**(13*d+8*s) <= 3**(6*d+8*s)
    if 4*s >= 3*d:
        require(paid, 'uniform three-quarter paid family')
    if paid:
        require(9**d*(height(p)+1)**8 < 8**d*t**8,
                'eighth-power record payment')
    return {'d': d, 's': s, 'u': u, 'x': x, 'p': p,
            'source_height': height(x), 'partner_height': height(p),
            'rho': str(rho), 'contracts': rho < 1, 'paid': paid,
            'eighth_power_guard': 9**d*(height(p)+1)**8 <= 8**d*t**8,
            'old_charge_d_guard': 9**d*(height(p)+1) <= 8**d*t}


def excursion_checks():
    checks = 0
    widened = []
    for d in range(1, 41):
        for s in range(d+3):
            for lift in (0, 1, 31):
                r = example(d, s, lift)
                checks += 1
                if s < d and r['contracts'] and lift == 0:
                    widened.append(r)
    critical = [example(4, 3), example(7, 5), example(7, 6)]
    require(not critical[1]['eighth_power_guard'],
            'all qualitative contractions do not meet this payment')
    # The refined rule does not cover the retained zero-secondary carry.
    failures = [example(d, 0) for d in range(1, 25)]
    require(all(r['partner_height'] > r['source_height'] for r in failures),
            'zero-secondary branch still grows')
    exponent_classes = []
    for d in range(1, 17):
        s = (3*d+3)//4
        m = 0
        for k in range(s):
            modulus = 3**(d+k+1)
            target = (1-3**d*pow(4**d, -1, modulus)) % modulus
            lifts = [m+digit*3**k for digit in range(3)
                     if pow(4, 3**(d-1)*(m+digit*3**k), modulus) == target]
            require(len(lifts) == 1, 'unique normalized ternary lift')
            m = lifts[0]
        modulus = 3**(d+s+1)
        target = (1-3**d*pow(4**d, -1, modulus)) % modulus
        exact = [1+2*3**(d-1)*(m+digit*3**s) for digit in range(3)
                 if pow(4, 3**(d-1)*(m+digit*3**s), modulus) != target]
        require(len(exact) == 2, 'two exact secondary-valuation lifts')
        exponent_classes.append({'d': d, 's': s, 'r_classes': exact,
                                 'modulus': 2*3**(d+s)})
    r = 919
    t = 2**r
    d = valuation(t-2, 3)
    u = (t-2)//3**d
    s = valuation(2+4**d*u, 3)
    require((d, s) == (4, 3), 'new sparse v=1 source')
    partner = (s+1, (1+2**(2*d-1)*u)//3**s)
    y = partner
    for _ in range(d):
        y = Q(y)
    require(y == (r, 1), 'new sparse source quotient witness')
    require(9**d*(height(partner)+1)**8 < 8**d*t**8,
            'new sparse source paid guard')
    return {"checks": checks, "widened": len(widened), "modular_classes": len(exponent_classes)}
