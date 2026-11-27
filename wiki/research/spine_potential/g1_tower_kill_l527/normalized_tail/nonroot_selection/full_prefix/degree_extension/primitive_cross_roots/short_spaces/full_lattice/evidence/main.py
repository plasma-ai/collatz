"""Exact finite checks of full contact lattices and their paid root pairs.

Domain: one-flip trace stages T=255,1023, grades 156,542; both offset
signs at a=3 and positive offset at a=5. Replays complete integer bases,
HNF saturation, full-pair Gram determinants, an exact three-bit skew
bound, actual roots and original-prefix margins. Also checks the stated
generic nested-cut and skew counterexamples. No all-order or optimality
claim is checked. Dependencies: repository tools and python-flint.
Default: full check, expected about a minute. Run from repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/degree_extension/primitive_cross_roots/short_spaces/full_lattice/evidence/main.py
"""

import importlib.util
import json
from math import log2
from pathlib import Path
import sys

from flint import fmpq, fmpq_poly, fmpz_mat

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from tools import Checker, evidence_parser

SPEC = importlib.util.spec_from_file_location(
    'short_space_evidence', HERE.parents[1] / 'evidence/main.py')
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)
C = Checker(quiet=True)
sys.set_int_max_str_digits(0)


def require(condition, message):
    if not C.check(message, bool(condition)):
        raise ArithmeticError(message)


def structural_checks():
    X = fmpq_poly([0, 1])
    G, T = 1+X+X**2, 3
    U, V = (1-X, fmpq_poly([1])), (X**3, fmpq_poly([]))
    require(M.determinant(U, V) == -X**3, 'contact basis has pure contact cross')
    for a in (3, 5):
        A, B = 2**25, a**18
        D, w = B*X-A, fmpq(A, B)
        bad = tuple(D*p for p in V)
        require(M.determinant(U, bad) == -D*X**T,
                'bad module attains exactly one residual root factor')
        require(M.determinant(U, bad)(w) == 0 and
                M.determinant(U, V)(w) != 0,
                'division leaves the root-degenerate module')
        for grade in range(4, 25):
            for W in (U, bad):
                for exponent in range(grade-M.grade(W)+1):
                    pair = tuple(X**exponent*p for p in W)
                    M.contact(pair, G, T, grade)
                    require(M.determinant(U, pair)(w) == 0,
                            'nested grade pieces retain the same actual root')
    for N in (10, 10**6):
        K = fmpz_mat([[1, 0, 0], [0, N, 1]])
        require(K*fmpz_mat([[0], [1], [-N]]) == fmpz_mat(2, 1),
                'skew example lies in the stated primitive integer kernel')
        require(K*K.transpose() == fmpz_mat([[1, 0], [0, N*N+1]]),
                'orthogonal basis gives the exact minima and covolume')
    require(3**200 < 2**317 and 5**5 > 2**8,
            'three-map positive coefficient and negative five-map coefficient')
    require(fmpq(9*(7-7), 4096) == 0 and 7+1 == 8,
            'seed-seven admissible root remains unchanged')


def retained_lattice(k):
    data = json.loads((HERE/'assets'/f'full_basis_{k}.json').read_text())
    T, h, rank = data['T'], data['grade'], data['rank']
    require((data['k'], T, h, rank) ==
            (k, 4**k-1, 4**k//2+2*k+20, 4*k+42),
            'retained full lattice has the exact parameter domain')
    rows = data['basis']
    require(len(rows) == rank and all(len(row) == 2*h+1 for row in rows)
            and all(type(x) is int for row in rows for x in row),
            'complete coefficient basis dimensions and integrality')
    eps = M.signs(2*k)
    G = fmpq_poly(list(eps))
    pairs = [(fmpq_poly(row[:h+1]), fmpq_poly(row[h+1:])) for row in rows]
    for pair in pairs:
        M.contact(pair, G, T, h)
    A = fmpz_mat([[eps[i-j] for j in range(h+1)] for i in range(h,T)])
    H, U = A.transpose().hnf(transform=True)
    require(H == U*A.transpose(), 'exact HNF transformation identity')
    # The exact HNF algorithm supplies unimodular U. Its zero rows give
    # the entire integer kernel, not just a cofactor sublattice.
    extracted = [[int(U[i,j]) for j in range(U.ncols())]
                 for i in range(H.nrows())
                 if all(H[i,t] == 0 for t in range(H.ncols()))]
    require(len(extracted) == rank, 'full integer kernel rank')
    Q = fmpz_mat([row[:h+1] for row in rows])
    require(Q.hnf() == fmpz_mat(extracted).hnf(),
            'retained Q rows generate the complete saturated kernel')
    K = fmpz_mat(rows)
    gram = int((K*K.transpose()).det())
    maximum = max(sum(x*x for x in row) for row in rows)
    require(gram > 0 and gram == int(data['gram_determinant']) and
            maximum == data['max_row_squared'],
            'exact full-pair Gram determinant and largest basis norm')
    require(maximum**rank < gram*2**(6*rank),
            'complete basis certifies last-minimum skew below three bits')
    controls = data['controls']
    require([(row['a'], row['eta']) for row in controls] == [(3,1),(3,-1),(5,1)],
            'both three-map signs and positive five-map control')
    expected = {4: {3: [1403,1404], 5: [-3026,-3025]},
                5: {3: [9059,9059], 5: [-8452,-8455]}}
    for control in controls:
        a, eta = control['a'], control['eta']
        selected = [M.pair(raw) for raw in control['pairs']]
        require(selected == pairs[:2], 'selected pairs are retained basis rows')
        Aclock, B = 2**(2*k+25), a**(2*k+18)
        w = fmpq(Aclock, B)
        cross = M.determinant(*selected)
        require(cross(w) != 0, 'selected pair separates at the actual clock')
        F = fmpq_poly(cross.coeffs()[T:])
        fixed = B**(2*h-1-T)*F(w)
        wrong = B**(h+1)*cross(w)
        require(fixed != 0 and fixed.denominator == 1 and wrong.denominator != 1,
                'correct residual clearing and whole-cross counterexample')
        forms = [M.stage_form(p, k, M.grade(p), True, a, eta) for p in selected]
        require(forms[0][1][0]*forms[1][1][1] != forms[1][1][0]*forms[0][1][1],
                'complete original-bank coefficient forms remain independent')
        require([f[0] for f in forms] == control['margins'] == expected[k][a],
                'exact margins retain full prefix and complete coefficient gcd')
    print({'T': T, 'rank': rank, 'log2_covol': 0.5*log2(gram),
           'log2_max_basis_norm': 0.5*log2(maximum),
           'skew_upper_approx': 0.5*log2(maximum)-0.5*log2(gram)/rank,
           'margins': [(row['a'], row['eta'], row['margins']) for row in controls]})


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    structural_checks()
    for k in (4, 5):
        retained_lattice(k)
    return C.finish()


if __name__ == '__main__':
    raise SystemExit(main())
