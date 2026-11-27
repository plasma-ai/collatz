"""The live positive-centre repair, with a fixed positive original source."""
from .core import require
from fractions import Fraction as F
from .affine import verify_transition, apply
from .tiles import I, lift, iterate_z, J_z

def v3(n):
    e = 0
    while n % 3 == 0:
        n //= 3
        e += 1
    return e

def main():
    k = F(73, 729)
    g = F(73, 1152)
    verify_transition(k, F(0), g, 2 + 4 * g, '0', '01100011')
    verify_transition(g, 2 + 4 * g, 2 * g / 3, 2 + 8 * g / 3, I, '10')
    z = F(-73, 81)
    for bit in '01100011':
        require((z.numerator % 2 == 0) == (bit == '1'), "positive_centre: (z.numerator % 2 == 0) == (bit == '1')")
        z = 3 * z / 2 if bit == '1' else (z + 1) / 2
    require(z == 2, 'positive_centre: z == 2')
    U = I * 4 + '0' + I * 2
    for d in (7, 16, 32):
        for r in (7, 9, 20):
            word = U + I * (2 * d) + '1' * d + '0' + I * (r + 3)
            z = lift(word)
            m = F(5913, 16384) * z + F(2841, 4096)
            require(m.denominator == 1 and J_z(int(m)) < J_z(z), 'positive_centre: m.denominator == 1 and J_z(int(m)) < J_z(z)')
            x = iterate_z(z, U + I * (2 * d) + '1' * d)
            y = iterate_z(int(m), '11101' + I * (2 * d) + '1111100' + '1' * (d - 7))
            require(F(y) == k * x, 'positive_centre: F(y) == k * x')
            x = iterate_z(x, '0')
            y = iterate_z(y, '01100011')
            gamma = g
            require(F(y) == 2 + gamma * (x + 4), 'positive_centre: F(y) == 2 + gamma * (x + 4)')
            for _ in range(r):
                x = iterate_z(x, I)
                y = iterate_z(y, '10')
                gamma *= F(2, 3)
                require(F(y) == 2 + gamma * (x + 4), 'positive_centre: F(y) == 2 + gamma * (x + 4)')
            require(v3(x + 4) == 2 * r + 2, 'positive_centre: v3(x + 4) == 2 * r + 2')
            H = (x + 4) // 3 ** (2 * r + 2)
            require(H >= 1 and H % 3, 'positive_centre: H >= 1 and H % 3')
            require(F(y - 2) == F(73, 128) * 6 ** r * H, 'positive_centre: F(y - 2) == F(73, 128) * 6 ** r * H')
            require(10 ** 4 * (y - 2) ** 4 >= (x + 4) ** 3, 'positive_centre: 10 ** 4 * (y - 2) ** 4 >= (x + 4) ** 3')
            print('original bits', z.bit_length(), 'deep', d, 'I returns', r, 'relative clock change', 7 - r, 'slope', gamma, 'integer displacement bits', (y - 2).bit_length())
    print('Uniform I-run source-height bound: Y-2 >= (X+4)^(3/4)/10.')
    for r in (7, 9, 20):
        for e in (3, 4, 5):
            d = 16
            prefix = U + I * (2 * d) + '1' * d + '0' + I * r
            word = prefix + '1' * e + '0' + I * 5
            z = lift(word)
            m = F(5913, 16384) * z + F(2841, 4096)
            require(m.denominator == 1 and J_z(int(m)) < J_z(z), 'positive_centre: m.denominator == 1 and J_z(int(m)) < J_z(z)')
            x = iterate_z(z, prefix)
            source_prefix = '11101' + I * (2 * d) + '1111100' + '1' * (d - 7) + '01100011' + '10' * r
            y = iterate_z(int(m), source_prefix)
            a = g * F(2, 3) ** r
            q = F(-4)
            c = F(2)
            out = ''
            require(F(y) == c + a * (x - q), 'positive_centre: F(y) == c + a * (x - q)')
            for bit in '1' * e + '0':
                source_bit = '1' if y % 2 == 0 else '0'
                out += source_bit
                q = apply(bit, q)
                c = apply(source_bit, c)
                x = iterate_z(x, bit)
                y = iterate_z(y, source_bit)
                a *= F(3) ** (int(source_bit) - int(bit))
                require(F(y) == c + a * (x - q), 'positive_centre: F(y) == c + a * (x - q)')
            require(v3(x + 4) == 2 and q <= -4 and (c > 0), 'positive_centre: v3(x + 4) == 2 and q <= -4 and (c > 0)')
            print('first non-I', 'r', r, 'input depth', e, 'source word', out, 'input v3(X+4)', v3(x + 4), 'moving input pole', q, 'moving source centre', c, 'slope', a)
    print('ALL POSITIVE-CENTRE CHECKS PASS. No relative-cost or full-D supplier follows.')
