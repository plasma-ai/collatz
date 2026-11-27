"""Original acquisition tests, with no replacement of a paid original."""
from .core import require
from fractions import Fraction as F
from itertools import product
from .affine import dep, decode, verify_transition
from .tiles import I, lift, iterate_z, depth_z, J_z, full_D

def main():
    a, b = (F(1971, 2048), F(-77, 512))
    aa, bb = (F(73, 81), F(-32, 81))
    u = I * 4 + '0' + I * 2
    v = '10011101'
    residue=(-dep(u)*pow(3**u.count('1'),-1,2**len(u)))%2**len(u)
    require(residue==110588, 'complete U binary cylinder')
    require(F(5913,16384)*residue+F(2841,4096)==39912, 'U exact initial source and depth-three residue')
    verify_transition(a, b, aa, bb, u, v)
    paid_a, paid_b = (F(5913, 16384), F(2841, 4096))
    verify_transition(paid_a, paid_b, aa, bb, u, v[3:])
    for d in (7, 16, 32, 64):
        tail = I * (2 * d) + '1' * d + '0' * 8 + I * (2 * d)
        word = u + tail
        word += '0' * (2 * len(word))
        z = lift(word)
        m = paid_a * z + paid_b
        require(m.denominator == 1 and m > 1 and (depth_z(z) == 2) and (depth_z(int(m)) == 3), 'acquisition: m.denominator == 1 and m > 1 and (depth_z(z) == 2) and (depth_z(int(m)) == 3)')
        require(m < z and J_z(int(m)) < J_z(z), 'acquisition: m < z and J_z(int(m)) < J_z(z)')
        x19 = iterate_z(z, u)
        y5 = iterate_z(int(m), v[3:])
        require(F(y5) == aa * x19 + bb, 'acquisition: F(y5) == aa * x19 + bb')
        require(full_D(z) == 6, 'acquisition: full_D(z) == 6')
        require(full_D(int(m)) == 9, '73 complete source depth nine')
        print('73 original acquisition, depth', d, 'input bits', z.bit_length(), 'source full D', full_D(int(m)))
    A = F(631, 1024)
    B = F(51111, 65536)
    verify_transition(A, -4 * (1 - A), B, -4 * (1 - B), '', I * 2)
    C = F(459999, 524288)
    verify_transition(A, -4 * (1 - A), C, -4 * (1 - C), '', I * 3)
    P = '11110110111011011110'
    for extra in range(1, 5):
        word = P + I * (6 + extra)
        z = lift(word)
        n = z - 1
        m = (1379997 * n + 696813) // 2 ** 20
        require((1379997 * n + 696813) % 2 ** 20 == 0, 'acquisition: (1379997 * n + 696813) % 2 ** 20 == 0')
        x20 = iterate_z(z, P)
        y10 = iterate_z(m + 1, '1111101110')
        y16 = iterate_z(y10, I * 2)
        y19 = iterate_z(y10, I * 3)
        require(F(y16) == B * x20 - 4 * (1 - B), 'acquisition: F(y16) == B * x20 - 4 * (1 - B)')
        require(F(y19) == C * x20 - 4 * (1 - C), 'acquisition: F(y19) == C * x20 - 4 * (1 - C)')
        require(J_z(m + 1) < J_z(z), 'acquisition: J_z(m + 1) < J_z(z)')
    print('631 -> 51111 and 459999 are exact output clock advances on the same L4694 source.')
    smooth_a, smooth_b = (F(3, 8), F(5))
    ui, vo = ('11100', '10110')
    verify_transition(smooth_a, smooth_b, smooth_a, smooth_b, ui, vo)
    zi, zo = (F(24, 5), F(34, 5))
    require(smooth_a * zi + smooth_b == zo, 'acquisition: smooth_a * zi + smooth_b == zo')
    ci = []
    co = []
    for word, z, cyc in ((ui, zi, ci), (vo, zo, co)):
        for bit in word:
            cyc.append(z)
            require((z.numerator % 2 == 0) == (bit == '1'), "acquisition: (z.numerator % 2 == 0) == (bit == '1')")
            z = 3 * z / 2 if bit == '1' else (z + 1) / 2
        require(z == cyc[0], 'acquisition: z == cyc[0]')
    require(not set(ci) & set(co), 'acquisition: not set(ci) & set(co)')
    word = ui * 8
    z = lift(word)
    y = smooth_a * z + smooth_b
    require(y.denominator == 1, 'acquisition: y.denominator == 1')
    iterate_z(int(y), vo * 7)
    print('Smooth-slope nonjoining rational cycles', list(map(str, ci)), list(map(str, co)))
    print('ALL ACQUISITION CHECKS PASS; arbitrary input acquisition remains open.')
