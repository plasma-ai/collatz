"""Exact construction of a head crossing the renewed affine reserve.

Only a guarded arithmetic progression, not fixed-source coverage. Large
odd/even runs are certified by closed formulas and exact valuations.
"""
from .common import OUTPUT, record_check

from pathlib import Path
from fractions import Fraction as F
import json
import time

from . import incoming as c
from . import shifted_reserve as reserve

CHECKS = 0


def check(ok, why):
    global CHECKS
    CHECKS += 1
    record_check(ok, locals().get('why', locals().get('reason', locals().get('context', 'exact predicate'))))
    if not ok:
        raise AssertionError(why)


def v2(n):
    check(n > 0, 'positive valuation argument')
    return (n & -n).bit_length()-1


def pi(n):
    z = n+1
    i = v2(z)
    s = c.valuation(z, 3)
    return i+s, z//(2**i*3**s)


def q(x):
    j,v = x
    N = 3**j*v-1
    return pi(N >> v2(N))


def fixed_word_break(n, odd_count, a, sign):
    # A native parity failure rejects the proposed plus-three word; a
    # new native word would need its own endpoint and control argument.
    for i in range(8):
        if n % 2 == 0:
            return i
        n = c.step(n, a, sign)
    return None


def construct(shift=0):
    started = time.monotonic()
    ell,d,r,e,Vmod9 = 3,1,1,1,6
    pad = reserve.head_padding(ell,d,r,e,Vmod9)
    H,K,A0 = pad['H'],pad['K'],pad['original_modulus_exponent']
    a = pad['head_padding']
    w0 = pad['free_unit_residue']
    S = 2*a+2*ell+2*r+10
    check(S > K+A0, 'precision exceeds compatibility modulus')
    D = (5*2**a-1)//3**K
    modulus = 3**(S-K+1)
    residue = ((D+3**(S-K))*pow(2**(a+e),-1,modulus)) % modulus
    w = residue + (1-residue % 2)*modulus + 2*shift*modulus
    check(w > 0 and w % 2 == 1 and w % 3 != 0, 'positive actual free unit')
    check(w % 3**A0 == w0, 'original ternary complement retained')
    G = 3*ell+H+1
    K0 = 2**(3*ell+1)+5*9**ell
    numerator = 2**G*w-K0
    n,rem = divmod(numerator,9**ell)
    check(rem == 0 and n > 0, 'positive original integer reconstructed')
    u = n//3**d
    check(c.valuation(n,3) == d and n % 8 == 3 and u % 2 == 1, 'original factorization')
    check((4**(d+2)*u+5) % 9 == Vmod9, 'first old head has valuation one')
    check(c.valuation(96*4**d*u+33,3) == 1, 'second old head has valuation one')
    C = (n+5)//2**(3*ell+1)
    U = 9**ell*C
    check(C % 2 == 1 and (n+5) == 2**(3*ell+1)*C, 'packet factor')
    check(U+1 == 2**H*w and U % 32 == 31, 'maximal following packet guard')
    Z = 2**e*3**K*w-5
    check(c.forward_word(n,'OOE'*ell+'OE'+'OOE'*r) == Z, 'literal source attachment')
    x = pi(n)
    endpoint = x
    for _ in range(ell+r+1):
        endpoint = q(endpoint)
    check(endpoint == pi(Z), 'complete quotient source attachment')
    N = 2**a*Z+1
    v,rem = divmod(N,3**S)
    check(rem == 0 and v > 0 and v % 3 == 1 and v % 2 == 1, 'exact new head valuation')
    p = 2**S*v-1
    check(pi(p) == (S,v), 'new head canonical')
    check(q((S,v)) == endpoint, 'one complete literal incoming burst')
    check(v2(3**S*v-1) == a, 'complete even suffix exact')
    check(9*(p+1) < 8*(n+1), 'original-rank payment')
    check(Z+1 > n+1, 'meeting itself does not pay original')
    check(c.region((S,v)) == 'B', 'new head is not the elementary incoming D fold')

    # Closed odd-run formula checks both endpoints, both reserve sides and
    # representative interior clocks. For every j<S the coefficient 2^(S-j)
    # makes the state odd, while j=S has exact even valuation a.
    for j in sorted({0,1,K,K+1,S//2,S-1,S}):
        z = 3**j*2**(S-j)*v-1
        check(z > 0 and (z % 2 == 1) == (j < S), 'closed odd-run positivity and parity')
        if j < S:
            check(c.step(z) == 3**(j+1)*2**(S-j-1)*v-1, 'closed consecutive odd identity')
    for j in sorted({0,1,a//2,a-1,a}):
        z = 2**(a-j)*Z
        check((z % 2 == 0) == (j < a), 'closed even-run parity')

    # A precise compressed upper bound is more legible than 100000 digits.
    bound_den = 2**(a//8)
    check((p+1)*bound_den < n+1, 'retained power-of-two rank bound')
    native = []
    for native_a,sign in ((3,-1),(5,1)):
        at = fixed_word_break(p,S,native_a,sign)
        check(at is not None, 'native map rejects the claimed initial O run')
        native.append({'map':[native_a,sign],'first_even_clock':at,
                       'plus_three_word_requires_odd':True})
    return {'parameters':pad,'S':S,'shift':shift,
            'w_recipe':'least positive odd residue modulo 2*3^(S-K+1), plus 2*shift*3^(S-K+1)',
            'w_bits':w.bit_length(),'n_bits':n.bit_length(),'p_bits':p.bit_length(),
            'old_head_valuations':[1,1],'source_Q_clock':ell+r+1,
            'parent_Q_clock':1,'cochain_norm_upper':ell+r+2,
            'literal_source_clock':3*ell+2+3*r,'literal_parent_clock':S+a,
            'rank_ratio_upper_power_of_two':-(a//8),
            'native_word_failures':native,
            'elapsed_seconds':round(time.monotonic()-started,3)}


def main():
    row = construct()
    out = {'standing':'Author exact guarded family only; no fixed-source selector.',
           'checks':CHECKS,'helper_checks':c.CHECKS,'reserve_helper_checks':reserve.CHECKS,
           'construction':row}
    (OUTPUT/'crossing.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__ == '__main__':
    main()
