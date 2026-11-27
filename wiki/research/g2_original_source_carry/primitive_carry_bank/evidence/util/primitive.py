"""Same-original two-centre stress test; all arithmetic exact.

Each fixture fixes one positive original for its entire trace. Different
fixtures are not prefixes of one infinite positive orbit.
"""
from .core import require
from fractions import Fraction as F
from math import gcd, log2
from random import Random
from .tiles import I, lift, iterate_z, J_z, full_D
from .affine import apply

def bits(n):
    return abs(n).bit_length()

def logq(q):
    return log2(q.numerator) - log2(q.denominator)

def run_case(name, depths):
    U = I * 4 + '0' + I * 2
    d = 16
    r = 9
    entry = U + I * (2 * d) + '1' * d + '0' + I * r
    tail = ''.join(('1' * e + '0' for e in depths))
    z = lift(entry + tail + I * 5)
    original_y = F(5913, 16384) * z + F(2841, 4096)
    require(original_y.denominator == 1 and J_z(int(original_y)) < J_z(z), 'primitive: original_y.denominator == 1 and J_z(int(original_y)) < J_z(z)')
    x = iterate_z(z, entry)
    source_entry = '11101' + I * (2 * d) + '1111100' + '1' * (d - 7) + '01100011' + '10' * r
    y = iterate_z(int(original_y), source_entry)
    a = F(73, 1152) * F(2, 3) ** r
    q = F(-4)
    c = F(2)
    x_start = x
    y_start = y
    a_start = a
    require(y == c + a * (x - q), 'primitive: y == c + a * (x - q)')
    t = oi = oo = 0
    first_input_loss = first_source_loss = None
    high_ratio = F((x + 4) ** 3, y ** 4)
    largest_rel = F(0)
    primitive_max = 0
    rows = []
    initial_relative_carry = (c - a * q) / (a * x)
    high_carry = initial_relative_carry
    input_deposit = source_deposit = 0
    for j, e in enumerate(depths):
        out = ''
        before_x = x
        before_y = y
        block_a = F(1)
        block_b = F(0)
        for bi in '1' * e + '0':
            bo = '1' if y % 2 == 0 else '0'
            out += bo
            old_a = a
            old_b = c-a*q
            q = apply(bi, q)
            c = apply(bo, c)
            x = iterate_z(x, bi)
            y = iterate_z(y, bo)
            a *= F(3) ** (int(bo) - int(bi))
            require(c-a*q == (3**int(bo)*old_b + 1-int(bo) - a*(1-int(bi)))/2, 'general primitive affine carry update')
            block_a *= F(3 if bo == '1' else 1, 2)
            block_b = 3 * block_b / 2 if bo == '1' else (block_b + 1) / 2
            input_deposit = 3 * input_deposit if bi == '1' else input_deposit + 2 ** t
            source_deposit = 3 * source_deposit if bo == '1' else source_deposit + 2 ** t
            t += 1
            oi += int(bi)
            oo += int(bo)
            require(y == c + a * (x - q), 'primitive: y == c + a * (x - q)')
            require(q <= -4 and c > 0, 'primitive: q <= -4 and c > 0')
            require(x - q == F(3 ** oi, 2 ** t) * (x_start + 4), 'primitive: x - q == F(3 ** oi, 2 ** t) * (x_start + 4)')
            require(y - c == F(3 ** oo, 2 ** t) * (y_start - 2), 'primitive: y - c == F(3 ** oo, 2 ** t) * (y_start - 2)')
            if q.denominator > 1 and first_input_loss is None:
                first_input_loss = t
            if c.denominator > 1 and first_source_loss is None:
                first_source_loss = t
            if first_input_loss is not None:
                require(q.denominator == 2 ** (t - first_input_loss + 1), 'primitive: q.denominator == 2 ** (t - first_input_loss + 1)')
            if first_source_loss is not None:
                require(c.denominator == 2 ** (t - first_source_loss + 1), 'primitive: c.denominator == 2 ** (t - first_source_loss + 1)')
        b = c - a * q
        den = a.denominator * b.denominator // gcd(a.denominator, b.denominator)
        anum = int(a * den)
        bnum = int(b * den)
        require(gcd(gcd(abs(anum), abs(bnum)), den) == 1, 'primitive: gcd(gcd(abs(anum), abs(bnum)), den) == 1')
        require(anum * x + bnum == den * y, 'primitive: anum * x + bnum == den * y')
        primitive_max = max(primitive_max, bits(den))
        require(y == block_a * before_y + block_b, 'primitive: y == block_a * before_y + block_b')
        A = block_b / block_a
        largest_rel = max(largest_rel, A / before_y)
        require(den == a.denominator, 'primitive: den == a.denominator')
        carry = F(bnum, anum * x)
        high_carry = max(high_carry, carry)
        require(F(y, y_start) * F(2 ** t, 3 ** oo) == F(x, x_start) * F(2 ** t, 3 ** oi) * (1 + carry) / (1 + initial_relative_carry), 'primitive: F(y, y_start) * F(2 ** t, 3 ** oo) == F(x, x_start) * F(2 ** t, 3 ** oi) * (1 + carry) / (1 + initial_relative_carry)')
        require(x_start <= F(x) * F(2 ** t, 3 ** oi) <= x_start + 4, 'primitive: x_start <= F(x) * F(2 ** t, 3 ** oi) <= x_start + 4')
        require(abs(q) <= F(4 * 3 ** oi, 2 ** t), 'primitive: abs(q) <= F(4 * 3 ** oi, 2 ** t)')
        ratio = F((x + 4) ** 3, y ** 4)
        high_ratio = max(high_ratio, ratio)
        rows.append((j, e, out, oi, oo, bits(x), bits(y), logq(ratio) / 4, bits(q.denominator), bits(c.denominator), bits(den), logq(c / y)))
    require(full_D(z) == 6, 'primitive fixture full input depth six')
    if name == 'depth3':
        require((x+4)**3 > 2**1316*y**4, 'uniform power extension counterexample')
        require(high_carry < F(1,2**725) and largest_rel < F(1,2**725), 'small actual relative carry and costs')
        require(out == '0001' and A == 7, 'last relative deposit seven')
        require(21**4*(before_x+4)**3 > 20**4*before_y**4, 'local relative-cost constant fails on the same original')
        require(q.denominator == 2**1022 and c.denominator == 2**1020 and den == 3**435, 'primitive denominator cancels dyadic centres')
    print('CASE', name, 'blocks', len(depths), 'original bits', bits(z), 'cuts', len(entry), len(source_entry), 'output odd defect', oo - oi, 'max log2(X^.75/Y)', round(logq(high_ratio) / 4, 6), 'last log2(X^.75/Y)', round(logq(F((x + 4) ** 3, y ** 4)) / 4, 6), 'max primitive denominator bits', primitive_max, 'last source-centre share log2', round(logq(c / y), 6), flush=True)
    print('ROWS block,depth,out,oi,oo,Xbits,Ybits,log2 ratio,qdenbits,cdenbits,affdenbits,log2(c/Y)', rows[:5] + rows[-5:], flush=True)
    print('RELATIVE max log2', round(logq(largest_rel), 6), 'maximum carry log2', round(logq(high_carry), 6), 'input full D', full_D(z), 'virtual source', str(c) if bits(c.numerator) < 80 else (bits(c.numerator), bits(c.denominator)), flush=True)
    return rows

def main():
    rng = Random(73)
    cases = [('depth3', [3] * 256), ('mixed2345', [2, 3, 2, 4, 2, 5] * 64), ('sparse_excursions', [2] * 40 + [3] + [2] * 40 + [4] + [2] * 40 + [5] + [2] * 40), ('dense_random', [rng.randrange(2, 17) for _ in range(160)]), ('growing_excursions', sum(([2] * 8 + [e] for e in range(3, 80)), []))]
    for name, ds in cases:
        run_case(name, ds)
    print('ALL FIXED-ORIGINAL MOVING-CENTRE CHECKS PASS.')
