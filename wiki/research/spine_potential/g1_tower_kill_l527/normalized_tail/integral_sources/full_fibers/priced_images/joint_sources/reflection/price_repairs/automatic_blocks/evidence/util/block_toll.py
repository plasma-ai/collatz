"""Exact two-state block recurrence and its first extra factors."""

from .checks import require
import json
from sympy import Poly, symbols, expand
from flint import fmpz_mat

Q, z = symbols('Q z')


def B(L, t):
    b = 0
    for j in range(L):
        d = 6 + j + (j.bit_count() & 1 ^ t)
        b = expand(Q**d * z * b + 2 ** (j + 1))
    return b


def bank_determinant_mod(n, L, modulus):
    q = 3 * pow(2, -1, modulus) % modulus
    w = [modulus - 1]
    for j in range((L + 1) * (n - 1)):
        d = 6 + j + (j.bit_count() & 1)
        w.append((pow(q, d, modulus) * w[-1] - pow(2, j + 1, modulus)) % modulus)
    return (
        int(fmpz_mat([[w[a + L * b] for b in range(n)] for a in range(n)]).det())
        % modulus
    )


def run_checks():
    cache = {(L, t): B(L, t) for L in (2, 4, 8, 16) for t in (0, 1)}
    for h in (2, 4, 8):
        C = h * h // 2 + 6 * h
        for t in (0, 1):
            rhs = Q ** (h * h + C) * z**h * cache[h, t] + 2**h * cache[h, 1 - t].subs(
                z, Q**h * z
            )
            require(
                expand(cache[2 * h, t] - rhs) == 0, 'expand(cache[2 * h, t] - rhs) == 0'
            )
        print(json.dumps(dict(h=h, recurrence=True)), flush=True)
    minus4 = 2 * Q**9 * (Q - 1) * z * (Q**16 * z**2 - 4)
    minus8 = (
        2
        * Q**13
        * (Q - 1)
        * z
        * (Q**20 * z**2 + 4)
        * (Q**40 * z**4 - 4 * (Q**4 + 1) * Q**20 * z**2 + 16)
    )
    require(
        expand(cache[4, 0] - cache[4, 1] - minus4) == 0,
        'expand(cache[4, 0] - cache[4, 1] - minus4) == 0',
    )
    require(
        expand(cache[8, 0] - cache[8, 1] - minus8) == 0,
        'expand(cache[8, 0] - cache[8, 1] - minus8) == 0',
    )
    print(json.dumps(dict(minus4=str(minus4), minus8=str(minus8))), flush=True)
    for n, L, modulus, factor in [
        (4, 4, 3**16 - 2**18, 'Q^16-4'),
        (8, 8, 3**20 + 2**22, 'Q^20+4'),
    ]:
        residue = bank_determinant_mod(n, L, modulus)
        require(residue, 'residue')
        print(
            json.dumps(
                dict(
                    n=n,
                    L=L,
                    local_factor_at_z1=factor,
                    modulus=modulus,
                    full_X0_determinant_residue=residue,
                )
            ),
            flush=True,
        )
