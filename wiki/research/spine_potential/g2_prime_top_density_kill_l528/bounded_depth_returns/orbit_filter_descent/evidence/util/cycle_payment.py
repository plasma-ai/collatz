"""Exact original-source payment by a negative-cycle affine offset.

The negative cycle is used only to derive the affine formula. All retained
positive witnesses are one ordinary source, replayed literally end to end.
"""
from fractions import Fraction as Q

def affine(word, multiplier=3, sign=1):
    p, b = (Q(1), Q(0))
    for bit in word:
        e = int(bit)
        p, b = (Q(multiplier ** e, 2) * p, Q(multiplier ** e, 2) * b + Q(sign * e, 2))
    return (p, b)

def literal(n, word, multiplier=3, sign=1):
    for bit in word:
        if not n % 2 == int(bit):
            raise RuntimeError('Exact obligation failed: n % 2 == int(bit)')
        n = (multiplier * n + sign) // 2 if n % 2 else n // 2
    return n

def phase(multiplier=3, sign=1):
    p, b = (Q(0), Q(0))
    for k, c in ((0, 1), (1, 1), (2, 1), (4, -1), (5, -1)):
        pp, bb = affine('11011'[:k], multiplier, sign)
        p += c * pp
        b += c * bb
    return (p, b)

def main():
    incoming = '111110110'
    cylinder = incoming + '11011'
    base = '10001011110010'
    cycle = '011'
    if not affine(cycle) == (Q(9, 8), Q(5, 4)):
        raise RuntimeError('Exact obligation failed: affine(cycle) == (Q(9, 8), Q(5, 4))')
    if not literal(-10, cycle) == -10:
        raise RuntimeError('Exact obligation failed: literal(-10, cycle) == -10')
    if not literal(10, cycle, sign=-1) == 10:
        raise RuntimeError('Exact obligation failed: literal(10, cycle, sign=-1) == 10')
    pi, bi = affine(incoming)
    pb, bb = phase()
    pu, bu = affine(base)
    a0, b0 = (pb * pi, pb * bi + bb)
    if not (a0, b0) == (Q(37179, 16384), Q(-677, 16384)):
        raise RuntimeError('Exact obligation failed: (a0, b0) == (Q(37179, 16384), Q(-677, 16384))')
    if not (17 * pu, bu - 10 * pu) == (a0, b0):
        raise RuntimeError('Exact obligation failed: (17 * pu, bu - 10 * pu) == (a0, b0)')
    r = 0
    while Q(68, 9) * Q(8, 9) ** r >= 1:
        r += 1
    if not r == 18:
        raise RuntimeError('Exact obligation failed: r == 18')
    alpha = Q(68, 9) * Q(8, 9) ** r
    if not 0 < alpha < Q(91, 100):
        raise RuntimeError('Exact obligation failed: 0 < alpha < Q(91, 100)')
    modulus = 9 ** (r + 1)
    n0 = 15775 + 16384 * (-15775 * pow(16384, -1, modulus) % modulus)
    word = '11' + cycle * r + base
    po, bo = affine(word)
    if not (po * alpha, bo - 5 * po) == (a0, b0):
        raise RuntimeError('Exact obligation failed: (po * alpha, bo - 5 * po) == (a0, b0)')
    rows = []
    for j in (0, 1, 2, 64):
        n = n0 + j * 16384 * modulus
        m = alpha * n - 5
        if not (m.denominator == 1 and 0 < m < n):
            raise RuntimeError('Exact obligation failed: m.denominator == 1 and 0 < m < n')
        if not n % modulus == 0:
            raise RuntimeError('Exact obligation failed: n % modulus == 0')
        x = literal(n, incoming)
        literal(n, cylinder)
        y = Q(17 * x - 75, 32)
        if not (y.denominator == 1 and literal(int(m), word) == y):
            raise RuntimeError('Exact obligation failed: y.denominator == 1 and literal(int(m), word) == y')
        z, p = (int(y), a0)
        peak = p
        for bit in word[::-1]:
            if bit == '0':
                z, p = (2 * z, 2 * p)
            else:
                if not z % 3 == 2:
                    raise RuntimeError('Exact obligation failed: z % 3 == 2')
                z, p = ((2 * z - 1) // 3, 2 * p / 3)
            if not z > 0:
                raise RuntimeError('Exact obligation failed: z > 0')
            peak = max(peak, p)
        if not (z == m and p == alpha and (peak == Q(51, 2))):
            raise RuntimeError('Exact obligation failed: z == m and p == alpha and (peak == Q(51, 2))')
        rows.append({'n': n, 'm': int(m), 'target': int(y), 'peak_price': str(peak)})
    controls = []
    for multiplier, sign in ((3, 1), (3, -1), (5, 1)):
        pi, bi = affine(incoming, multiplier, sign)
        pb, bb = phase(multiplier, sign)
        po, bo = affine(word, multiplier, sign)
        lead = po * alpha - pb * pi
        const = -5 * po + bo - (pb * bi + bb)
        if not (lead == 0 and const == 0) == (multiplier == 3 and sign == 1):
            raise RuntimeError('Exact obligation failed: (lead == 0 and const == 0) == (multiplier == 3 and sign == 1)')
        if multiplier == 3 and sign == -1:
            if not (lead == 0 and const == -10 * po):
                raise RuntimeError('Exact obligation failed: lead == 0 and const == -10 * po')
        if multiplier == 5:
            if not (pb == Q(-563, 32) and lead > 0):
                raise RuntimeError('Exact obligation failed: pb == Q(-563, 32) and lead > 0')
        controls.append({'multiplier': multiplier, 'sign': sign, 'leading_residual': str(lead), 'constant_residual': str(const)})
    return {'cycle': cycle, 'base_word': base, 'repetitions': r, 'first_paying_price': str(alpha), 'previous_price': str(Q(68, 9) * Q(8, 9) ** (r - 1)), 'source_offset': -5, 'original_ternary_guard': '0 mod 3^38', 'unoptimized_phase_10': {'repetitions': 25, 'original_zero_digits': 50, 'price': str(17 * Q(8, 9) ** 25), 'offset': -10}, 'modulus': modulus, 'full_word': word, 'word_length': len(word), 'odd_count': word.count('1'), 'witnesses': rows, 'controls': controls, 'scope': 'Conditional entire D23 tail, author proof, not H2 coverage.'}
