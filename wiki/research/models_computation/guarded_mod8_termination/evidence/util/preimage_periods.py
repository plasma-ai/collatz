"""Finite instances of rich periodic preimages under powers of 3."""
from support_checks_common import require, output_file, CHECKER
import json
import math
from fractions import Fraction

def periodic_digits(value):
    require(0 < value < 1 and value.denominator % 2 == 1, '0 < value < 1 and value.denominator % 2 == 1')
    rem = value.numerator
    initial = rem
    den = value.denominator
    bits = []
    while True:
        bit, rem = divmod(2 * rem, den)
        bits.append(str(bit))
        if rem == initial:
            return ''.join(bits)

def order2(n):
    if n == 1:
        return 1
    v = 2 % n
    r = 1
    while v != 1:
        v = 2 * v % n
        r += 1
    return r

def valuation3(n):
    v = 0
    while n % 3 == 0:
        v += 1
        n //= 3
    return v

def run():
    target_words = ['0', '1', '010', '0011', '0010011']
    killing_word = '01001101'
    exponent = 8
    results = []
    for word in target_words:
        theta = Fraction(int(word, 2), (1 << len(word)) - 1)
        c = 0
        while c + theta == 0 or (c * theta.denominator + theta.numerator) % 3 == 0:
            c += 1
        preimage = (c + theta) / 3 ** exponent
        digits = periodic_digits(preimage)
        den = preimage.denominator
        e = valuation3(den)
        d0 = den // 3 ** e
        q = order2(d0)
        v = 1 + valuation3(q)
        require(3 ** (e - v) > 1 << len(killing_word), '3 ** (e - v) > 1 << len(killing_word)')
        cyclic = digits + digits[:len(killing_word) - 1]
        position = cyclic.find(killing_word)
        require(0 <= position < len(digits), '0 <= position < len(digits)')
        Q = 3 ** (2 * exponent)
        K = math.lcm(len(digits), len(word))
        V = preimage.numerator * ((1 << K) - 1) // preimage.denominator
        require(V * preimage.denominator == preimage.numerator * ((1 << K) - 1), 'V * preimage.denominator == preimage.numerator * ((1 << K) - 1)')
        C = Q * preimage.numerator // preimage.denominator
        if theta == 1:
            require((Q * preimage).denominator == 1, '(Q * preimage).denominator == 1')
            C -= 1
        require(C + Q * V >> K == C, 'C + Q * V >> K == C')
        a = 3 ** exponent
        ci = C // a
        output = (ci + a * V) % (1 << K)
        expected = int(word * (K // len(word)), 2)
        require(K % len(word) == 0 and output == expected, 'K % len(word) == 0 and output == expected')
        results.append({'target_word': word, 'a': exponent, 'c': c, 'preimage_numerator': preimage.numerator, 'preimage_denominator': preimage.denominator, 'period': K, 'kill_word': killing_word, 'kill_position': position, 'mesh_denominator': 3 ** (e - v)})
    output_file('preimage_period_results.json').write_text(json.dumps(results, indent=2) + '\n')
    print(json.dumps(results, indent=2))
if __name__ == '__main__':
    run()
    raise SystemExit(CHECKER.finish())
