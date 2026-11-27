"""Exact replays of the repaired deep tiles and GE acquisition.

The tests construct varying finite positive originals. They do not supply
an infinite positive realization or prove the whole target.
"""
from .core import require
from fractions import Fraction as F
from random import Random
from itertools import product
from .affine import dep, verify_transition
I = '110'
TAIL = '001010011111000011110010'
EXIT73 = '00001111100100'

def Dtile(d):
    return (I * 2 + '1' * d + '0' * 10 + '1' + I * 2, '101110' + '1' * (d - 7) + TAIL)

def Wtile(r):
    return (I * r + '0', I * (r - 3) + '1111001100')

def iterate_z(z, word):
    for bit in word:
        if (z % 2 == 0) != (bit == '1'):
            raise AssertionError(('parity', bit, z))
        z = 3 * z // 2 if bit == '1' else (z + 1) // 2
    return z

def lift(word, divisible=True):
    mod = 2 ** len(word)
    z = -dep(word) * pow(3 ** word.count('1'), -1, mod) % mod
    while z < 2 or (divisible and (z - 1) % 3):
        z += mod
    require(iterate_z(z, word) >= 1, 'tiles: iterate_z(z, word) >= 1')
    return z

def depth_z(z):
    return (z & -z).bit_length() - 1

def J_z(z):
    d = depth_z(z)
    return z ** 9 // 2 ** (8 * d)

def full_D(z):
    B = z.bit_length()
    D = 0
    for s in range(15 * B + 1):
        D = max(D, 3 * depth_z(z) - 2 * s)
        z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
    return D

def main():
    a = F(119, 128)
    b = -4 * (1 - a)
    for d in range(7, 101):
        u, v = Dtile(d)
        require(len(u) == len(v) and u.count('1') == v.count('1'), "tiles: len(u) == len(v) and u.count('1') == v.count('1')")
        verify_transition(a, b, a, b, u, v)
    k = F(119, 2187)
    verify_transition(a, b, k, F(0), I * 2 + '1' * 7, '101110')
    verify_transition(k, F(0), a, b, '0' * 10 + '1' + I * 2, TAIL)
    a73 = F(73, 81)
    b73 = -4 * (1 - a73)
    k73 = F(73, 729)
    verify_transition(a73, b73, k73, F(0), '1' * 7, '1111100')
    verify_transition(k73, F(0), a73, b73, '0' * 8 + I * 2, EXIT73)
    print('Deep entry, free-run and exit identities pass; arbitrary depth follows symbolically.')
    rng = Random(729)
    passed = 0
    maxdepth = 0
    for trial in range(80):
        pairs = []
        for _ in range(8):
            pairs.append(Dtile(rng.randint(7, 60)) if rng.randrange(2) else Wtile(rng.randint(3, 15)))
        u = I * 3 + ''.join((p[0] for p in pairs)) + I * 6
        v = I * 3 + ''.join((p[1] for p in pairs)) + I * 6
        z = lift(u)
        y = a * z + b
        require(y.denominator == 1 and y > 1 and (J_z(int(y)) < J_z(z)), 'tiles: y.denominator == 1 and y > 1 and (J_z(int(y)) < J_z(z))')
        source = z
        output = int(y)
        trace = []
        for t, (bi, bo) in enumerate(zip(u[:-18], v[:-18])):
            require((source % 2 == 0) == (bi == '1') and (output % 2 == 0) == (bo == '1'), "tiles: (source % 2 == 0) == (bi == '1') and (output % 2 == 0) == (bo == '1')")
            require(depth_z(output) <= max(5, depth_z(source)), 'tiles: depth_z(output) <= max(5, depth_z(source))')
            maxdepth = max(maxdepth, depth_z(source))
            trace.append((source, output))
            source = 3 * source // 2 if bi == '1' else (source + 1) // 2
            output = 3 * output // 2 if bo == '1' else (output + 1) // 2
        require(F(output) == a * source + b, 'tiles: F(output) == a * source + b')
        passed += 1
    print('Mixed same-original positive three-divisible lifts', passed, 'maximum input depth', maxdepth)
    for d in (7, 16, 32, 64):
        u, v = Dtile(d)
        word = I * (2 * d) + u + I * (2 * d)
        word += '0' * (2 * len(word))
        z = lift(word)
        y = a * z + b
        require(y.denominator == 1 and y > 1 and (J_z(int(y)) < J_z(z)), 'tiles: y.denominator == 1 and y > 1 and (J_z(int(y)) < J_z(z))')
        dx, dy = (full_D(z), full_D(int(y)))
        require(dx == 6 and dy == 6, '119 complete depths equal six')
        print('Deep pd completion', d, 'original bits', z.bit_length(), 'input full D', dx, 'source full D', dy)
    M = {'0': '1101110', '1': '1110110'}
    OUT = {'0': '1100111', '1': '0111110'}
    g = F(17, 36)
    gb = F(-19, 9)
    for key in M:
        verify_transition(g, gb, g, gb, M[key], OUT[key])
    require(lift(M['0'],False)==92 and lift(M['1'],False)==40, 'least first-block positive residues')
    cases = {}
    for first, second in product('01', repeat=2):
        for trial in range(60):
            code = first + second + ''.join((rng.choice('01') for _ in range(10)))
            word = ''.join((M[c] for c in code))
            z = lift(word)
            x7 = iterate_z(z, M[first])
            y = g * x7 + gb
            require(y.denominator == 1, 'tiles: y.denominator == 1')
            y = int(y)
            expected = ''.join((OUT[c] for c in code[1:-1]))
            iterate_z(y, expected)
            skip = 1 if second == '1' else 4 if first == '1' else 0
            m = iterate_z(y, expected[:skip])
            require(m > 1 and J_z(m) < J_z(z), 'tiles: m > 1 and J_z(m) < J_z(z)')
            aa = F(459, 512)
            bb = F(-756 if first == '0' else -824, 512)
            require(F(y) == aa * z + bb, 'tiles: F(y) == aa * z + bb')
            if skip == 1:
                aa /= 2
                bb = (bb + 1) / 2
            elif skip == 4:
                aa *= F(9, 16)
                bb = F(9, 16) * bb + F(3, 4)
            require(F(m) == aa * z + bb, 'tiles: F(m) == aa * z + bb')
            cases[first + second] = (str(aa), str(bb), depth_z(z), depth_z(m), skip)
    print('GE all four original phase pairs and ternary-free acquisition', cases)
    for p, sigma, starts in ((3, -1, (1, 5, 17)), (5, 1, (1, 13, 17))):
        for x0 in starts:
            x = x0
            seen = []
            while x not in seen:
                seen.append(x)
                x = (p * x + sigma) // 2 if x % 2 else x // 2
            require(x == x0, 'tiles: x == x0')
            require(all((x > 0 for x in seen)), 'tiles: all((x > 0 for x in seen))')
            print('Native control', p, sigma, x0, 'cycle length', len(seen))
    print('ALL CHECKS PASS. Universal claims use the displayed identities, not finite maxima.')
