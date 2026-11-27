"""Pull actual finite binary guards back to the unchanged L5511 originals."""
import json
from pathlib import Path
from util.steering_core import RETURN_WORD, retained_profile, profile_step, ZERO, word_map, residue, ti
N0 = 181549864782
DN = 188286357654
A0 = 2 * N0 // 3 + 2
DA = 2 * DN // 3

def original_class(x_residue, bits):
    a, c, h = word_map(map(int, RETURN_WORD))
    M = len(RETURN_WORD) + bits
    mod = 1 << M
    target = (10 + (h * x_residue - c) * pow(a, -1, mod)) % mod
    cur = pow(3, A0, mod)
    g = pow(3, DA, mod)
    if not (cur - target) % 16 == 0:
        raise ArithmeticError('(cur - target) % 16 == 0')
    j = 0
    for i in range(M - 4):
        if cur - target >> i + 4 & 1:
            j += 1 << i
            cur = cur * g % mod
        g = g * g % mod
    if not cur == target:
        raise ArithmeticError('cur == target')
    N = N0 + DN * j
    A = A0 + DA * j
    if not A == 2 * N // 3 + 2:
        raise ArithmeticError('A == 2 * N // 3 + 2')
    if not pow(3, A, mod) == target:
        raise ArithmeticError('pow(3, A, mod) == target')
    return dict(j=j, j_modulus=1 << M - 4, N_bits=N.bit_length(), A_bits=A.bit_length(), head_bits=M)
