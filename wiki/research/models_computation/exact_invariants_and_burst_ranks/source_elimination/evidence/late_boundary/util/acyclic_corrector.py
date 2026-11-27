"""Exact finite checks supporting the stated mathematical proofs."""
from fractions import Fraction
from .boundary import need

def multiplier(anchor,minimum,M):
    need(M>=minimum,'cut above ancestor minimum')
    rho=Fraction(M-1,2*M-1);kappa=Fraction(1)
    for b in range(minimum,M):kappa*=Fraction(b-1,2*b-1)/rho
    C=Fraction(anchor-1,minimum-1)/kappa
    return rho,kappa,C

def qmin(f,rho,C):
    q=0
    while 3**f*rho.numerator**q*C.denominator>2**f*rho.denominator**q*C.numerator:q+=1
    return q

def run_checks():
    tests = []
    panels = []
    states = 0
    for anchor, minimum in [(14, 9), (20, 20)]:
        x = anchor
        seen = set()
        orbit = []
        while x not in seen:
            seen.add(x)
            orbit.append(x)
            x = (3 * x - 1) // 2 if x % 2 else x // 2
        need(x in (5, 7, 10) and orbit.count(anchor) == 1, 'anchor is not periodic')
        cuts = [minimum] + [M for M in [16, 32, 64, 128, 256] if M > minimum]
        constants = [(M, *multiplier(anchor, minimum, M)) for M in cuts]
        stack = [(anchor, 0, 0, 0, ())]
        count = 0
        while stack:
            a, p, q, depth, old = stack.pop()
            count += 1
            need(a not in old and a >= minimum, 'native ancestors are distinct and above the minimum')
            for M, rho, kappa, C in constants:
                need(3 ** p * rho.numerator ** q * C.denominator <= 2 ** p * rho.denominator ** q * C.numerator, 'corrected potential on every finite native prefix')
            if depth == 24:
                continue
            history = old + (a,)
            stack.append((2 * a, p, q + 1, depth + 1, history))
            if a % 3 == 1:
                stack.append(((2 * a + 1) // 3, p + 1, q, depth + 1, history))
        states += count
        tests.append(dict(anchor=anchor, minimum=minimum, orbit=orbit, repeat=x, prefixes=count))
        rows = []
        for f in [1, 4, 16, 32, 53, 64, 96, 128, 160]:
            values = [dict(M=M, q_min=qmin(f, rho, C)) for M, rho, kappa, C in constants]
            rows.append(dict(f=f, old=values[0]['q_min'], best=max((r['q_min'] for r in values)), cuts=values))
        panels.append(dict(anchor=anchor, rows=rows))
    out = dict(tests=tests, panels=panels, native_prefixes=states, all_passed=True, scope='Standalone tests of the proved acyclic shadow potential; a finite payer exclusion additionally requires a completed first_departure search using this bound.')
    return out
