"""Exact reconstruction helpers. Outputs are disposable; main.py checks assets."""
import json
import math
import sys
import time
from pathlib import Path
from flint import ctx, fmpz_mat, fmpz_poly, fmpq_poly, nmod_mat
from algebra import coefficient_matrix, homogeneous_evaluate, integer_matrix, phi_table, require, residuals
from polynomial_basis import word, row_reduce
from coefficient_kernel import reduced_kernel
ctx.threads = 1
OUTPUT = Path(__file__).resolve().parents[1] / 'output'
def progress(**kwargs):
    print(json.dumps(kwargs), file=sys.stderr, flush=True)
from common import determinant
def run(n, name):
    start = time.monotonic()
    w = word(name, n)
    A = integer_matrix(w, n)
    A = fmpz_mat([[int(c) // math.gcd(*(int(x) for x in row)) for c in row] for row in A.tolist()])
    progress(stage='integer_matrix', n=n, name=name, maxbits=max((abs(int(c)).bit_length() for c in A.entries())))
    L, U = A.transpose().lll(transform=True)
    require(U * A.transpose() == L, 'Exact reconstruction: U * A.transpose() == L')
    require(abs(int(U.det())) == 1, 'Exact reconstruction: abs(int(U.det())) == 1')
    K = fmpz_mat([[int(U[i, j]) for j in range(U.ncols())] for i in range(L.nrows()) if not any((L[i, j] for j in range(L.ncols())))])
    require(K.nrows() == n + 1, 'Exact reconstruction: K.nrows() == n + 1')
    require(A * K.transpose() == fmpz_mat(n, n + 1), 'Exact reconstruction: A * K.transpose() == fmpz_mat(n, n + 1)')
    progress(stage='integer_kernel', n=n, name=name, seconds=time.monotonic() - start)
    B, U2 = K.lll(transform=True)
    require(U2 * K == B and abs(int(U2.det())) == 1, 'Exact reconstruction: U2 * K == B and abs(int(U2.det())) == 1')
    require(B.rank() == n + 1 and A * B.transpose() == fmpz_mat(n, n + 1), 'Exact reconstruction: B.rank() == n + 1 and A * B.transpose() == fmpz_mat(n, n + 1)')
    norm = max((abs(int(x)) for x in B.entries()))
    E, V = (68 * n * n + 46 * n, 120 * n * n + 75 * n + 7)
    margin = V - (5 * norm * 3 ** E).bit_length()
    require(5 * norm * 3 ** E * 2 ** max(margin, 0) < 2 ** V if margin >= 0 else True, 'Exact reconstruction: 5 * norm * 3 ** E * 2 ** max(margin, 0) < 2 ** V if margin >= 0 else True')
    rowbits = [max((abs(int(x)).bit_length() for x in row)) for row in B.tolist()]
    gram = int((B * B.transpose()).det())
    summary = dict(n=n, name=name, word=w, rank=B.nrows(), maxbits=norm.bit_length(), rowbits=rowbits, margin=margin, gram_bits=gram.bit_length(), seconds=time.monotonic() - start)
    path = OUTPUT / f'integer_{n}_{name}.json'
    path.write_text(json.dumps(dict(summary=summary, gram_squared=str(gram), rows=[[int(x) for x in row] for row in B.tolist()])))
    return summary
