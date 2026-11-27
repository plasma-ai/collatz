"""Exact original-source transport, canonical poles, and a new acquisition.

Finite positive lifts test the identities; no lift family is an infinite
ordinary orbit. The state update reads the input bits and the retained affine
state, not a newly chosen source. All computations use rational arithmetic.
"""
from .core import require
from fractions import Fraction as F
from math import log2
from random import Random
from .tiles import I, J_z, depth_z, full_D, iterate_z, lift
from .affine import apply, dep, verify_transition
U = I * 4 + '0' + I * 2
G = (F(17, 36), F(-19, 9))
M = (F(334611, 2097152), F(71443, 524288))

def logq(q):
    return log2(abs(q.numerator)) - log2(q.denominator)

def bit(q):
    require(q.denominator % 2 == 1, 'guarded_transport: q.denominator % 2 == 1')
    return '1' if q.numerator % 2 == 0 else '0'

def transition(a, b, i):
    c = b if i == '1' else a + b
    o = bit(c)
    an = a * F(3) ** (int(o) - int(i))
    bn = (F(3) ** int(o) * b + 1 - int(o) - an * (1 - int(i))) / 2
    require(an.denominator % 2 and bn.denominator % 2, 'guarded_transport: an.denominator % 2 and bn.denominator % 2')
    return (an, bn, o)

def rational_orbit(z, cap=4096):
    seen = {}
    states = []
    word = ''
    for _ in range(cap):
        if z in seen:
            j = seen[z]
            return dict(start=str(states[0]), prefix=word[:j], period=word[j:], cycle=[str(x) for x in states[j:]], capped=False)
        seen[z] = len(states)
        states.append(z)
        b = bit(z)
        word += b
        z = apply(b, z)
    return dict(start=str(states[0]), capped=True, steps=cap, endpoint_bits=(abs(z.numerator).bit_length(), z.denominator.bit_length()))

def trace(name, depths):
    word = U + ''.join(('1' * d + '0' for d in depths)) + I * 8
    original = lift(word)
    m = F(5913, 16384) * original + F(2841, 4096)
    require(m.denominator == 1 and J_z(int(m)) < J_z(original), 'guarded_transport: m.denominator == 1 and J_z(int(m)) < J_z(original)')
    x = iterate_z(original, U)
    y = iterate_z(int(m), '11101')
    a, b = (F(73, 81), F(-32, 81))
    require(a * x + b == y, 'guarded_transport: a * x + b == y')
    min_a = max_a = a
    max_rho = b / (a * x)
    max_den_bits = 0
    input_ones = source_ones = 0
    centre_obstructions = 0
    first_rows = []
    for j, d in enumerate(depths):
        q = F(-2 ** d, 3 ** d - 2 ** (d + 1))
        c = a * q + b
        require(c.denominator % 2, 'guarded_transport: c.denominator % 2')
        if c != 2:
            centre_obstructions += 1
        r = c
        out = ''
        for i in '1' * d + '0':
            a, b, o = transition(a, b, i)
            require(o == bit(r), 'guarded_transport: o == bit(r)')
            r = apply(o, r)
            x = iterate_z(x, i)
            y = iterate_z(y, o)
            require(a * x + b == y, 'guarded_transport: a * x + b == y')
            require(b.denominator <= a.denominator, 'guarded_transport: b.denominator <= a.denominator')
            require(a.denominator * y - a.numerator * x == b * a.denominator, 'guarded_transport: a.denominator * y - a.numerator * x == b * a.denominator')
            input_ones += int(i)
            source_ones += int(o)
            out += o
            min_a = min(min_a, a)
            max_a = max(max_a, a)
            max_rho = max(max_rho, b / (a * x))
            max_den_bits = max(max_den_bits, a.denominator.bit_length())
        require(r == a * q + b, 'guarded_transport: r == a * q + b')
        if j < 3 or j >= len(depths) - 3:
            first_rows.append((j, d, out, str(a), str(c)))
    print('TRACE', name, 'original_bits', original.bit_length(), 'blocks', len(depths), 'count_defect', source_ones - input_ones, 'log2_slope_range', (round(logq(min_a), 4), round(logq(max_a), 4)), 'log2_max_relative_carry', None if not max_rho else round(logq(max_rho), 4), 'primitive_denominator_bits', max_den_bits, 'full_D_original', full_D(original), 'resets_that_would_change_source', centre_obstructions, flush=True)
    print('FIRST_OUTPUTS', name, [(j, d, out) for j, d, out, *_ in first_rows], flush=True)

