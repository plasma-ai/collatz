"""Integer and rational arithmetic shared by the original-source checks."""

from fractions import Fraction as F


def require(ok, message):
    if not ok:
        raise ValueError(message)


def T(x, q=3, c=1):
    return (q * x + c) // 2 if x % 2 else x // 2


def trace(n, length, q=3, c=1):
    states, word = [n], ''
    for _ in range(length):
        word += str(n % 2)
        n = T(n, q, c)
        states.append(n)
    return n, word, states


def v2(n):
    require(n != 0, 'v2(0) is not finite')
    return (n & -n).bit_length() - 1


def order(n):
    d = v2(n + 1)
    return ((n + 1) >> d, d)


def psi(n):
    require(n > 0, 'smooth core requires a positive integer')
    w, a = order(n)
    while w % 3 == 0:
        w //= 3
        a += 1
    return w, a


def carry(word):
    s = c = 0
    for t, bit in enumerate(word):
        require(bit in '01', 'nonbinary word')
        if bit == '1':
            c = 3 * c + 2**t
            s += 1
    return s, c


def lift(word):
    word = ''.join(map(str, word))
    s, c = carry(word)
    modulus = 2 ** len(word)
    n = (-c * pow(3**s, -1, modulus)) % modulus + modulus
    while n % 3 == 2:
        n += modulus
    require(trace(n, len(word))[1] == word, 'ordinary lift parity')
    return n


def normalization():
    for y in range(1, 4001):
        w, depth = psi(y)
        _, a = order(y)
        b = depth - a
        z = 2**depth * w - 1
        end, word, _ = trace(z, b)
        require(z > 0 and order(z) == (w, depth), 'ordinary normalizer')
        require(end == y and word == '1' * b, 'literal normalization word')
        require(psi(y) <= order(y), 'order comparison')
    # The signed control keeps its cycle; no convergence is inferred.
    require(trace(5, 3, 3, -1)[:2] == (5, '110'), 'signed cycle control')
    require(F(2048 * 17 + 2363, 2187) == 17, 'signed inverse fixes its cycle')
