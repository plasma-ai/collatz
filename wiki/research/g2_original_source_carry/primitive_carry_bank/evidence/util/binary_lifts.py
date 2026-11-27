"""First test of the original-preserving GE lift instrument; no infinite exclusion."""
from .core import require
from fractions import Fraction as F
P = 243
Q = 128
DIGITS = (172, 136)

def extend(r, z, k, bit):
    c = DIGITS[bit]
    b = -(P * z + c) * pow(pow(P, k + 1, Q), -1, Q) % Q
    rn = r + Q ** k * b
    zn = (P * z + c + P ** (k + 1) * b) // Q
    require(Q * zn == P * z + c + P ** (k + 1) * b, 'binary_lifts: Q * zn == P * z + c + P ** (k + 1) * b')
    require(rn >= r, 'binary_lifts: rn >= r')
    return (rn, zn, b)

def main():
    r = z = 0
    code = '011110'
    for k, c in enumerate(code):
        r, z, b = extend(r, z, k, int(c))
    require(r == 61570880604, 'binary_lifts: r == 61570880604')
    print('six-block original and endpoint', r, z, flush=True)
    for c in range(2):
        rn, zn, b = extend(r, z, 6, c)
        require(b > 0, 'binary_lifts: b > 0')
        print('attempted seventh bit', c, 'lift digit', b, 'changed original', rn, 'changed endpoint', zn, flush=True)
    for h in range(1, 8):
        for c in range(2):
            a = extend(r, z, 6, c)
            bb = extend(r, z + Q ** h, 6, c)
            require(a[2] == bb[2], 'binary_lifts: a[2] == bb[2]')
            require(bb[1] - a[1] == P * Q ** (h - 1), 'binary_lifts: bb[1] - a[1] == P * Q ** (h - 1)')
            require((bb[1] - a[1]) % Q ** h != 0, 'binary_lifts: (bb[1] - a[1]) % Q ** h != 0')
    print('Every fixed endpoint truncation loses one base-128 digit per transition.')
    for word in ('0', '1', '01', '011110', '0010111'):
        length = len(word)
        A = P ** length
        B = Q ** length
        E = 0
        for j, bit in enumerate(word):
            E = P * E + DIGITS[int(bit)] * Q ** j
        shadow = F(-E, A - B)
        require(shadow < 0, 'binary_lifts: shadow < 0')
        r = z = 0
        repetitions = 60
        for k, bit in enumerate(word * repetitions):
            r, z, b = extend(r, z, k, int(bit))
            if (k + 1) % length == 0:
                divisor = Q ** (k + 1)
                numerator = (A - B) * r + E
                require(numerator % divisor == 0, 'binary_lifts: numerator % divisor == 0')
                require(numerator >= divisor, 'binary_lifts: numerator >= divisor')
        print('periodic code', word, 'negative shadow', shadow, 'last original bits', r.bit_length(), 'positive integer lower bound passed', flush=True)
    rows = [(0, 0, 0, 0)]
    best = (0, None)
    for k in range(18):
        nxt = []
        for r, z, code, zero_run in rows:
            for bit in range(2):
                rn, zn, b = extend(r, z, k, bit)
                nr = zero_run + 1 if b == 0 else 0
                newcode = 2 * code + bit
                if nr > best[0]:
                    best = (nr, (k + 1, rn, zn, f'{newcode:0{k + 1}b}'))
                nxt.append((rn, zn, newcode, nr))
        rows = nxt
    print('finite census 18 blocks, longest consecutive zero lifts', best, flush=True)
    for original, z, code, zero_run in rows:
        depth = 18
        while depth < 30:
            legal = [bit for bit, c in enumerate(DIGITS) if (P * z + c) % Q == 0]
            require(len(legal) <= 1, 'binary_lifts: len(legal) <= 1')
            if not legal:
                break
            bit = legal[0]
            z = (P * z + DIGITS[bit]) // Q
            code = 2 * code + bit
            depth += 1
            zero_run += 1
            if zero_run > best[0]:
                best = (zero_run, (depth, original, z, f'{code:0{depth}b}'))
    require(best == (3,(16,1990154519345679494715849384,56653619365893201649853102199959,'1001101011000100')), 'three-zero lift witness and finite maximum')
    print('held-original zero-lift continuation best', best, flush=True)
    print('ALL EXACT LIFT TESTS PASS. Arbitrary-code all-length height growth remains open.')
