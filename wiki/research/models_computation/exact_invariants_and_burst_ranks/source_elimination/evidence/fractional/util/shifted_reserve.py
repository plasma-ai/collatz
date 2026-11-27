"""New affine ternary reserve at the first unforced packet endpoint.

Exact diagnostics for the all-clock author argument; finite walks do not
replace the potential/carry proof. No global source coverage is asserted.
"""
from .common import OUTPUT, record_check

from fractions import Fraction as F
from pathlib import Path
import json

from . import incoming as c

CHECKS = 0


def check(ok, reason):
    global CHECKS
    CHECKS += 1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(reason)


def shadow_walks(K, depth):
    nodes = [(5, 0, '')]
    out = [(0, 0, 5, '')]
    for t in range(1, depth+1):
        next_nodes = []
        for R, k, word in nodes:
            next_nodes.append((2*R, k, word+'E'))
            if k < K and (2*R+1) % 3 == 0:
                next_nodes.append(((2*R+1)//3, k+1, word+'O'))
        for R, k, word in next_nodes:
            check(R >= 5 and 2*t >= 3*k, 'negative-control clock bound')
            check(F(R*3**k, 2**t) <= 4+F(3, 2)**k, 'inverse carry bound')
            out.append((t, k, R, word))
        nodes = next_nodes
    return out


def original(ell, d, r, e, Vmod9=3):
    H = 3*r+e+1
    Cmod = 2**(H+1)
    Cres = (2**H-1)*pow(9**ell, -1, Cmod) % Cmod
    binary = 2**(3*ell+1+H+1)
    u2 = (2**(3*ell+1)*Cres-5)*pow(3**d, -1, binary) % binary
    u3 = (Vmod9-5)*pow(4**(d+2), -1, 9) % 9
    u = c.crt(u2, binary, u3, 9)
    n = 3**d*u
    C = (n+5)//2**(3*ell+1)
    U = 9**ell*C
    w = (U+1)//2**H
    check(c.valuation(U+1, 2) == H and w % 2 == 1, 'exact free quotient')
    check(c.valuation(n, 3) == d and c.valuation(4**(d+2)*u+5, 3) == 1,
          'original complement retained')
    return n, u, C, U, w


def log_two(target, power):
    mod = 3
    a = 0 if target % 3 == 1 else 1
    order = 2
    for _ in range(2, power+1):
        mod *= 3
        lifted = [a+j*order for j in range(3)
                  if pow(2, a+j*order, mod) == target % mod]
        check(len(lifted) == 1, 'unique elementary ternary log lift')
        a = lifted[0]
        order *= 3
    check(pow(2, a, mod) == target % mod, 'lifted residue checked')
    return a, order


def head_padding(ell, d, r, e, Vmod9):
    H = 3*r+e+1
    K = 2*r+1
    A = 2*ell+d+2
    u3 = (Vmod9-5)*pow(4**(d+2), -1, 9) % 9
    mod_w = 3**A
    w0 = ((3**(2*ell+d)*u3+5*3**(2*ell)+2**(3*ell+1))
          *pow(2**(3*ell+1+H), -1, mod_w)) % mod_w
    mod = 3**(K+A)
    Z0 = 2**e*3**K*w0-5
    target = -pow(Z0, -1, mod) % mod
    a, period = log_two(target, K+A)
    check(a % 2 == 1 and c.valuation(5*2**a-1, 3) == K,
          'first direct-head fractional crossing')
    return {'ell': ell, 'd': d, 'r': r, 'e': e, 'H': H, 'K': K,
            'original_modulus_exponent': A, 'head_padding': a,
            'padding_period': period, 'old_V_mod9': Vmod9,
            'free_unit_residue': w0}


def case(ell, d, r, e, depth=18):
    n,u,C,U,w = original(ell,d,r,e)
    K = 2*r+1
    Z = 2**e*3**K*w-5
    source_rank = n+1
    cc = F(8,9)**ell
    check(F(source_rank) == 4*cc*2**(3*r+e)*w-2*cc-4, 'exact original rank debt')
    check(c.forward_word(n, 'OOE'*ell+'OE'+'OOE'*r) == Z, 'literal new endpoint')
    check(c.valuation(Z,3) == 0 and c.valuation(Z+1,3) == 0, 'actual valuation reset')
    lower = 3*2**(3*r+e)*w-4*F(8,9)**r-2**(r+1)
    check(lower > source_rank, 'all-clock lower bound above original')
    walks=shadow_walks(K,depth)
    minimum = None
    for t,k,R,word in walks:
        m = 2**(t+e)*3**(K-k)*w-R
        check(m >= lower and m > source_rank, 'each finite inverse exceeds derived bound')
        check(c.inverse_word(Z,word) == m, 'literal shadow attachment')
        minimum = m if minimum is None else min(minimum,m)
    return {'ell':ell,'d':d,'r':r,'e':e,'n':n,'w':w,'Z':Z,
            'original_rank':source_rank,'affine_odd_reserve':K,
            'bound':str(lower),'excess_over_original_rank':str(lower-source_rank),
            'inverse_depth_checked':depth,'inverse_paths_checked':len(walks),
            'smallest_checked_ancestor':minimum}


def main():
    for ell in range(3,13):
        for r in range(1,33):
            for e in (1,2,3):
                cc=F(8,9)**ell
                bound=3*2**(3*r+e)-4*F(8,9)**r-2**(r+1)
                original_rank=4*cc*2**(3*r+e)-2*cc-4
                check(bound>original_rank,'uniform inequality grid with smallest free unit')
    rows=[case(3,1,r,e) for r in (1,2,3) for e in (1,2,3)]
    pads=[head_padding(3,1,r,1,V) for r in (1,2) for V in (3,6)]
    result={'standing':'Author derivation; actual endpoint Z only, no global coverage.',
            'checks':CHECKS,'literal_helper_checks':c.CHECKS,
            'cases':rows,'new_head_padding_tests':pads}
    (OUTPUT/'shifted_reserve.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'checks':CHECKS,'literal_helper_checks':c.CHECKS,
                      'cases':[{k:row[k] for k in ('r','e','affine_odd_reserve','inverse_paths_checked')} for row in rows],
                      'new_head_padding_tests':pads},indent=2))


if __name__=='__main__':
    main()