def acquisition():
    a, b = M
    verify_transition(a, b, *G, U + '1110', '1111')
    verify_transition(*G, *G, I, I)
    verify_transition(*G, *G, '1110', '0111')
    guard = U + '1110' + '11'
    mod = 2 ** len(guard)
    r = -dep(guard) * pow(3 ** guard.count('1'), -1, mod) % mod
    yy = a * r + b
    require(yy.denominator == 1 and depth_z(int(yy)) >= 4, 'guarded_transport: yy.denominator == 1 and depth_z(int(yy)) >= 4')
    require((a * mod).denominator == 1 and int(a * mod) % 16 == 0, 'guarded_transport: (a * mod).denominator == 1 and int(a * mod) % 16 == 0')
    require(0 < a < 1 and a + b < 1, 'guarded_transport: 0 < a < 1 and a + b < 1')
    print('ACQUISITION', 'M(z)=', str(a), '*z+', str(b), 'guard_bits', len(guard), 'guard_residue_z', r, 'least_source_z', int(yy), 'source_depth', depth_z(int(yy)), flush=True)
    rng = Random(4924)
    for trial in range(64):
        ds = [3] + [rng.choice((2, 3)) for _ in range(32)]
        word = U + ''.join(('1' * d + '0' for d in ds)) + I * 8
        z = lift(word)
        y = a * z + b
        require(y.denominator == 1 and 1 < y < z, 'guarded_transport: y.denominator == 1 and 1 < y < z')
        y = int(y)
        require(depth_z(z) == 2 and depth_z(y) >= 4, 'guarded_transport: depth_z(z) == 2 and depth_z(y) >= 4')
        require(J_z(y) * 2 ** 16 < J_z(z), 'guarded_transport: J_z(y) * 2 ** 16 < J_z(z)')
        x = iterate_z(z, U + '1110')
        y = iterate_z(y, '1111')
        require(y == G[0] * x + G[1], 'guarded_transport: y == G[0] * x + G[1]')
        for d in ds[1:]:
            x = iterate_z(x, '1' * d + '0')
            y = iterate_z(y, I if d == 2 else '0111')
            require(y == G[0] * x + G[1], 'guarded_transport: y == G[0] * x + G[1]')
    print('64 literal fixed-original acquisitions and D23 continuations pass.', flush=True)

def backward_certificate():
    """Check the short certificate, without replaying its discovery search."""
    n=36780625642166553222950907
    m=5868531192183967848055279
    v="111101110111011101110111011101110111011101110111110110"
    x=n+1
    for _ in range(73):
        x=3*x//2 if x%2==0 else (x+1)//2
    y=iterate_z(m+1,v)
    require(len(v)==54,"backward certificate source clock")
    require(y==G[0]*x+G[1]==11881768730672682431049388028,
            "backward certificate exact G image")
    require(J_z(m+1)*2**39<J_z(n+1),"backward certificate original J9 payment")

def main():
    backward_certificate()
    acquisition()
    for a, b, name in ((F(73, 81), F(-32, 81), '73'), (*G, '17')):
        for d in (2, 3, 4, 5, 7):
            q = F(-2 ** d, 3 ** d - 2 ** (d + 1))
            print('SHADOW', name, 'depth', d, rational_orbit(a * q + b), flush=True)
        print('LONG_ODD_SHADOW', name, rational_orbit(b), flush=True)
    trace('constant3', [3] * 96)
    trace('mixed2345', [2, 3, 2, 4, 2, 5] * 32)
    trace('growing', list(range(7, 48)))
    trace('H2_padded', sum(([2] * (2 * e) + [e] for e in range(7, 30)), []))
    print('ALL EXACT STATE TESTS PASS; no infinite supplier or centre reset is asserted.')
if __name__ == '__main__':
    main()
