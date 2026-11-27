"""Deterministic full parity words, source sums and exact bank residues."""
from fractions import Fraction as F
from common import k, check

def actual(seed, steps, a, eta):
    x, word = seed, []
    for _ in range(steps):
        b = x % 2
        word.append(b)
        x = (a * x + eta) // 2 if b else x // 2
    return word


def suffix(last=14):
    return [bit for d in range(2, last + 1) for _ in range(8)
            for bit in ([1] * d + [0])]


def bank(word, e, a, eta):
    check(0 <= e <= len(word), 'the bank computation has its full parity prefix')
    carry, A = 0, 1
    for t, bit in enumerate(word[:e]):
        if bit:
            carry = a * carry + eta * 2 ** t
            A *= a
    mod = 2 ** e
    return ((a - 2) * (-carry) * pow(A, -1, mod) + eta) % mod


def source(word, a, eta, n):
    """Partial sums S_0..S_n of f_m=eta 2^J_(m-1)(2^e_m-1) at q=2/a."""
    runs, i = [], 0
    e0 = 0
    while i < len(word) and word[i] == 0:
        e0 += 1
        i += 1
    evens = [e0]
    while i < len(word):
        check(word[i] == 1, 'odd ordinal starts with an odd letter')
        i += 1
        c = 0
        while i < len(word) and word[i] == 0:
            c += 1
            i += 1
        evens.append(c)
    check(len(evens) > n + 1, "source cutoff inside the word")
    S, J, out = F(0), 0, []
    for m in range(n + 1):
        Jprev = J
        f = eta * 2 ** Jprev * (2 ** evens[m] - 1)
        J += evens[m]
        S += f * F(2, a) ** m
        out.append(S)
    return out


def v2(z):
    if z == 0:
        return None
    k = 0
    while z % 2 == 0:
        z //= 2
        k += 1
    return k



def p9(length):
    word = []
    d = 2
    while len(word) < length:
        word += ([1] * d + [0]) * 8
        d += 1
    return word


def bounded(length, mode):
    word = []
    i = 0
    state = 11
    while len(word) < length:
        state = (1664525 * state + 1013904223) % 2**32
        bit = i.bit_count() % 2 if mode == 'thue' else state >> 31
        word += [1] * (2 + bit) + [0]
        i += 1
    return word


def active(basis, form, Y):
    red, _ = k.c.Q.gauss(basis, form)
    w = red[0] if Y * red[0][0] + red[0][1] else red[1]
    check(Y*w[0]+w[1] != 0, 'active exact Gaussian minimum')
    return w, red
