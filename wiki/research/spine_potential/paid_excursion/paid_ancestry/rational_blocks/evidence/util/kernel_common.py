"""Exact admission and integer-kernel constructors. Explicit guards survive Python optimization."""

def require(condition, message):
    if not condition:
        raise RuntimeError(message)
import random, math
from flint import fmpz_mat, fmpz

def original(p, q, r, tape):
    T = len(tape)
    mod = q ** T
    s = sum((p ** (T - 1 - i) * q ** i * (r + tape[i]) for i in range(T)))
    v0 = -s * pow(p ** T, -1, mod) % mod
    if v0 == 0:
        v0 = mod
    v = v0
    Zs = []
    for i in range(T):
        num = p * v + r + tape[i]
        require(num % q == 0 and 0 <= tape[i] <= 1, 'num % q == 0 and 0 <= tape[i] <= 1')
        Zs.append((p - q) * v + r)
        v = num // q
    Zs.append((p - q) * v + r)
    return (v0, Zs)

def hankel_det(tape, h, off=0):
    return fmpz_mat([[tape[off + i + j] for j in range(h)] for i in range(h)]).det()

def kernel_basis(tape, M, J, p, q):
    W = [p ** j * q ** (J - 1 - j) for j in range(J)]
    N = (p * q) ** J * (J + 1) ** J * 2 ** 20
    rows = []
    for j in range(J):
        row = [0] * J + [N * tape[j + i] for i in range(M)]
        row[j] = W[j]
        rows.append(row)
    B = fmpz_mat(rows).lll()
    out = []
    for k in range(B.nrows()):
        rk = [int(B[k, t]) for t in range(J + M)]
        if any(rk[J:]):
            continue
        c = [rk[j] // W[j] for j in range(J)]
        require(all((rk[j] == c[j] * W[j] for j in range(J))), 'all((rk[j] == c[j] * W[j] for j in range(J)))')
        if any(c):
            out.append(c)
    return out
