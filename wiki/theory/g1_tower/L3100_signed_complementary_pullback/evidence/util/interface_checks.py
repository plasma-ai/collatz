"""Exact finite mathematical checks; see the owning evidence page."""

from checking import require
from fractions import Fraction
from itertools import product
from math import gcd
from pathlib import Path
import sys
from word import deposit, period_form, prefix, least_realizer, realizes

def vt(n, p):
    if n == 0:
        raise ValueError('zero valuation')
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v

def determinant_form(pre, half, other, a, eta):
    """2^(t+kL) (E_other*y_t - E_half*y_(t+kL))."""
    o, et = deposit(pre, a)
    oh, eh = deposit(half, a)
    ob, eb = deposit(other, a)
    require(oh == ob and len(half) == len(other), 'oh == ob and len(half) == len(other)')
    u, v = (a ** oh, 2 ** len(half))
    z = v * eb - u * eh
    return (z * a ** o * (a - 2), eta * (z * (a ** o + et) - 2 ** len(pre) * eh ** 2))

def check_det():
    count = 0
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        letters = [[1, 0], [0, 1]]
        for k in range(1, 6):
            r = (a ** k - 4 ** k) // (a - 4)
            for bits in product(range(2), repeat=k):
                half = sum((letters[b] for b in bits), [])
                other = sum((letters[1 - b] for b in bits), [])
                _, eh = deposit(half, a)
                for pre in [[], [1, 1, 1, 0], [0, 1, 1, 0, 1]]:
                    word = pre + half + other
                    m = least_realizer(word, a, eta)
                    require(realizes(m, word, a, eta), 'realizes(m, word, a, eta)')
                    u, v = determinant_form(pre, half, other, a, eta)
                    kprec = len(pre) + 2 * len(half)
                    require((u * m + v) % 2 ** kprec == 0, '(u * m + v) % 2 ** kprec == 0')
                    if a == 3:
                        require(gcd(r, gcd(u, v)) == gcd(r, eh), 'gcd(r, gcd(u, v)) == gcd(r, eh)')
                    pu, pv, _, _ = period_form(word, len(pre), 2 * len(half), a, eta)
                    require(pu % r == 0 and pv % r == 0, 'pu % r == 0 and pv % r == 0')
                    count += 1
    print('complement determinant/period identities and precision:', count)
    for pre in [[], [1, 1, 1, 0]]:
        half, other = ([1, 0, 0, 1], [0, 1, 1, 0])
        word = pre + half + other
        u, v = determinant_form(pre, half, other, 3, 1)
        g = gcd(u, v)
        kprec = len(pre) + 2 * len(half)
        m = least_realizer(word)
        print('det fixture', 'prefix', pre, 'seed', m, 'raw', (u, v), 'gcd', g, 'primitive', (u // g, v // g), 'precision', kprec - vt(g, 2), 'root', Fraction(-v, u), 'value', (u * m + v) // g)
        pu, pv, _, _ = period_form(word, len(pre), 2 * len(half))
        pg = gcd(pu, pv)
        print('period fixture', 'raw', (pu, pv), 'gcd', pg, 'primitive', (pu // pg, pv // pg), 'precision', kprec, 'root', Fraction(-pv, pu), 'value', (pu * m + pv) // pg)

def corrected_content():
    pre, win = ([1], [1])
    u, v, n, e = period_form(pre + win, 1, 1, 5, 1)
    print('5x+1 content counterexample', 'prefix', pre, 'window', win, 'raw', (u, v), 'content', gcd(u, v), 'window content', gcd(n, e))
    require((u, v, n, e) == (45, 15, 3, 0), '(u, v, n, e) == (45, 15, 3, 0)')
    count = 0
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        for t in range(5):
            for l in range(1, 6):
                for w in product(range(2), repeat=t + l):
                    u, v, n, e = period_form(w, t, l, a, eta)
                    g = gcd(u, v)
                    require(g % 2, 'g % 2')
                    for p in (3, 5):
                        if a * (a - 2) % p == 0:
                            while g % p == 0:
                                g //= p
                    require(gcd(n, e) % g == 0, 'gcd(n, e) % g == 0')
                    count += 1
    print('corrected prime-to-a(a-2) content:', count)

def four_row_repair():
    count = 0
    for a, eta in [(3, 1), (3, -1), (5, 1)]:
        for letters in [([1, 0], [0, 1]), ([1, 1, 0], [1, 0, 1]), ([1, 1, 0, 0], [0, 1, 1, 0])]:
            length = len(letters[0])
            odd, e0 = deposit(letters[0], a)
            _, e1 = deposit(letters[1], a)
            p, q = (a ** odd, 2 ** length)
            for k in range(2, 7):
                for bits in product(range(2), repeat=k):
                    macro = list(bits) + [1 - b for b in bits]
                    window = sum((letters[b] for b in macro), [])
                    _, eh = deposit(window[:k * length], a)
                    aa = (p - q) * (p ** k + q ** k)
                    bb = eta * ((p - q) * eh + q ** k * (e0 + e1))
                    for pre in [[], [1, 1, 1, 0], [0, 1, 1, 0, 1]]:
                        o, et = deposit(pre, a)
                        target = (aa * a ** o * (a - 2), aa * eta * (a ** o + et) + 2 ** len(pre) * bb)
                        word = pre + window
                        terms = []
                        for j in [k - 2, k - 1, 2 * k - 2, 2 * k - 1]:
                            t = len(pre) + j * length
                            op, ep = deposit(word[:t], a)
                            terms.append((Fraction(a ** op * (a - 2), 2 ** t), Fraction(eta * (a ** op + ep), 2 ** t)))
                        coeff = tuple((-terms[0][i] + terms[1][i] - terms[2][i] + terms[3][i] for i in range(2)))
                        scale = Fraction(p ** (k - 2), 2 ** len(pre) * q ** (2 * k - 1))
                        require(coeff == tuple((scale * z for z in target)), 'coeff == tuple((scale * z for z in target))')
                        require(-[e0, e1][macro[k - 2]] + [e0, e1][macro[k - 1]] - [e0, e1][macro[2 * k - 2]] + [e0, e1][macro[2 * k - 1]] == 0, '-[e0, e1][macro[k - 2]] + [e0, e1][macro[k - 1]] - [e0, e1][macro[2 * k - 2]] + [e0, e1][macro[2 * k - 1]] == 0')
                        m = least_realizer(word, a, eta)
                        val = coeff[0] * m + coeff[1]
                        require(val.denominator == 1 and val.numerator % q == 0, 'val.denominator == 1 and val.numerator % q == 0')
                        require((target[0] * m + target[1]) % (2 ** len(pre) * q ** (2 * k)) == 0, '(target[0] * m + target[1]) % (2 ** len(pre) * q ** (2 * k)) == 0')
                        count += 1
    print('four-row repair identities, carries, actual lifts, full precision:', count)

def noncyclotomic_example():
    from sympy import Poly, symbols, cyclotomic_poly, divisors
    x = symbols('x')
    for n in range(2, 11):
        for bits in product(range(2), repeat=n):
            if min(bits) == max(bits):
                continue
            f = Poly(sum((b * x ** (n - 1 - j) for j, b in enumerate(bits))), x)
            if any((f.rem(Poly(cyclotomic_poly(m, x), x)).is_zero for m in divisors(n) if m > 1)):
                continue
            word = sum(([[1, 0], [0, 1]][b] for b in bits), [])
            o, e = deposit(word)
            g = gcd(3 ** o - 2 ** len(word), e)
            if g > 1:
                print('noncyclotomic numeric content', 'bits', bits, 'N', 3 ** o - 2 ** len(word), 'E', e, 'gcd', g, 'polynomial', str(f.as_expr()))
                return
    raise AssertionError('No counterexample in stated range')

def cycle_controls():
    from word import orbit_word
    for a, eta, seed, period in [(3, 1, 1, 2), (3, -1, 5, 3), (5, 1, 1, 5)]:
        w = orbit_word(seed, 4 * period, a, eta)
        require(w == w[:period] * 4, 'w == w[:period] * 4')
        u, v, n, e = period_form(w, 0, len(w), a, eta)
        g = gcd(u, v)
        require(u * seed + v == 0, 'u * seed + v == 0')
        require(abs(u // g) == 1, 'abs(u // g) == 1')
        x = seed
        for b in w:
            y = (a - 2) * x + eta
            if a == 5:
                require(y % 3 == 1, 'y % 3 == 1')
            x = (a * x + eta) // 2 if b else x // 2
        print('cyclic root preserved', a, eta, seed, 'primitive', (u // g, v // g))
