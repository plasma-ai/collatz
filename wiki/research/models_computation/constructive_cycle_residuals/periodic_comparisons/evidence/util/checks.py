"""Exact rational source reconstruction, comparison checks, literal compilation, and fibre interfaces."""
from fractions import Fraction as Q
from math import gcd

def need(condition, message):
    if not condition:
        raise ValueError(message)

def word_data(word, p=3, offset=1):
    d = 2 ** sum(word) - p ** len(word)
    r = 0
    e = 0
    for a in word:
        r = p * r + offset * 2 ** e
        e += a
    if d < 0:
        d, r = (-d, -r)
    rho = [r]
    for a in word[:-1]:
        z = p * rho[-1] + offset * d
        need(z % 2 ** a == 0, 'z % 2 ** a == 0')
        rho.append(z // 2 ** a)
    need(p * rho[-1] + offset * d == 2 ** word[-1] * rho[0], 'p * rho[-1] + offset * d == 2 ** word[-1] * rho[0]')
    return (d, rho)

def v2(n):
    need(n, 'n')
    return (abs(n) & -abs(n)).bit_length() - 1

def pattern_data(bits, p=3):
    alpha, beta = (Q(1), Q(0))
    for bit in bits:
        alpha = (p if bit == '1' else 1) * alpha / 2
        beta = (p * beta + 1 if bit == '1' else beta) / 2
    power = 2 ** len(bits)
    need((power * beta).denominator == 1, '(power * beta).denominator == 1')
    return (power - p ** bits.count('1'), int(power * beta))

def check_certificate(word, bits, rot=0):
    d, rho = word_data(word)
    du, ru = pattern_data(bits)
    numerator = du * rho[rot] - d * ru
    c = v2(numerator)
    residual = Q(numerator, d * 2 ** c)
    need(0 < abs(residual) < 1, '0 < abs(residual) < 1')
    need(numerator // 2 ** c % 2, 'numerator // 2 ** c % 2')
    periodic_point = Q(ru, du)
    z = periodic_point
    for bit in bits:
        need(z.numerator % 2 == int(bit), 'z.numerator % 2 == int(bit)')
        z = (3 * z + 1) / 2 if bit == '1' else z / 2
    need(z == periodic_point, 'z == periodic_point')
    x = Q(rho[rot], d)
    y = Q(ru, du)
    for i in range(c + 1):
        bx, by = (x.numerator % 2, y.numerator % 2)
        need(by == int(bits[i % len(bits)]), 'by == int(bits[i % len(bits)])')
        need((bx == by) == (i < c), '(bx == by) == (i < c)')
        if i < c:
            x = (3 * x + 1) / 2 if bx else x / 2
            y = (3 * y + 1) / 2 if by else y / 2
    e = steps = s = 0
    multiplier = 1
    while e < c:
        s = 3 * s + 2 ** e
        multiplier *= 3
        e += word[(rot + steps) % len(word)]
        steps += 1
    modulus = 2 ** c
    u = du * pow(multiplier, -1, modulus) % modulus if c else 0
    if u > modulus // 2:
        u -= modulus
    need((du - u * multiplier) % modulus == 0, '(du - u * multiplier) % modulus == 0')
    v = (du - u * multiplier) // modulus
    need((-ru - u * s) % modulus == 0, '(-ru - u * s) % modulus == 0')
    constant = (-ru - u * s) // modulus
    unit_index = word.index(min(word))
    unit = [0] * len(word)
    unit[unit_index] -= 3
    unit[(unit_index + 1) % len(word)] += 2 ** word[unit_index]
    need(sum((a * b for a, b in zip(unit, rho))) == d, 'sum((a * b for a, b in zip(unit, rho))) == d')
    coeff = [constant * a for a in unit]
    coeff[rot] += v
    coeff[(rot + steps) % len(word)] += u * 2 ** (e - c)
    need(Q(sum((a * b for a, b in zip(coeff, rho))), d) == residual, 'Q(sum((a * b for a, b in zip(coeff, rho))), d) == residual')
    need(sum(coeff) % 2, 'sum(coeff) % 2')
    unit_price = sum(map(abs, unit))
    bound = abs(u) * 2 ** (e - c) + abs(v) + unit_price * abs(constant)
    need(sum(map(abs, coeff)) <= bound, 'sum(map(abs, coeff)) <= bound')
    even = [a - b for a, b in zip(unit, coeff)]
    value = Q(sum((a * b for a, b in zip(even, rho))), d)
    need(0 < value < 2 and sum(even) % 2 == 0, '0 < value < 2 and sum(even) % 2 == 0')
    return dict(word=word, source_D=d, source_rho=rho, rotation=rot, bits=bits, n=len(bits), k=bits.count('1'), comparison_D=du, comparison_rho=ru, N=numerator, valuation=c, normalized_residual=str(residual), forward_steps=steps, forward_E=e, forward_S=s, u=u, v=v, constant=constant, odd_vector=coeff, odd_mass=sum(map(abs, coeff)), odd_bound=bound, even_vector=even, even_value=str(value), even_mass=sum(map(abs, even)), even_height=max(map(abs, even)), even_support=sum((a != 0 for a in even)))

def verify_interfaces():
    witnesses = [check_certificate([1, 1, 1, 2, 3], '111001100100110101110110011010111'), check_certificate([1, 1, 1, 2, 3], '011110111011010011100001011111101000111'), check_certificate([1, 1, 1, 2, 3], '11110100111001100100110101110110011010111')]
    calibration = [check_certificate([1, 1, 3], '1'), check_certificate([1, 2, 2], '10', 1)]
    for rec in witnesses:
        w = rec['word']
        prefix = ''.join(('1' + '0' * (e - 1) for e in w))
        du, ru = pattern_data(prefix + rec['bits'])
        new_n = du * rec['source_rho'][0] - rec['source_D'] * ru
        need(new_n == 2 ** sum(w) * rec['N'], "new_n == 2 ** sum(w) * rec['N']")
        need(v2(new_n) == sum(w) + rec['valuation'], "v2(new_n) == sum(w) + rec['valuation']")
    d, r = word_data([1, 2, 2])
    c = v2(r[2] - r[0])
    pair = Q(r[2] - r[0], d * 2 ** c)
    ppr = Q(r[2] - r[0], 2 ** c)
    need(pair == Q(3, 5) and ppr == 3, 'pair == Q(3, 5) and ppr == 3')
    for word, expected in [([1, 1, 1, 2, 3], Q(15, 13)), ([1, 1, 1, 3, 2], Q(17, 13))]:
        d, r = word_data(word)
        best = min((Q(abs(a - b), d * 2 ** v2(a - b)) for i, a in enumerate(r) for b in r[:i]))
        need(best == expected, 'best == expected')
        blocks = []
        for s in range(len(word)):
            if word[s - 1] < 2:
                continue
            k = 1
            while word[(s + k - 1) % len(word)] == 1:
                k += 1
            blocks.append(Q(r[s] + d, d * 2 ** k))
        need(min([Q(a, d) for a in r] + blocks) == expected, 'min([Q(a, d) for a in r] + blocks) == expected')
    cases = [(3, 1, [1, 1, 1, 2, 3]), (3, 1, [1, 1, 3]), (3, 1, [1, 2, 2]), (3, -1, [1, 2]), (3, -1, [1, 1, 1, 2, 1, 1, 4]), (5, 1, [1, 1, 5]), (5, 1, [1, 3, 3]), (3, 1, [2])]
    for p, offset, w in cases:
        d, r = word_data(w, p, offset)
        g0 = gcd(d, r[0])
        need(all((gcd(d, x) == g0 for x in r)), 'all((gcd(d, x) == g0 for x in r))')
        for rr in r:
            x = Q(rr, d)
            even_integer = 2 * ((x + 1) // 2)
            odd_rounder = x - even_integer
            need(odd_rounder != 0 and -1 <= odd_rounder < 1, 'odd_rounder != 0 and -1 <= odd_rounder < 1')
            need((abs(odd_rounder) == 1) == (rr % d == 0), '(abs(odd_rounder) == 1) == (rr % d == 0)')
        for factor in [1, 2, 9, 30]:
            h = gcd(factor * r[0], factor * d)
            for modulus in [1, 2, p, 8, 4 * p * p, 64 * p]:
                normalized_h = h // gcd(h, modulus)
                need(normalized_h % g0 == 0, 'normalized_h % g0 == 0')
                vals = [factor * (a * r[0] + b * d) // modulus for a in range(-20, 21) for b in range(-20, 21) if factor * (a * r[0] + b * d) % modulus == 0]
                need(all((n % normalized_h == 0 for n in vals)), 'all((n % normalized_h == 0 for n in vals))')
                if g0 == d:
                    need(all((n % d == 0 for n in vals)), 'all((n % d == 0 for n in vals))')
    native_controls = []
    for p, offset, w in cases[3:]:
        for repetition in [1, 2, 4]:
            ww = w * repetition
            d, r = word_data(ww, p, offset)
            need(all((a % d == 0 and a // d % 2 == 1 for a in r)), 'all((a % d == 0 and a // d % 2 == 1 for a in r))')
            need(gcd(d, 2 * p) == 1, 'gcd(d, 2 * p) == 1')
            for s in range(len(ww)):
                if ww[s - 1] < 2:
                    continue
                k = 1
                while ww[(s + k - 1) % len(ww)] == 1:
                    k += 1
                num = (p - 2) * r[s] + offset * d
                need(num % 2 ** k == 0, 'num % 2 ** k == 0')
                block_num = num // 2 ** k
                need(block_num % d == 0 and block_num // d % 2 == 1, 'block_num % d == 0 and block_num // d % 2 == 1')
            native_controls.append([p, offset, repetition, str(d), len(ww)])
    dilute = []
    for k in range(2, 51):
        exponent = 2
        while 2 ** (k - 1 + exponent) <= 3 ** k:
            exponent += 1
        w = [1] * (k - 1) + [exponent]
        d, r = word_data(w)
        need(r[0] == 3 ** k - 2 ** k, 'r[0] == 3 ** k - 2 ** k')
        numerator = -r[0] - d
        need(v2(numerator) == k, 'v2(numerator) == k')
        q = Q(numerator, d * 2 ** k)
        need(q == -Q(2 ** (exponent - 1) - 1, d) and 0 < abs(q) < 1, 'q == -Q(2 ** (exponent - 1) - 1, d) and 0 < abs(q) < 1')
        dilute.append([k, exponent, str(q)])
    need(abs(2 * Q(459, 100) - 10) < 1 and abs(2 * Q(461, 100) - 10) < 1, 'abs(2 * Q(459, 100) - 10) < 1 and abs(2 * Q(461, 100) - 10) < 1')
    need(2 * Q(23, 5) - 10 == Q(-4, 5), '2 * Q(23, 5) - 10 == Q(-4, 5)')
    need(gcd(46, 10, 2) == 2, 'gcd(46, 10, 2) == 2')
    count_wide = sum((abs(4 * a + b) < 1 and abs(6 * a + b) < 1 for a in range(-10, 11) for b in range(-100, 101)))
    need(count_wide == 1, 'count_wide == 1')
    need(max(abs(Q(459, 100) - 4), abs(Q(461, 100) - 4)) < 1, 'max(abs(Q(459, 100) - 4), abs(Q(461, 100) - 4)) < 1')
    need(len(native_controls) == 15, 'all native integral repetitions')
    need(len(dilute) == 49, 'complete dilute test range')
