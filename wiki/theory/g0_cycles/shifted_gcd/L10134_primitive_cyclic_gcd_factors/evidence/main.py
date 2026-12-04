"""Primitive cyclic factorization and single-defect controls for L10134.

Checks two-run parameters 1,2,5,11,31; schedule pairs (3,5),(5,7),(11,13),(31,33), with four single toggles each; denominator-5,13,47 controls; and actual common-coast transport for (3,5),(5,7). Complete physical rows, rational closure, minimum, primitivity and shifted gcd are checked on the unperturbed literal words; the toggle tests check exact numerator differences and gcd removal.
Exact integer/rational arithmetic; floating logarithms are descriptive only.
Default and --quick have identical finite coverage. No output files are written."""
from tools import Checker, evidence_parser
evidence_parser('Primitive cyclic factorization and single-defect controls for L10134.').parse_args()
CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)
from fractions import Fraction
from math import gcd, lcm, log2
import json
P = (3, 1, 1)
Q = (1, 3, 1)
A, B = (3 ** 6, 2 ** 10)

def primitive(word):
    return all((len(word) % d or word != word[:d] * (len(word) // d) for d in range(1, len(word))))

def closing(word, H=2):
    n, literal, a, b = (0, 0, 1, 1)
    M = 2 ** H - 1
    for e in word:
        t, rem = divmod(2 ** (e - 1) - 1, M)
        require(rem == 0, 'rem == 0')
        n = 3 * n + b * t
        literal = 3 * literal + b
        a *= 3
        b *= 2 ** e
    D = b - a
    require(D > 0, 'D > 0')
    require(2 * M * n == literal + D, '2 * M * n == literal + D')
    return (D, n, literal)

def physical_check(word, D, n, literal, H=2):
    v0 = Fraction(n, D)
    v = v0
    x = Fraction(literal, D)
    q = x.denominator
    shifted_gcd = 0
    minimum = x
    for e in word:
        require(x.denominator == q, 'x.denominator == q')
        require(x.numerator % 2 == q % 2 == 1, 'x.numerator % 2 == q % 2 == 1')
        require(x == 2 * (2 ** H - 1) * v - 1, 'x == 2 * (2 ** H - 1) * v - 1')
        shifted_gcd = gcd(shifted_gcd, x.numerator + q)
        minimum = min(minimum, x)
        x = (3 * x + 1) / 2 ** e
        v = (3 * v + (2 ** (e - 1) - 1) // (2 ** H - 1)) / 2 ** e
    require(v == v0 and x == Fraction(literal, D), 'v == v0 and x == Fraction(literal, D)')
    return (minimum, shifted_gcd, q)

def two_run(r):
    word = P * r + Q * r
    D, n, literal = closing(word)
    a, b = (27 ** r, 32 ** r)
    require(D == b * b - a * a, 'D == b * b - a * a')
    require(n == (b - a) // 5 * (9 * a + 6 * b), 'n == (b - a) // 5 * (9 * a + 6 * b)')
    require(gcd(D, n) == b - a, 'gcd(D, n) == b - a')
    require(D // gcd(D, n) == b + a, 'D // gcd(D, n) == b + a')
    require(primitive(word), 'primitive(word)')
    minimum, G, q = physical_check(word, D, n, literal)
    require(minimum >= Fraction(49, 20) and G == 6 and (q == a + b), 'minimum >= Fraction(49, 20) and G == 6 and (q == a + b)')
    return {'r': r, 'D_bits': D.bit_length(), 'g_bits': gcd(D, n).bit_length(), 'd': q, 'minimum': str(minimum)}

def periodic_sum(p, q):
    require(p >= 3 and q > p and (p % 2 == q % 2 == 1) and (gcd(p, q) == 1), 'p >= 3 and q > p and (p % 2 == q % 2 == 1) and (gcd(p, q) == 1)')
    m = p * q
    coefficients = [354 + 81 * (j % p == 0) + 96 * (j % q == 0) for j in range(m)]
    word = tuple((e for j in range(m) for triple in (P if j % p == 0 else Q, P if j % q == 0 else Q) for e in triple))
    D, n, literal = closing(word)
    require(D == B ** m - A ** m, 'D == B ** m - A ** m')
    a, b, block_n = (1, 1, 0)
    for c in coefficients:
        block_n = A * block_n + c * b
        a *= A
        b *= B
    require(n == block_n, 'n == block_n')
    Dp, Dq = (B ** p - A ** p, B ** q - A ** q)
    L = lcm(Dp, Dq)
    require(gcd(Dp, Dq) == B - A, 'gcd(Dp, Dq) == B - A')
    require(L == Dp * Dq // (B - A), 'L == Dp * Dq // (B - A)')
    require(D % L == 0, 'D % L == 0')
    F = D // L
    require(n % F == 0, 'n % F == 0')
    g = gcd(D, n)
    require(g % F == 0, 'g % F == 0')
    require(primitive(word), 'primitive(word)')
    minimum, G, den = physical_check(word, D, n, literal)
    require(minimum >= Fraction(49, 20) and G == 6, 'minimum >= Fraction(49, 20) and G == 6')
    require(den == D // g and den <= L and (den > 3), 'den == D // g and den <= L and (den > 3)')
    nv = Fraction(354, B - A) + Fraction(81 * A ** (p - 1), Dp) + Fraction(96 * A ** (q - 1), Dq)
    require(nv == Fraction(n, D), 'nv == Fraction(n, D)')
    toggles = []
    for j in (0, 1, m // 2, m - 1):
        delta = -81 if j % p == 0 else 81
        n1 = n + delta * A ** (m - 1 - j) * B ** j
        require(gcd(F, n1) == 1, 'gcd(F, n1) == 1')
        require(gcd(D, n1) == gcd(L, n1), 'gcd(D, n1) == gcd(L, n1)')
        require(D // gcd(D, n1) >= F > 3, 'D // gcd(D, n1) >= F > 3')
        toggles.append({'j': j, 'g_bits': gcd(D, n1).bit_length()})
    return {'p': p, 'q': q, 'literal_period': len(word), 's': 2 * m, 'D_bits': D.bit_length(), 'g_bits': g.bit_length(), 'F_bits': F.bit_length(), 'd_bits': den.bit_length(), 'L_bits': L.bit_length(), 'g_log_ratio': log2(g) / log2(D), 'F_log_ratio': log2(F) / log2(D), 'min_greater_than_49_over_20': minimum >= Fraction(49, 20), 'toggles': toggles}

def controls():
    rows = []
    for word, H in [((1, 1, 3), 2), ((1, 1, 1, 1, 4), 3), ((1, 1, 1, 4), 3)]:
        D, n, literal = closing(word, H)
        minimum, G, q = physical_check(word, D, n, literal, H)
        rows.append({'word': word, 'H': H, 'D': D, 'N': n, 'd': D // gcd(D, n), 'min': str(minimum), 'G': G, 'q': q})
    return rows

def common_coast(p, q):
    """Transport the same obstruction to the focused return map's actual data."""
    a, b = (3 ** 266, 2 ** 422)
    constant = 1551848006402113504948370330097145984603738386486617026684794267558205
    a2, b2 = (3 * a * a, 2 * b * b)
    u, v = (a2 * a2, b2 * b2)
    ab, ba = (b * (3 * a + 2 * b), 2 * b * (a + b))
    require(ab - ba == a * b, 'ab - ba == a * b')
    m = p * q
    bits = tuple((bit for j in range(m) for block in ((0, 1) if j % p == 0 else (1, 0), (0, 1) if j % q == 0 else (1, 0)) for bit in block))
    require(primitive(bits), 'primitive(bits)')
    numerator, denominator, S = (1, 1, 0)
    for bit in bits:
        mult, div = (a, b) if bit == 0 else (3 * a, 2 * b)
        S = mult * S + div * denominator
        numerator *= mult
        denominator *= div
    D = denominator - numerator
    require(D == v ** m - u ** m > 0, 'D == v ** m - u ** m > 0')
    L = lcm(v ** p - u ** p, v ** q - u ** q)
    F = D // L
    require(D % L == S % F == 0, 'D % L == S % F == 0')
    g = gcd(D, S)
    require(g % F == 0, 'g % F == 0')
    Z = Fraction(constant * S, D)
    Z0 = Z
    for bit in bits:
        reduced_numerator = Z.numerator
        valuation = (reduced_numerator & -reduced_numerator).bit_length() - 1
        require(valuation == 422 + bit, 'valuation == 422 + bit')
        require(0 < Z < 67 * constant < 2 ** 422, '0 < Z < 67 * constant < 2 ** 422')
        Z = Fraction(a * (3 if bit else 1), b * (2 if bit else 1)) * Z + constant
    require(Z == Z0, 'Z == Z0')
    delta = -(a2 * (ab - ba)) * u ** (m - 1)
    require(gcd(F, S + delta) == 1, 'gcd(F, S + delta) == 1')
    return {'p': p, 'q': q, 'return_period': len(bits), 'D_bits': D.bit_length(), 'g_bits': g.bit_length(), 'F_bits': F.bit_length(), 'g_log_ratio': log2(g) / log2(D), 'all_phases_below_ordinary_floor': True}
if __name__ == '__main__':
    result = {'controls': controls(), 'two_run': [two_run(r) for r in (1, 2, 5, 11, 31)], 'periodic_sum': [periodic_sum(p, q) for p, q in ((3, 5), (5, 7), (11, 13), (31, 33))], 'focused_transport': [common_coast(p, q) for p, q in ((3, 5), (5, 7))]}
raise SystemExit(CHECKER.finish())
