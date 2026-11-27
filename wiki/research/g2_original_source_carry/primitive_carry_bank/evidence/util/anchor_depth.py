"""Fixed paid anchor 1: tiny initial cost does not bound full future depth.

The input and source are fixed positive original integers in each case.
Changing the parameter changes the original; cofinal sourcewise H2 is open.
"""
from .core import require
from fractions import Fraction as F
from .guarded_transport import M, U
from .tiles import I, J_z, depth_z, full_D, iterate_z, lift
from .ordinary_anchors import anchor

def branch(z):
    require(z.denominator % 2, 'anchor_depth: z.denominator % 2')
    return '1' if z.numerator % 2 == 0 else '0'

def shadow(z, length):
    word = ''
    for _ in range(length):
        bit = branch(z)
        word += bit
        z = 3 * z / 2 if bit == '1' else (z + 1) / 2
        require(z.denominator == 17, 'anchor_depth: z.denominator == 17')
    return (word, z)

def main():
    first_integer, clearing = anchor(5)
    require(first_integer == 1 and len(clearing) == 15, 'anchor_depth: first_integer == 1 and len(clearing) == 15')
    r = 14
    input_entrance = U + '1110' + I * r + '1' * 7 + '0' + I * 5
    source_entrance = '1111' + I * r + '00101' + clearing
    require(len(input_entrance) == 88 and len(source_entrance) == 66, 'anchor_depth: len(input_entrance) == 88 and len(source_entrance) == 66')
    for j in (10, 12, 16, 24, 40, 64):
        V = 6 * j
        h = V
        L = 2 * j - 1
        pole = -F(4 * (3 ** (j + 11) + 17), 17)
        w, last = shadow(pole, h + 3)
        flip = '0' if branch(last) == '1' else '1'
        head = input_entrance + I * L + w + flip
        N = lift(head + '0' * (4 * len(head)))
        Z = M[0] * N + M[1]
        require(Z.denominator == 1 and J_z(int(Z)) < J_z(N), 'anchor_depth: Z.denominator == 1 and J_z(int(Z)) < J_z(N)')
        Z = int(Z)
        X = iterate_z(N, input_entrance)
        Y = iterate_z(Z, source_entrance)
        require(F(Y) == 2 + F(34, 3 ** 12) * (X + 4), 'anchor_depth: F(Y) == 2 + F(34, 3 ** 12) * (X + 4)')
        k = F(X + 4, 3 ** 12 * 2 ** (V - 1))
        require(k.denominator == 1 and k > 0 and int(k) % 2, 'anchor_depth: k.denominator == 1 and k > 0 and int(k) % 2')
        k = int(k)
        require(Y == 2 + 17 * 2 ** V * k, 'anchor_depth: Y == 2 + 17 * 2 ** V * k')
        kk0 = -pow(17 * 3 ** (3 * j - 1), -1, 2 ** (h + 2)) % 2 ** (h + 2)
        require(k % 2 ** (h + 2) == (kk0 + 2 ** (h + 1)) % 2 ** (h + 2), 'anchor_depth: k % 2 ** (h + 2) == (kk0 + 2 ** (h + 1)) % 2 ** (h + 2)')
        at_spike = iterate_z(Y, '10' * (V // 2) + '0')
        require(at_spike == (3 + 17 * 3 ** (3 * j) * k) // 2, 'anchor_depth: at_spike == (3 + 17 * 3 ** (3 * j) * k) // 2')
        require(depth_z(at_spike) == h, 'anchor_depth: depth_z(at_spike) == h')
        D_orig = full_D(N)
        D_input = full_D(X)
        D_source = full_D(Y)
        require(D_orig == D_input == 6, 'anchor_depth: D_orig == D_input == 6')
        require(D_source >= 3 * h - 2 * (V + 1) == 6 * j - 2, 'anchor_depth: D_source >= 3 * h - 2 * (V + 1) == 6 * j - 2')
        require(J_z(2) * 4 < J_z(N), 'anchor_depth: J_z(2) * 4 < J_z(N)')
        print('FIXED_ANCHOR_DEPTH', 'j', j, 'original_bits', N.bit_length(), 'anchor', 1, 'input_D_original_and_landing', 6, 'source_D_landing', D_source, 'lower_bound', 6 * j - 2, 'source_spike_clock', V + 1, 'spike_depth', h, 'original_input_clock', 88, 'original_source_clock', 66, flush=True)
    print('ALL FIXED-ORIGINAL COMPLETE-DEPTH CHECKS PASS. No cofinal counterexample is claimed.')
if __name__ == '__main__':
    main()
