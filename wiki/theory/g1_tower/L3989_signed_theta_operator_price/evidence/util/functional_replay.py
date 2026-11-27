"""Finite exact tests for the two-map theta repair, at the actual rational nome.

Full column rank modulo a prime proves rational independence in the tested
finite monomial/degree box. It is not a special-value theorem.
"""
from proof_checks import require, checker
import importlib.util
import itertools
import json
from pathlib import Path
import flint
import polynomial_tools as pc
P = pc.P
require(flint.fmpz(P).is_prime(), 'flint.fmpz(P).is_prime()')
q = 1024 * pow(6561, -1, P) % P
Q = pow(q, 4, P)

def theta_coeff(nome, point, length, signed=True):
    return [((-1 if n.bit_count() & 1 else 1) if signed else 1) * pow(nome, n * (n - 1) // 2, P) * pow(point, n, P) % P for n in range(length)]

def identities():
    L = 256
    Z = 17
    direct = theta_coeff(Q, Z, L)
    even = theta_coeff(pow(Q, 4, P), Q * Z * Z % P, (L + 1) // 2)
    odd = theta_coeff(pow(Q, 4, P), pow(Q, 3, P) * Z * Z % P, L // 2)
    for n in range(L):
        right = even[n // 2] if n % 2 == 0 else -Z * odd[n // 2]
        require(direct[n] == right % P, 'direct[n] == right % P')
    clean = pc.series(Q, L, False, 0)
    clean_shift = pc.series(Q, L, False, 1)
    require(clean[0] == 1, 'clean[0] == 1')
    require(all((clean[n] == Q * clean_shift[n - 1] % P for n in range(1, L))), 'all((clean[n] == Q * clean_shift[n - 1] % P for n in range(1, L)))')
    require(clean[1] != clean_shift[0], 'clean[1] != clean_shift[0]')
    for b in (2, 4, 8, 16):
        for j in range(b):
            branch = theta_coeff(pow(Q, b * b, P), pow(Q, b * j + b * (b - 1) // 2, P) * pow(Z, b, P) % P, (L + b - 1) // b)
            pre = (-1 if j.bit_count() & 1 else 1) * pow(Q, j * (j - 1) // 2, P) * pow(Z, j, P)
            for n in range((L - j + b - 1) // b):
                require(direct[b * n + j] == pre * branch[n] % P, 'direct[b * n + j] == pre * branch[n] % P')
    return dict(length=L, dyadic_branch_counts=[2, 4, 8, 16], dissection=True, shift_recursion=True, missing_R_detected=True)

def algebraic_box(nvars, D, K):
    monos = [m for d in range(D + 1) for m in itertools.combinations_with_replacement(range(nvars), d)]
    U = len(monos) * (K + 1)
    L = U + 32
    base = [theta_coeff(pow(Q, 4, P), point, L, signed) for signed in (True, False) for point in (Q, pow(Q, 3, P))][:nvars]
    cache = {(): [1] + [0] * (L - 1)}
    cols = []
    for m in monos:
        if m not in cache:
            cache[m] = pc.mul(cache[m[:-1]], base[m[-1]], L)
        for k in range(K + 1):
            cols.append([0] * k + cache[m][:L - k])
    rows = [[col[n] for col in cols] for n in range(L)]
    matrix = flint.nmod_mat(rows, P)
    rank = matrix.rank()
    require(rank == U, 'rank == U')
    return dict(nvars=nvars, total_degree=D, coefficient_degree=K, columns=U, rows=L, rank=rank, nullity=U - rank)
