"""Author exploration of a growing fractional inverse suffix.

The shared evidence entry point runs this exact family check. No coverage claim.
"""
from .common import OUTPUT, record_check


import json
from fractions import Fraction
from pathlib import Path


CHECKS = 0


def check(condition, context):
    global CHECKS
    CHECKS += 1
    record_check(condition, context)
    if not condition:
        raise AssertionError(context)


def valuation(n, prime):
    check(n > 0, 'positive valuation domain')
    result = 0
    while n % prime == 0:
        n //= prime
        result += 1
    return result


def step(n, a=3, c=1):
    return (a*n+c)//2 if n % 2 else n//2


def oddpart(n):
    return n >> valuation(n, 2)


def pi(n):
    check(n > 0 and n % 2, 'positive odd domain')
    z = n+1
    i = valuation(z, 2)
    s = valuation(z, 3)
    return i+s, z//(2**i * 3**s)


def rho(x):
    return 2**x[0] * x[1]


def quotient(x):
    j, v = x
    return pi(oddpart(3**j*v-1))


def region(x):
    j, v = x
    return 'A' if j == 1 else ('B' if 3**j*v % 4 == 1 else 'D')


def inverse_d(x):
    j, v = x
    N = 2**(j+1)*v-1
    J = valuation(N, 3)
    return (J, N//3**J) if J >= 2 else None


def induced(x):
    x = quotient(x)
    while region(x) != 'D' and x != (1, 1):
        if region(x) == 'A':
            x = quotient(x)
        elif x == (2, 1):
            x = (1, 1)
        else:
            x = x[0]-1, x[1]
    return x


def forward_word(n, word, a=3, c=1):
    for index, letter in enumerate(word):
        check((n % 2 == 1) == (letter == 'O'), ('forward parity', index, letter))
        n = step(n, a, c)
    return n


def inverse_word(n, word, a=3, c=1):
    for index, letter in enumerate(word):
        if letter == 'E':
            n *= 2
        else:
            numerator = 2*n-c
            check(numerator % a == 0, ('inverse integrality', index, letter))
            n = numerator//a
            check(n > 0 and n % 2 == 1, ('inverse positivity and parity', index, letter))
    return n


def crt(a, A, b, B):
    return (a+A*((b-a)*pow(A, -1, B) % B)) % (A*B)


def guarded_unit(ell, d, S, forward_tail, shift=0):
    # The stronger binary guard forces Y+5 divisible by 2**(3*tail+4).
    c_bits = 3*forward_tail+5
    Cmod = 2**c_bits
    Cresidue = -pow(9**ell, -1, Cmod) % Cmod
    binary = 2**(3*ell+1+c_bits)
    binary_unit = (2**(3*ell+1)*Cresidue-5)*pow(3**d, -1, binary) % binary
    ternary = 3**(S+1)
    ternary_unit = (3**S-5)*pow(4**(d+2), -1, ternary) % ternary
    unit = crt(binary_unit, binary, ternary_unit, ternary)
    return unit+shift*binary*ternary, binary*ternary


def suffix_selector(n, even_padding=2):
    # A fixed-integer membership/constructor test, not a universal selector.
    d = valuation(n, 3)
    u = n//3**d
    M = 4**(d+1)*u+1
    V = 2**even_padding*M+1
    S = valuation(V, 3)
    if S == 0:
        return None, {'d': d, 'u': u, 'S': 0, 'reason': 'first O illegal'}
    p = 2**S*(V//3**S)-1
    accepted = 9*(p+1) <= 8*(n+1)
    return (p if accepted else None), {
        'd': d, 'u': u, 'S': S, 'p': p,
        'accepted': accepted,
        'rank_ratio': str(Fraction(p+1, n+1)) if n.bit_length() < 10000 else None,
    }


def family_case(ell, d, forward_tail, shift=0):
    S = d+7
    u, period = guarded_unit(ell, d, S, forward_tail, shift)
    n = 3**d*u
    C = (n+5)//2**(3*ell+1)
    U = 9**ell*C
    Y = (3*U-7)//2
    M = 4**(d+1)*u+1
    V = 4**(d+2)*u+5
    p = 2**S*(V//3**S)-1
    w = 'OOE'*ell+'OE'
    cut_forward = 'E'+w[1:]
    cut_inverse = cut_forward[::-1]
    check(n % 8 == 3 and n % 3 == 0, 'source residue')
    check(valuation(n, 3) == d and u % 6 == 1, 'original factorization')
    check(C > 0 and C % 2 and 2**(3*ell+1)*C == n+5, 'packet factor')
    check(U % 32 == 31, 'packet exit guard')
    check(valuation(V, 3) == S and V//3**S % 3 == 1, 'exact suffix valuation')
    check(pi(n) == (2, (n+1)//4), 'canonical original')
    check(forward_word(n, w) == Y, 'packet forward attachment')
    check(forward_word(3*n+1, cut_forward) == Y, 'cut forward attachment')
    check(inverse_word(Y, cut_inverse) == 3*n+1, 'cut inverse attachment')
    check(inverse_word(3*n+1, 'EO'*(d+1)) == M, 'compressed integral prefix')
    check(inverse_word(M, 'EE'+'O'*S) == p, 'fractional suffix')
    check(forward_word(p, 'O'*S+'EE'+'OE'*(d+1)+'E') == step(n), 'unequal literal meeting')
    check(valuation(M+1, 3) == 1, 'old fiber valuation')
    check(pi(p) != pi(M), 'suffix changes fiber')
    check(pi(p) == (S, V//3**S), 'canonical final state')
    check(rho(pi(p)) == p+1 and 9*(p+1) <= 8*(n+1), 'rank contraction')

    # The last even endpoint is load-bearing: n=3 mod 8 keeps it in pi(n).
    check(pi(oddpart(3*n+1)) == pi(n), 'packet same-fiber last endpoint')
    q = pi(p)
    qtrace = [q]
    for _ in range(d+2):
        q = quotient(q)
        qtrace.append(q)
    check(q == pi(n), 'Q^(d+2) identity')
    check(qtrace[1] == pi(M), 'first quotient endpoint')
    for j in range(d+1):
        X = 3**j * 4**(d+1-j)*u+1
        check(qtrace[j+1] == pi(X), ('compressed quotient state', j))

    # Exactly the existing L5250 catalogue at the ORIGINAL source.
    x = pi(n)
    check(region(x) == 'D' and inverse_d(x) is None and x[0] != 3, 'no elementary original rule')
    forward_ranks = []
    forward_q = x
    for _ in range(ell+forward_tail):
        forward_q = induced(forward_q)
        forward_ranks.append(rho(forward_q))
        check(region(forward_q) == 'D' and forward_q[0] == 2, 'forced D return')
        check(rho(forward_q) > n+1, 'forced expanding return')
    selected, diagnostic = suffix_selector(n)
    check(selected == p and diagnostic['S'] == S, 'fixed original selector succeeds')

    native_values = []
    literal_clock = S+2*d+5
    for a, c in ((3, -1), (5, 1)):
        value = p
        for _ in range(literal_clock):
            value = step(value, a, c)
        native_values.append({'map': [a, c], 'same_endpoint': value == step(n, a, c)})
    return {
        'ell': ell, 'd': d, 'S': S, 'forward_tail': forward_tail,
        'shift': shift, 'u': u, 'n': n, 'p': p,
        'unit_period': period, 'rank_ratio': str(Fraction(p+1, n+1)),
        'inverse_quotient_clock': d+2,
        'literal_clocks': [1, literal_clock],
        'catalogue_returns_without_contraction': ell+forward_tail,
        'cut_inverse_word': cut_inverse,
        'native_endpoint_tests': native_values,
    }


def u_one_case(ell, d):
    n = 3**d
    C = (n+5)//2**(3*ell+1)
    check(C*2**(3*ell+1) == n+5 and C % 2 == 1, 'u=1 packet factor')
    check(9**ell*C % 32 == 31, 'u=1 packet exit')
    checks = []
    for padding in (0, 2, 4, 6):
        p, result = suffix_selector(n, padding)
        checks.append({'even_padding': padding, 'S': result['S'],
                       'contraction': p is not None,
                       'p_bits': result.get('p', 0).bit_length()})
    return {'ell': ell, 'd': d, 'n_bits': n.bit_length(), 'suffixes': checks}


def native_cycle(a, c, start):
    values = []
    n = start
    while n not in values:
        values.append(n)
        n = step(n, a, c)
    cycle = values[values.index(n):]
    check(1 not in cycle and step(cycle[-1], a, c) == cycle[0], 'native cycle')
    h = {value: (-1)**i*(i+1) for i, value in enumerate(cycle)}
    pushed = {step(value, a, c): weight for value, weight in h.items()}
    check(sum(h.values()) == sum(pushed.values()), 'native component mass')
    # Native inverse constants and divisors must both be retained.
    for value in cycle:
        successor = step(value, a, c)
        letter = 'O' if value % 2 else 'E'
        check(inverse_word(successor, letter, a, c) == value, 'native inverse round trip')
    return {'map': [a, c], 'cycle': cycle, 'coboundary_total': sum(h.values())-sum(pushed.values())}


def main():
    rows = [family_case(*parameters) for parameters in (
        (3, 1, 4), (3, 1, 4, 1), (3, 2, 5), (4, 3, 6),
        (3, 8, 11), (3, 32, 35), (4, 128, 131),
    )]
    powers = [u_one_case(3, 5643), u_one_case(4, 50443)]
    controls = [native_cycle(*args) for args in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17))]
    result = {'standing': 'Author exploration only; no independent standing or fixed-original coverage.',
              'checks': CHECKS, 'constructed_progression_examples': rows,
              'fixed_u_one_tests': powers, 'native_cycles': controls}
    destination = (OUTPUT/'incoming.json')
    destination.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({'checks': CHECKS,
                      'families': [{key: row[key] for key in ('ell', 'd', 'S', 'inverse_quotient_clock', 'catalogue_returns_without_contraction')} for row in rows],
                      'fixed_u_one_tests': powers,
                      'output': str(destination)}, indent=2))


if __name__ == '__main__':
    main()
