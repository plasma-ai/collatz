"""Exact shortcut words, ordinary integer lifts, and balanced filters."""
import itertools
from fractions import Fraction as F
P, Q = (243, 128)
INV = pow(P, -1, Q)
FILTER = (-1, 0, -1, 0, 1, 1, 1, 1, -1)

def carry(w):
    c = 0
    for i, b in enumerate(w):
        c = 3 * c + (1 << i) if b else c
    return c

def residue(w):
    return -carry(w) * pow(3 ** sum(w), -1, 1 << len(w)) % (1 << len(w))

def carries(n, a):
    out = {}
    for places in itertools.combinations(range(n), a):
        w = tuple((int(i in places) for i in range(n)))
        out[carry(w)] = w
    return out

def bits(w):
    return ''.join(map(str, w))

def T(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2

def word_of(rho, b=7):
    bits, x = ([], rho)
    for _ in range(b):
        bits.append(x & 1)
        x = T(x)
    A = sum(bits)
    c = 2 ** b * x - 3 ** A * rho
    y = rho + 2 ** b
    for _ in range(b):
        y = T(y)
    if not 2 ** b * y == 3 ** A * (rho + 2 ** b) + c:
        raise RuntimeError('2 ** b * y == 3 ** A * (rho + 2 ** b) + c')
    return (tuple(bits), A, c)

def step(E, kappa):
    """Offset automaton: returns (E', bits, A', c') ; E' None if A' != 5."""
    rho = (-INV * kappa - E) % Q
    bits, A, c = TABLE[rho]
    if A != 5:
        return (None, bits, A, c)
    num = kappa + P * E - c
    if not num % Q == 0:
        raise RuntimeError('num % Q == 0')
    return (num // Q, bits, A, c)

def literal_x_chain(bits):
    """Least positive lift of a paired input word; returns the exact x-chain."""
    deposit = 0
    for i, bit in enumerate(bits):
        deposit = P * deposit + Q ** i * (-9 + bit)
    modulus = Q ** len(bits)
    v0 = -deposit * pow(P ** len(bits), -1, modulus) % modulus or modulus
    vs = [v0]
    for bit in bits:
        num = P * vs[-1] - 9 + bit
        if not (num % Q == 0 and num > 0):
            raise RuntimeError('num % Q == 0 and num > 0')
        vs.append(num // Q)
    xs = [36 * v - 5 for v in vs]
    x = xs[0]
    for t, bit in enumerate(bits):
        for depth in (3, 2) if bit == 0 else (2, 3):
            for _ in range(depth):
                if not x & 1:
                    raise RuntimeError('x & 1')
                x = T(x)
            if not x % 2 == 0:
                raise RuntimeError('x % 2 == 0')
            x = T(x)
        if not x == xs[t + 1]:
            raise RuntimeError('x == xs[t + 1]')
    return xs

def filt(coeffs, seq):
    D = len(coeffs) - 1
    return [sum((c * s for c, s in zip(coeffs, seq[t:t + D + 1]))) for t in range(len(seq) - D)]

def coeffs(D, N):
    n, K, psi = (D - 1, N, [])
    for i in range(n):
        a = K * pow(Q ** (n - i), -1, P) % P
        if a > 121:
            a -= P
        psi.append(a)
        K = (K - a * Q ** (n - i)) // P
    psi.append(K)
    co = [-psi[0]] + [psi[i - 1] - psi[i] for i in range(1, D)] + [psi[-1]]
    if not sum(co) == 0:
        raise RuntimeError('sum(co) == 0')
    if not sum((a * P ** i * Q ** (D - i) for i, a in enumerate(co))) == 115 * N:
        raise RuntimeError('sum((a * P ** i * Q ** (D - i) for i, a in enumerate(co))) == 115 * N')
    if not max(map(abs, psi)) <= 135:
        raise RuntimeError('max(map(abs, psi)) <= 135')
    if not max(map(abs, co)) <= 270:
        raise RuntimeError('max(map(abs, co)) <= 270')
    return co

def rounded_n(rho, D):
    value = rho * Q ** D / 115
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)
TABLE = {rho: word_of(rho) for rho in range(Q)}

def moving_coeffs(D):
    return coeffs(D, 1)
