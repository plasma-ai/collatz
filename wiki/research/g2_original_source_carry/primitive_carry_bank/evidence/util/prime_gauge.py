"""Prime obstruction to local integer anchors, and the exact reset debt.

The obstruction is for fixed transported affine representations. It is not
a no-go theorem for arbitrary banks or every same-source representation.
"""
from .core import require
from fractions import Fraction as F
from math import gcd, lcm
from .guarded_transport import M, U
from .tiles import I, J_z, full_D, iterate_z, lift

def main():
    primes = (7, 17, 43, 73)
    r = lcm(*(p - 1 for p in primes))
    Q = 3 ** r - 2 ** (r + 1)
    require(r == 1008 and Q > 1 and (gcd(Q, 6) == 1), 'prime_gauge: r == 1008 and Q > 1 and (gcd(Q, 6) == 1)')
    require(all((Q % p == p - 1 for p in primes)), 'prime_gauge: all((Q % p == p - 1 for p in primes))')
    pole = -F(2 ** r, Q)
    states = ((F(34, 3 ** 7), 1 - F(17, 3 ** 7)), (F(73, 1152), 2 + 4 * F(73, 1152)))
    for a, b in states:
        c = a * pole + b - 1
        require(c.denominator % Q == 0, 'prime_gauge: c.denominator % Q == 0')
        for _ in range(64):
            c = (3 * c + 1) / 2 if c.numerator % 2 else c / 2
            require(c.denominator % Q == 0, 'prime_gauge: c.denominator % Q == 0')
        print('PRIME_PERSISTENCE', 'input_depth', r, 'Q_bits', Q.bit_length(), 'slope', str(a), 'Q_divides_native_denominator_after_steps', 64, flush=True)
    entrance = U + '1110' + I * (2 * r) + '1' * 7 + '0'
    head = entrance + '1' * r + '0' + I * 8
    N = lift(head + '0' * (2 * len(head)))
    Z = M[0] * N + M[1]
    require(Z.denominator == 1 and J_z(int(Z)) < J_z(N), 'prime_gauge: Z.denominator == 1 and J_z(int(Z)) < J_z(N)')
    X = iterate_z(N, entrance)
    Y = iterate_z(int(Z), '1111' + I * (2 * r) + '00101')
    a, b = states[0]
    require(a * X + b == Y, 'prime_gauge: a * X + b == Y')
    c = a * pole + b
    out = ''
    for _ in range(r + 1):
        bit = '1' if c.numerator % 2 == 0 else '0'
        require((Y % 2 == 0) == (bit == '1'), "prime_gauge: (Y % 2 == 0) == (bit == '1')")
        c = 3 * c / 2 if bit == '1' else (c + 1) / 2
        Y = iterate_z(Y, bit)
        require(c.denominator % Q == 0, 'prime_gauge: c.denominator % Q == 0')
        out += bit
    require(full_D(N) == 6, 'prime_gauge: full_D(N) == 6')
    print('LITERAL_PRIME_OBSTRUCTION', 'input_depth', r, 'original_bits', N.bit_length(), 'original_D', 6, 'same_source_shadow_bits', len(out), 'source_odd_count', out.count('1'), 'permanent_factor_bits', Q.bit_length(), flush=True)
    d = 7
    prefix = U + '1110' + I * 14 + '1' * d + '0'
    word = prefix + I * 80 + '0' * 1000
    N = lift(word)
    Z = M[0] * N + M[1]
    require(Z.denominator == 1, 'prime_gauge: Z.denominator == 1')
    X = iterate_z(N, prefix)
    Y = iterate_z(int(Z), '1111' + I * 14 + '00101')
    fixed_a = F(34, 3 ** 7)
    fixed_b = 1 - F(17, 3 ** 7)
    a, b = (fixed_a, fixed_b)
    reset_product = F(1)
    for t in range(120):
        if t in (0, 30, 60, 90):
            require(Y > 2, 'prime_gauge: Y > 2')
            anew = F(Y - 2, X - pole)
            bnew = 2 - anew * pole
            theta = anew / a
            reset_product *= theta
            a, b = (anew, bnew)
            require(a * X + b == Y and a * pole + b == 2, 'prime_gauge: a * X + b == Y and a * pole + b == 2')
            require(a.numerator % Q == 0, 'reset slope contains the formerly obstructing denominator')
            require(a == fixed_a * reset_product, 'prime_gauge: a == fixed_a * reset_product')
            require(F(Y, a * X) == F(Y, fixed_a * X) / reset_product, 'prime_gauge: F(Y, a * X) == F(Y, fixed_a * X) / reset_product')
            require(1 <= F(Y, a * X) <= 9, 'prime_gauge: 1 <= F(Y, a * X) <= 9')
            deviation = reset_product - 1
            print('SAME_SOURCE_GAUGE_RESET', 'clock', t, 'positive_source', True, 'centre_z', 2, 'new_slope_numerator_contains_Q', a.numerator % Q == 0, 'receipt_is_exactly_one', deviation == 0, 'receipt_minus_one_sign', 1 if deviation > 0 else -1 if deviation < 0 else 0, 'receipt_minus_one_num_den_bits', (abs(deviation.numerator).bit_length(), deviation.denominator.bit_length()), flush=True)
        i = '1' if X % 2 == 0 else '0'
        o = '1' if Y % 2 == 0 else '0'
        an = a * F(3) ** (int(o) - int(i))
        bn = (F(3) ** int(o) * b + 1 - int(o) - an * (1 - int(i))) / 2
        fn = fixed_a * F(3) ** (int(o) - int(i))
        fb = (F(3) ** int(o) * fixed_b + 1 - int(o) - fn * (1 - int(i))) / 2
        X = iterate_z(X, i)
        Y = iterate_z(Y, o)
        a, b = (an, bn)
        fixed_a, fixed_b = (fn, fb)
        require(a * X + b == fixed_a * X + fixed_b == Y, 'prime_gauge: a * X + b == fixed_a * X + fixed_b == Y')
        require(a == fixed_a * reset_product, 'prime_gauge: a == fixed_a * reset_product')
        require(F(Y, a * X) == F(Y, fixed_a * X) / reset_product, 'prime_gauge: F(Y, a * X) == F(Y, fixed_a * X) / reset_product')
    require(reset_product != 1, 'the complete reset factor cannot be discarded')
    print('ALL PRIME AND RESET-RECEIPT CHECKS PASS. No bound on the full receipt product is supplied.')
if __name__ == '__main__':
    main()
