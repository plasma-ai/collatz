"""Literal negative cycles and original-price helpers used by all-phase tests."""

from .common import DATA, need

D, C0, JSTAR = DATA['D'], DATA['C0'], DATA['j']


def exponent(j):
    return DATA['N0']+DATA['P']*j


def boundary_residue(j, trits):
    return (pow(2, exponent(j)+2, 3**trits)-4) % (3**trits)


def b_residue(j, trits):
    modulus = 3**trits
    numerator = (pow(2, exponent(j)+7, 81*modulus)-209) % (81*modulus)
    need(numerator % 81 == 0, 'partial entry retains all four divisors')
    return numerator//81


def coeff(word):
    u, beta, d = 1, 0, 1
    for letter in word:
        if letter == 'E':
            u, beta = 2*u, 2*beta+d
        elif letter == 'O':
            u, beta, d = 2*u, 2*beta, 3*d
        else:
            raise ValueError('inverse alphabet')
    return u, beta, d


def physical_cycle(start):
    value = start
    values, letters = [], []
    while not values or value != start:
        need(value not in values and len(values) < 100, 'complete negative cycle')
        values.append(value)
        if value % 2:
            letters.append('O')
            value = (3*value+1)//2
        else:
            letters.append('E')
            value //= 2
    return values, ''.join(letters)


def check_finite_word(j, word):
    p = word.count('O')
    modulus = 3**(p+2)
    value = boundary_residue(j, p+2)
    for index, letter in enumerate(word, 1):
        if letter == 'O':
            if value % 3:
                return {'native': False, 'first_failed_letter': index}
            value = (2*value//3) % (modulus//3)
            modulus //= 3
        else:
            need(letter == 'E', 'inverse alphabet')
            value = (2*value-1) % modulus
    u, beta, d = coeff(word)
    L = d*2**36-4*D*u
    K = d*(D-C0)+D*(4*u+beta)
    need(exponent(j) > abs(K).bit_length()+2, 'full original price dominance')
    sign = (L > 0)-(L < 0) if L else (K > 0)-(K < 0)
    return {'native': True, 'mod9': value % 9, 'p': p,
            'e': word.count('E'), 'L': L, 'K': K, 'price_sign': sign}
