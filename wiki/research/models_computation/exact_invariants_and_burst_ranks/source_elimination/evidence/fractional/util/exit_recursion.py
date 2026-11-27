"""Fixed-original post-packet maps and a nondecreasing recursion witness.

Author exploration only. The one constructed witness refutes a proposed
parameter decrease; it is not a replacement of a source during a certificate.
"""
from .common import OUTPUT, record_check


import json
from fractions import Fraction as F
from pathlib import Path

from . import incoming as c


def exit_data(n, ell):
    R = n+1
    C = (n+5)//2**(3*ell+1)
    U = 9**ell*C
    H = c.valuation(U+1, 2)
    w = (U+1)//2**H
    r, rem = divmod(H-2, 3)
    e = rem+1
    J = 2*r+1
    A = 3**J*w
    Y = (3*U-7)//2
    Z = 2**e*A-5
    c.check(r >= 1 and w % 2 and w % 3, 'free quotient domain')
    c.check(n+5 == 2**(3*ell+1)*C and C % 2, 'fixed packet guard')
    c.check(U % 32 == 31, 'fixed exit guard')
    c.check(c.forward_word(n, 'OOE'*ell+'OE') == Y, 'original attachment')
    c.check(c.forward_word(Y, 'OOE'*r) == Z, 'maximal full OOE run')
    c.check(c.valuation(Z+1, 3) == 0, 'terminal value remains canonical')
    c.check(c.rho(c.pi(Z)) == Z+1, 'actual endpoint rank')
    debt_formula = F(2**(e+2), 3)*F(8, 9)**(ell+r)*A-2*F(8, 9)**ell-4
    c.check(debt_formula == R, 'exact original rank debt')

    j = c.valuation(Z+1, 2)
    v = (Z+1)//2**j
    f = 3**j*v-1
    k = c.valuation(f, 2)
    m = f//2**k
    s = c.valuation(m+1, 3)
    c.check(c.forward_word(Z, 'O'*j+'E'*k) == m, 'first unforced complete burst')
    c.check((j, k) != (2, 1), 'run really maximal as complete bursts')
    c.check(c.quotient(c.pi(Z)) == c.pi(m), 'first unforced Q map')
    c.check(c.rho(c.pi(m)) == 2**s*(f+2**k)//(3**s*2**k), 'unforced canonical rank')
    row = {'n': n, 'ell': ell, 'H': H, 'r': r, 'e': e, 'w': w,
           'J': J, 'A': A, 'Z': Z, 'original_rank': R,
           'endpoint_rank_ratio': str(F(Z+1, R)),
           'first_burst': {'odd_letters': j, 'even_letters': k, 'actual_endpoint': m,
                           'ternary_rebate': s, 'canonical_endpoint': c.rho(c.pi(m))-1,
                           'rank_ratio': str(F(c.rho(c.pi(m)), R))}}
    if e == 1:
        c.check(j == 1 and f == 3*A-7, 'e=1 formula')
        if k == 1:
            h = c.valuation(A+1, 2)
            next_w = (A+1)//2**h
            next_r, rem = divmod(h-2, 3)
            next_e = rem+1
            c.check(m+5 == 3*2**(h-1)*next_w, 'recursive next packet factorization')
            c.check(c.valuation(16*m+5, 3) == 1, 'd=0 head still unavailable')
            row['recursive_branch'] = {'next_H': h, 'next_r': next_r,
                                       'next_e': next_e, 'next_w': next_w}
    elif e == 2:
        a = c.valuation(A-1, 2)
        c.check(j == a+2 and f == 3**(a+2)*((A-1)//2**a)-1, 'e=2 formula')
        if c.region(c.pi(Z)) == 'B':
            p = 2*A-3
            parent = c.pi(p)
            c.check(parent == (j-1, v) and c.region(parent) == 'D', 'e=2 B fold')
            z = 3**(j-1)*v
            target = c.quotient(parent)
            if z % 8 == 3:
                target = c.quotient(target)
            c.check(target == c.quotient(c.pi(Z)), 'e=2 B fold meeting')
            row['B_merger'] = {'canonical_endpoint': p, 'rank_ratio': str(F(p+1, R))}
    else:
        c.check(j == 2 and k >= 2 and f == 18*A-10, 'e=3 formula')
        p = 3*A-2
        c.check(c.forward_word(Z, 'OOEE') == c.forward_word(p, 'O'), 'e=3 B/A merger meeting')
        c.check(c.rho(c.pi(p)) == 3*A-1, 'e=3 B/A rank')
        row['BA_merger'] = {'canonical_endpoint': p, 'rank_ratio': str(F(p+1, R))}
    canonical = row['first_burst']['canonical_endpoint']
    if canonical % 4 == 3:
        d1 = c.valuation(canonical, 3)
        u1 = canonical//3**d1
        heads = []
        values = [('M', 4**(d1+2)*u1+5, d1+2)]
        if d1 >= 1:
            values.append(('X1', 96*4**d1*u1+33, d1+1))
        for name, N, clock in values:
            S = c.valuation(N, 3)
            if S == 0:
                heads.append({'head': name, 'S': S, 'legal': False})
                continue
            p = 2**S*(N//3**S)-1
            q = c.pi(p)
            for _ in range(clock):
                q = c.quotient(q)
            c.check(q == c.pi(canonical), 'later head uses same actual meeting')
            heads.append({'head': name, 'S': S, 'legal': True,
                          'contracts_original': 9*(p+1) <= 8*R,
                          'rank_ratio_to_original': str(F(p+1, R))})
        row['later_heads'] = heads
    return row


def original_from_free(ell, d, r, e, w_binary, binary):
    H = 3*r+e+1
    G = 3*ell+H+1
    constant = 2**(3*ell+1)+5*9**ell
    u_residue = -2*pow(4**(d+2), -1, 9) % 9
    ternary = 3**(2*ell+d+2)
    w_ternary = (constant+3**(2*ell+d)*u_residue)*pow(2**G, -1, ternary) % ternary
    w = c.crt(w_binary, binary, w_ternary, ternary)
    n = (2**G*w-constant)//9**ell
    c.check(c.valuation(n, 3) == d and (n//3**d) % 9 == u_residue, 'fixed original complement')
    return n


def stationary_length_witness():
    ell, d, r, e = 3, 1, 3, 1
    H, J = 3*r+e+1, 2*r+1
    G = 3*ell+H+1
    constant = 2**(3*ell+1)+5*9**ell
    u_residue = -2*pow(4**(d+2), -1, 9) % 9
    ternary = 3**(2*ell+d+2)
    w_ternary = (constant+3**(2*ell+d)*u_residue)*pow(2**G, -1, ternary) % ternary
    binary = 2**(H+1)
    w_binary = (2**H-1)*pow(3**J, -1, binary) % binary
    w = c.crt(w_binary, binary, w_ternary, ternary)
    n = (2**G*w-constant)//9**ell
    c.check(c.valuation(n, 3) == d and (n//3**d) % 9 == u_residue, 'original complementary ternary guard')
    data = exit_data(n, ell)
    c.check((data['r'], data['e'], data['w']) == (r, e, w), 'constructed witness coordinates')
    recurrence = data['recursive_branch']
    c.check(recurrence['next_r'] == r and recurrence['next_e'] == e, 'packet length does not decrease')
    c.check(recurrence['next_w'] > w, 'free positive quotient increases')
    A = 3**J*w
    next_w = recurrence['next_w']
    next_Z = 2*3**J*next_w-5
    Z = data['Z']
    c.check(c.forward_word(Z, 'OE'+'OOE'*r) == next_Z, 'stationary-length literal macro')
    c.check(next_Z+5 == F(3**J, 2**H)*(Z+7), 'expanding macro affine identity')
    m = (3*A-7)//2
    c.check(m+1 > n+1, 'first unforced meeting still above original rank')
    c.check(next_Z+1 > Z+1, 'endpoint debt grows')
    value = m
    for _ in range(r):
        c.check(value % 3 == 1 and c.valuation(16*value+5, 3) == 1, 'heads remain unavailable along same original')
        value = c.forward_word(value, 'OOE')
    c.check(value == next_Z, 'unforced continuation retains original')
    native = []
    for a, sign in ((3, -1), (5, 1)):
        value = Z
        for _ in range(3*r+2):
            value = c.step(value, a, sign)
        c.check(value != next_Z, ('plus-three macro does not transplant', a, sign))
        native.append({'map': [a, sign], 'same_endpoint': value == next_Z})
    data['next_Z'] = next_Z
    data['native_macro_tests'] = native
    return data


def local_parent_tests():
    # Illustrations only; the algebra in the note proves the all-padding scope.
    rows = []
    for J, w, e in ((7, 7, 1), (9, 11, 3)):
        A = 3**J*w
        Z = 2**e*A-5
        c.check(c.valuation(Z+1, 3) == 0, 'local test canonical root')
        retained = []
        for a in (1, 3, 5, 7, 13, 19):
            s0 = c.valuation(5*2**a-1, 3)
            if s0 >= J:
                continue
            N = 2**a*Z+1
            s = c.valuation(N, 3)
            c.check(s == s0, 'constant controls subreserve valuation')
            rank = 2**s*(N//3**s)
            if a == 1:
                c.check(s == 2 and rank-1 == (8*Z-5)//9, 'sole contraction retraces OOE')
            else:
                c.check(rank > Z+1, 'other subreserve parent grows')
            retained.append({'padding': a, 'valuation': s, 'rank': rank})
        rows.append({'J': J, 'w': w, 'e': e, 'Z': Z, 'branches': retained})
    return rows


def main():
    source = (OUTPUT/'complement.json')
    inputs = json.loads(source.read_text())['examples']
    fixed = [exit_data(row['n'], row['ell']) for row in inputs]
    for row in fixed:
        c.check(all(not head.get('contracts_original', False) for head in row.get('later_heads', [])), 'tested original still has no new head at first unforced meeting')
    branch_fixtures = [exit_data(original_from_free(3, 1, 2, 2, 5, 8), 3),
                       exit_data(original_from_free(3, 1, 2, 3, 1, 2), 3)]
    c.check('B_merger' in branch_fixtures[0], 'e=2 B formula fixture')
    c.check('BA_merger' in branch_fixtures[1], 'e=3 BA formula fixture')
    stationary = stationary_length_witness()
    local = local_parent_tests()
    controls = [c.native_cycle(*args) for args in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17))]
    output = {'standing': 'Author exploration; exact transfers and scoped failures, no coverage.',
              'checks': c.CHECKS, 'fixed_complement_sources': fixed,
              'branch_formula_fixtures': branch_fixtures,
              'stationary_length_witness': stationary, 'local_parent_tests': local,
              'native_cycles': controls}
    destination = (OUTPUT/'exit_recursion.json')
    destination.write_text(json.dumps(output, indent=2)+'\n')
    print(json.dumps({'checks': c.CHECKS,
                      'fixed_sources': [{key: row[key] for key in ('n', 'r', 'e', 'w', 'first_burst')} for row in fixed],
                      'stationary_witness': {key: stationary[key] for key in ('n', 'r', 'w', 'recursive_branch', 'Z', 'next_Z')},
                      'output': str(destination)}, indent=2))


if __name__ == '__main__':
    main()
