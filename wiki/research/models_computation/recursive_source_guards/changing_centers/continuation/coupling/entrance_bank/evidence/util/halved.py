"""Exact finite entrance traces for the stated binary divisions."""
from fractions import Fraction as F
from .bank import need
N0 = 181549864782
CYCLES = [[-1], [-5,-7,-10], [-17,-25,-37,-55,-82,-41,-61,-91,-136,-68,-34], [0], [1,2]]


def native(x):
    return (3 * x + 1) / 2 if x.numerator % 2 else x / 2

def factors(a):
    q = a
    exps = []
    for p in (2, 3):
        e = 0
        while q.numerator % p == 0:
            q /= p
            e += 1
        while q.denominator % p == 0:
            q *= p
            e -= 1
        exps.append(e)
    need('q == 1', q == 1)
    return exps

def germ(s):
    a = F(2 ** (36 - s), 3 ** 23)
    b = F(17 * 2 ** (30 - s), 3 ** 23) - 5
    word = ''
    while b not in sum(CYCLES, []):
        need('len(word) < 10000 and b.denominator % 2', len(word) < 10000 and b.denominator % 2)
        bit = b.numerator % 2
        word += str(bit)
        a = a * F(3 if bit else 1, 2)
        b = native(b)
    cyc = next((c for c in CYCLES if b in c))
    delta, h = factors(a)
    M = N0 + delta
    phase = cyc.index(b)
    rotated = cyc[phase:] + cyc[:phase]
    q = sum((x % 2 for x in rotated))
    L = len(rotated)
    cycles, rem = divmod(M, L)
    B = h + q * cycles + sum((x % 2 for x in rotated[:rem]))
    final = rotated[rem]
    result = dict(s=s, prefix=word, prefix_length=len(word), a=str(a), germ=int(b), cycle=cyc, delta=delta, ternary_power=h, terminal_c=-final, terminal_B_at_j0=B, terminal_clock_minus_N=len(word) + delta)
    if L == 3:
        A0 = 2 * N0 // 3 + 2
        result['d'] = B - A0
    return result
