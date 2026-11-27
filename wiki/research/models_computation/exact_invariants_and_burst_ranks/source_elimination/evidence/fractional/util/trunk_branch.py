"""Author-only check of the X_1, padding-five contracting family."""
from .common import OUTPUT, record_check


import json
from fractions import Fraction
from pathlib import Path

from . import incoming as c


def guarded_unit(ell, d, S, tail, shift=0):
    c_bits = 3*tail+5
    binary = 2**(3*ell+1+c_bits)
    C_residue = -pow(9**ell, -1, 2**c_bits) % 2**c_bits
    binary_unit = (2**(3*ell+1)*C_residue-5)*pow(3**d, -1, binary) % binary
    ternary = 3**S
    ternary_unit = (3**(S-1)-11)*pow(32*4**d, -1, ternary) % ternary
    unit = c.crt(binary_unit, binary, ternary_unit, ternary)
    return unit+shift*binary*ternary, binary*ternary


def case(ell, d, tail, shift=0):
    required_S = d+12
    u, unit_period = guarded_unit(ell, d, required_S, tail, shift)
    n = 3**d*u
    X1 = 3*4**d*u+1
    N = 32*X1+1
    S = c.valuation(N, 3)
    p = 2**S*(N//3**S)-1
    C = (n+5)//2**(3*ell+1)
    U = 9**ell*C
    Y = (3*U-7)//2
    forward_word = 'OOE'*ell+'OE'
    cut_inverse = ('E'+forward_word[1:])[::-1]

    c.check(c.valuation(n, 3) == d and u % 6 == 5, 'original unit and valuation')
    c.check(n % 8 == 3 and c.pi(n) == (2, (n+1)//4), 'original canonical guard')
    c.check(C > 0 and C % 2 and n+5 == 2**(3*ell+1)*C, 'packet factor')
    c.check(U % 32 == 31, 'packet exit guard')
    c.check((Y+5) % 2**(3*tail+4) == 0, 'long forward guard')
    c.check(S == required_S and N//3**S % 3 == 1, 'exact terminal valuation')
    c.check((4**(d+1)*u+1) % 3 == 0, 'old M branch really has no O')

    c.check(c.forward_word(n, forward_word) == Y, 'packet forward path')
    c.check(c.inverse_word(Y, cut_inverse) == 3*n+1, 'cut attachment')
    c.check(c.inverse_word(3*n+1, 'EO'*d) == X1, 'shortened integral prefix')
    c.check(c.inverse_word(X1, 'E'*5+'O'*S) == p, 'new inverse suffix')
    c.check(c.forward_word(p, 'O'*S+'E'*5+'OE'*(d-1)+'OEE') == c.step(n), 'literal unequal-clock meeting')
    c.check(c.pi(p) == (S, N//3**S), 'canonical final state')
    c.check(c.rho(c.pi(p)) == p+1 and 9*(p+1) < 8*(n+1), 'rank contraction')

    # After the first O the original reserve is exactly exhausted.
    first = c.inverse_word(X1, 'E'*5+'O')
    c.check(first == 2**(2*d+6)*u+21, 'reserve cut has integer shadow 21')
    m = first
    for k in range(S):
        b = 22*2**k-3**k
        c.check(3**k*m == 2**(2*d+6+k)*u+b, ('fractional coordinates', k))
        if k < S-1:
            m = c.inverse_word(m, 'O')
    c.check(m == p, 'canonical excess is S minus one')

    q = c.pi(p)
    q = c.quotient(q)
    c.check(q == c.pi(X1), 'first complete burst')
    for j in range(1, d+1):
        Xj = 3**j*4**(d+1-j)*u+1
        c.check(q == c.pi(Xj), ('quotient trunk', j))
        q = c.quotient(q)
    c.check(q == c.pi(n), 'Q^(d+1) endpoint identity')

    original = c.pi(n)
    c.check(c.region(original) == 'D' and c.inverse_d(original) is None and original[0] != 3, 'old original rules absent')
    q = original
    for depth in range(1, ell+tail+1):
        q = c.induced(q)
        c.check(c.region(q) == 'D' and q[0] == 2, ('forced D return', depth))
        c.check(c.rho(q) > n+1, ('old forward return expands', depth))

    literal_clock = S+2*d+6
    native = []
    for a, sign in ((3, -1), (5, 1)):
        m = p
        for _ in range(literal_clock):
            m = c.step(m, a, sign)
        same = m == c.step(n, a, sign)
        c.check(not same, ('plus-three certificate should fail this native endpoint test', a, sign))
        native.append({'map': [a, sign], 'same_endpoint': same})
    return {'ell': ell, 'd': d, 'S': S, 'canonical_odd_excess_at_Y': S-1,
            'forward_tail': tail, 'shift': shift, 'u': u, 'n': n, 'p': p,
            'unit_period': unit_period, 'rank_ratio': str(Fraction(p+1, n+1)),
            'inverse_quotient_clock': d+1, 'literal_clocks': [1, literal_clock],
            'old_catalogue_returns_without_contraction': ell+tail,
            'native_endpoint_tests': native}


def main():
    rows = [case(*args) for args in ((3, 1, 4), (3, 1, 4, 1), (4, 2, 5), (3, 8, 11), (4, 32, 35))]
    controls = [c.native_cycle(*args) for args in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17))]
    result = {'standing': 'Author exploration only; exact guarded family, no fixed-source coverage.',
              'checks': c.CHECKS, 'examples': rows, 'native_cycles': controls}
    output = (OUTPUT/'trunk_branch.json')
    output.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'checks': c.CHECKS,
                      'examples': [{key: row[key] for key in ('ell', 'd', 'S', 'canonical_odd_excess_at_Y', 'inverse_quotient_clock', 'old_catalogue_returns_without_contraction')} for row in rows],
                      'output': str(output)}, indent=2))


if __name__ == '__main__':
    main()
