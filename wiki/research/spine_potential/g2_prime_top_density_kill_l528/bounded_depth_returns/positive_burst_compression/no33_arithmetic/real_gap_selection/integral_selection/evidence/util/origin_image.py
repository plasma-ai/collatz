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
def run(n, name, degree):
    start = time.monotonic()
    w = word(name, n)
    A = coefficient_matrix(w, n, degree)
    progress(stage='start_integral_image', n=n, name=name, D=degree, rows=A.nrows(), cols=A.ncols())
    rows, info = reduced_kernel(A, backend='lll')
    B = fmpz_mat(rows).lll()
    require(A * B.transpose() == fmpz_mat(A.nrows(), B.nrows()), 'Exact reconstruction: A * B.transpose() == fmpz_mat(A.nrows(), B.nrows())')
    phi = phi_table(w, n)
    b = max((h for h, value in phi.items() if value == 0))
    piv = set(range(1 - b, n - b + 1))
    free = [k for k in range(2 * n + 1) if k not in piv]
    constants = [[int(B[i, k * (degree + 1)]) for k in free] for i in range(B.nrows())]
    HNF = fmpz_mat(constants).hnf()
    image_basis = [[int(x) for x in r] for r in HNF.tolist() if any(r)]
    rank = len(image_basis)
    index = abs(int(fmpz_mat(image_basis).det())) if rank == n + 1 else None
    candidates = []
    for r in B.tolist():
        fs = [fmpz_poly(r[k * (degree + 1):(k + 1) * (degree + 1)]) for k in range(2 * n + 1)]
        H = max((abs(int(c)) for f in fs for c in f))
        d = max((f.degree() for f in fs))
        candidates.append((H, d, fs))
    candidates.sort(key=lambda r: (r[0], r[1]))
    chosen, values = ([], [])
    for H, d, fs in candidates:
        v = [int(f[0]) % 2 for f in fs]
        if nmod_mat(values + [v], 2).rank() > len(values):
            chosen.append((H, d, fs))
            values.append(v)
    evs = [homogeneous_evaluate(fs) for H, d, fs in chosen]
    for H, d, fs in chosen:
        require(not any(residuals(fs, w, n)), 'Exact reconstruction: not any(residuals(fs, w, n))')
    maxH = max((x[0] for x in chosen), default=0)
    norm = max((abs(a) for row in evs for a in row), default=1)
    E, V = (68 * n * n + 46 * n, 120 * n * n + 75 * n + 7)
    margin = V - (5 * norm * 3 ** E).bit_length()
    gram = int((B * B.transpose()).det()) if n <= 6 else None
    summary = dict(n=n, name=name, word=w, D=degree, kernel_rank=B.nrows(), image_rank=rank, image_mod2_rank=nmod_mat(constants, 2).rank(), image_index=index, B2_rank=len(chosen), maxH=maxH, maxbits=maxH.bit_length(), margin=margin, gram_squared=gram, seconds=time.monotonic() - start, **info)
    out = dict(summary=summary, image_basis=image_basis, polynomials=[[[int(c) for c in f] for f in row[2]] for row in chosen])
    path = OUTPUT / f"image_{n}_{name.replace(':', '_')}_{degree}.json"
    path.write_text(json.dumps(out))
    return summary
