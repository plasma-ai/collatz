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
from common import determinant, val
def staircase(n, name, savedir):
    sys.path.insert(0, str(Path(__file__).parent))
    from stair import stair
    w = word(name, n)
    T, raw = stair(n, [0] + w)
    zrows = [entry[0] for entry in raw if entry is not None]
    require(len(zrows) == n + 1, 'Exact reconstruction: len(zrows) == n + 1')
    rrows = [[fmpq_poly(f) for f in row] for row in zrows]
    start = time.monotonic()
    before = sorted((max((f.degree() for f in row)) for row in zrows))
    ops = row_reduce(rrows)
    progress(stage='staircase_reduced', n=n, name=name, ops=ops, sec=time.monotonic() - start)
    after = sorted((max((f.degree() for f in row)) for row in rrows))
    out = []
    for row in rrows:
        den = math.lcm(*(int(f.denom()) for f in row))
        zr = [fmpz_poly((den * f).numer()) for f in row]
        content = math.gcd(*(int(c) for f in zr for c in f))
        zr = [f // content for f in zr]
        require(not any(residuals(zr, w, n)), 'Exact reconstruction: not any(residuals(zr, w, n))')
        out.append(zr)
    H = max((abs(int(c)) for row in out for f in row for c in f))
    rs = [homogeneous_evaluate(row) for row in out]
    height = max((abs(x) for row in rs for x in row))
    E, V = (68 * n * n + 46 * n, 120 * n * n + 75 * n + 7)
    margin = V - (5 * height * 3 ** E).bit_length()
    result = dict(n=n, name=name, word=w, before=before, after=after, ops=ops, coefficient_bits=H.bit_length(), margin=margin, sec=time.monotonic() - start)
    (savedir / f'stair_{n}_{name}.json').write_text(json.dumps(dict(summary=result, polynomials=[[[int(c) for c in f] for f in row] for row in out])))
    return result

def staircase_origin(n, name):
    sys.path.insert(0, str(Path(__file__).parent))
    from stair import stair
    w = word(name, n)
    _, raw = stair(n, [0] + w)
    rows = [entry[0] for entry in raw]
    phi = phi_table(w, n)
    b = max((h for h, e in phi.items() if e == 0))
    J = range(1 - b, n - b + 1)
    free = [k for k in range(2 * n + 1) if k not in J]
    f = determinant([[row[k] for k in free] for row in rows])
    lo = next((i for i, c in enumerate(f) if c))
    rank = fmpz_mat([[int(g[0]) for g in row] for row in rows]).rank()
    require(rank == n + 1 and lo == 0, 'Exact reconstruction: rank == n + 1 and lo == 0')
    return dict(n=n, name=name, origin_rank=rank, index_Y_order=lo, low_coefficient=int(f[lo]))

def local_reduce(n, name, savedir, prime=3):
    """Weak leading-term reduction using only coefficients in Z_(prime)."""
    sys.path.insert(0, str(Path(__file__).parent))
    from stair import stair
    w = word(name, n)
    _, raw = stair(n, [0] + w)
    rows = [[fmpq_poly(f) for f in entry[0]] for entry in raw]
    before = sorted((max((f.degree() for f in row)) for row in rows))
    start = time.monotonic()
    ops = 0

    def pv(c):
        return val(c.numerator, prime) - val(c.denominator, prime)
    while True:
        leading = []
        for i, row in enumerate(rows):
            d = max((f.degree() for f in row))
            p = max((k for k, f in enumerate(row) if f.degree() == d))
            c = row[p][d]
            leading.append((i, d, p, c))
        move = None
        collisions = 0
        for i, di, pi, ci in leading:
            for j, dj, pj, cj in leading:
                if i == j or pi != pj or di < dj or (di == dj and i < j):
                    continue
                collisions += 1
                if pv(ci) >= pv(cj):
                    move = (i, j, di - dj, ci / cj)
                    break
            if move:
                break
        if move is None:
            break
        i, j, degree, ratio = move
        f = fmpq_poly([0] * degree + [ratio])
        rows[i] = [a - f * b for a, b in zip(rows[i], rows[j])]
        ops += 1
        require(ops < 100000, 'Exact reconstruction: ops < 100000')
    integral = []
    maxdenbits = 0
    for row in rows:
        den = math.lcm(*(int(f.denom()) for f in row))
        require(den % prime != 0, 'Exact reconstruction: den % prime != 0')
        maxdenbits = max(maxdenbits, den.bit_length())
        zr = [fmpz_poly((den * f).numer()) for f in row]
        content = math.gcd(*(int(c) for f in zr for c in f))
        zr = [f // content for f in zr]
        require(not any(residuals(zr, w, n)), 'Exact reconstruction: not any(residuals(zr, w, n))')
        integral.append(zr)
    evals = [homogeneous_evaluate(row) for row in integral]
    H = max((abs(x) for row in evals for x in row))
    E, V = (68 * n * n + 46 * n, 120 * n * n + 75 * n + 7)
    result = dict(n=n, name=name, prime=prime, before=before, after=sorted((max((f.degree() for f in row)) for row in rows)), ops=ops, unreduced_collisions=collisions, maxdenbits=maxdenbits, coefficient_bits=max((abs(int(c)) for row in integral for f in row for c in f)).bit_length(), margin=V - (5 * H * 3 ** E).bit_length(), sec=time.monotonic() - start)
    (savedir / f'local_{n}_{name}_{prime}.json').write_text(json.dumps(dict(summary=result, word=w, polynomials=[[[int(c) for c in f] for f in row] for row in integral])))
    return result
