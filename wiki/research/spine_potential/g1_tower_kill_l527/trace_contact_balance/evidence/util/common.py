"""Exact shared contact arithmetic and the declared finite inputs."""
import importlib.util, json, sys
from math import log2, gcd
from pathlib import Path
from flint import fmpq, fmpq_poly, fmpz_mat, fmpz
HERE = Path(__file__).resolve().parents[1]
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
OUTPUT = HERE / 'output'
OUTPUT.mkdir(exist_ok=True)
sys.path.insert(0, str(ROOT))
SS = ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces'
spec = importlib.util.spec_from_file_location('ssev', SS/'evidence/main.py')
M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
sys.set_int_max_str_digits(0)

def params(k):
    T = 4**k-1; r = 2*k; c = (T-1)//2; b = r+21; h = c+b
    return T, r, c, b, h

def contact_matrix(eps, T, h):
    return fmpz_mat([[eps[i-j] for j in range(h+1)] for i in range(h, T)])

def kernel_basis(eps, T, h):
    A = contact_matrix(eps, T, h)
    H, U = A.transpose().hnf(transform=True)
    rows = [[int(U[i,j]) for j in range(U.ncols())] for i in range(H.nrows())
            if all(H[i,t] == 0 for t in range(H.ncols()))]
    return rows

def pair_rows(qrows, eps, T, h):
    out = []
    for q in qrows:
        R = [sum(q[j]*eps[i-j] for j in range(i+1)) for i in range(h)]
        out.append(list(q)+R)
    return out

def lll(rows):
    return [[int(x) for x in row] for row in fmpz_mat(rows).lll().tolist()]

def gso_log(rows):
    # Gram-Schmidt log2 norms via exact rational? use floats with mpmath-like big ints: use fraction-free via flint fmpq
    from flint import fmpq_mat
    B = fmpq_mat(fmpz_mat(rows))
    n = B.nrows()
    G = B*B.transpose()
    # Cholesky-like via determinants of leading minors: ||b_i*||^2 = D_i/D_{i-1}
    out = []
    prev = 1
    Gz = fmpz_mat(rows)*fmpz_mat(rows).transpose()
    for i in range(1, n+1):
        Di = int(fmpz_mat([[Gz[a,b] for b in range(i)] for a in range(i)]).det())
        out.append(0.5*(log2(Di)-log2(prev)))
        prev = Di
    return out

from tools import Checker
C = Checker(quiet=True)

def require(condition, message):
    if not C.check(message, bool(condition)):
        raise ArithmeticError(message)

def load_basis(k):
    if k == 3:
        return {'P': json.loads((HERE/'assets/basis_3.json').read_text())}
    data = json.loads((SS/'full_lattice/evidence/assets'/f'full_basis_{k}.json').read_text())
    return {'P': data['basis']}
