"""Check the word-determined original acquisition of L4694.

Reconstruct the binary cylinder P I^6 with no ternary guard, the affine word
identity of the depth-five source, its integrality on every class modulo 81,
original depths and price, the unchanged Q continuation, the n-independence of
inverse integrality below the ternary horizon, and nontransfer of the affine identity to the native controls. Exact
integers and fractions only. No inputs or outputs outside this file; runtime a
few seconds or less. From the repository root:
uv run --no-sync python -O wiki/theory/g2_divergence/L4694_word_determined_original_acquisition/evidence/main.py
"""
from fractions import Fraction as F
from itertools import product
from tools import Checker, evidence_parser

I = '110'
P = '11110110111011011110'
V = '1111101110'
TAIL = '11011011011011110101110011100101101101111010111001'
K, C = 1379997, 696813


def affine(word, p=3, sign=1):
    a, b = F(1), F(0)
    for bit in word:
        a, b = (p*a/2, (p*b+sign)/2) if bit == '1' else (a/2, b/2)
    return a, b


def run(n, length, p=3, sign=1):
    word = ''
    for _ in range(length):
        bit = n % 2
        word += str(bit)
        n = (p*n+sign)//2 if bit else n//2
    return n, word


def depth(n):
    u = n+1
    return (u & -u).bit_length()-1


def price(n):
    d = depth(n)
    return ((n+1) >> d)**9 << d


def cylinder(word):
    a, b = affine(word)
    mod = 1 << len(word)
    return (-int(b*mod)*pow(int(a*mod), -1, mod)) % mod, mod


def inverse(z, word):
    """Integer preimage of z along word, or None when some step is not integral."""
    for bit in reversed(word):
        if bit == '0':
            z = 2*z
        elif (2*z-1) % 3:
            return None
        else:
            z = (2*z-1)//3
    return z


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    c = Checker()
    n0, period = cylinder(P+I*6)
    c.check('binary cylinder without ternary guard',
            period == 1 << 38 and 0 < n0 < period and
            n0 == 239810488431)
    c.check('slope numerator', K == 631*3**7)
    m0, mperiod = (K*n0+C) >> 20, K << 18
    c.check('source progression is integral',
            (K*n0+C) % (1 << 20) == 0 and m0 > 0 and (K*period) >> 20 == mperiod)
    c.check('exact depths persist throughout the cylinder',
            depth(n0) == 4 and depth(m0) == 5 and
            period % (1 << 5) == 0 and mperiod % (1 << 6) == 0)
    c.check('shifted source formula',
            K*(n0+1)+365392 == (m0+1) << 20 and 365392 == C+(1 << 20)-K)
    c.check('strict price at the least member, decreasing in n',
            price(m0) < price(n0) and
            (K*(n0+1)+365392)**9 < ((n0+1) << 20)**9 << 8 and
            10000*(K*(n0+1)+365392)**9 < 463*((n0+1) << 20)**9 << 8)
    av, bv = affine(V)
    ap, bp = affine(P)
    c.check('word lengths and odd counts',
            (len(P), P.count('1'), len(V), V.count('1')) == (20, 15, 10, 8))
    c.check('both coefficients of the endpoint identity',
            av*F(K, 1 << 20) == F(631, 1024)*ap and
            av*F(C, 1 << 20)+bv == F(631, 1024)*(bp+5)-5)
    c.check('input and output progressions preserve all certified bits',
            period % (1 << len(P+I*6)) == 0 and mperiod % (1 << len(V)) == 0)
    classes = set()
    for j in range(81):
        n, m = n0+period*j, m0+mperiod*j
        x, iw = run(n, 20)
        y, ow = run(m, 10)
        classes.add(n % 81)
        c.check(f'actual fixed originals at lift {j}',
                run(n, 38)[1] == P+I*6 and iw == P and ow == V and
                y == F(631, 1024)*(x+5)-5 and depth(n) == 4 and
                depth(m) == 5 and price(m) < price(n) and
                inverse(y, V) == m)
    c.check('every class modulo 81 is covered', len(classes) == 81)
    qword = P+(I*8+'0')*2+I*6
    qr, qm = cylinder(qword)
    for j in (0, 1, 3, 7):
        n = qr+qm*j
        m = (K*n+C) >> 20
        x, iw = run(n, 70)
        y, ow = run(m, 60)
        c.check(f'unchanged original through Q at lift {j}',
                iw == qword[:70] and ow == V+TAIL and
                y == F(1893, 1024)*(x+5)-13 and price(m) < price(n))
    patterns = {}
    for j in (0, 1, 2, 5, 13):
        n = n0+period*j
        x = run(n, 20)[0]
        y = 631*(x+5)//1024-5
        pat = tuple(inverse(y, ''.join(w)) is not None
                    for length in range(1, 13)
                    for w in product('01', repeat=length))
        patterns[j] = pat
    c.check('inverse integrality below the horizon is independent of n',
            len(set(patterns.values())) == 1 and sum(patterns[0]) > 0)
    for p, sign in ((3, -1), (5, 1)):
        av, bv = affine(V, p, sign)
        ap, bp = affine(P, p, sign)
        c.check(f'acquisition identity does not transfer to {p},{sign}',
                (av*F(K, 1 << 20), av*F(C, 1 << 20)+bv) !=
                (F(631, 1024)*ap, F(631, 1024)*(bp+5)-5))
    return c.finish()


if __name__ == '__main__':
    raise SystemExit(main())
