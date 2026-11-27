"""Exact finite saturated original-source image and guarded congruence tests.

Exact image equations are formed at the original x source before saturation.
Basis lengths and selected witnesses give upper bounds, not shortest-vector
or successive-minimum certificates. The owner checks full content and two
literal-word source residues independently.
"""

import itertools
import math
import sys
from pathlib import Path

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file()
)
sys.path.insert(
    0,
    str(
        ROOT
        / "wiki/theory/g1_tower/L3978_dyadic_defect_source_irrationality/evidence/util"
    ),
)
import two_direction as td
from flint import fmpz_mat

sa, sh = td.sa, td.sh
Q, Poly = sh.Q, sh.Poly

from tools import Checker

checker = Checker(quiet=True)


def check(flag, text):
    if not checker.check(text, bool(flag)):
        raise RuntimeError(text)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def transform_gcd(values):
    """Unimodular row U with U*values=(g,0,...,0)."""
    n = len(values)
    U = [[int(i == j) for j in range(n)] for i in range(n)]
    v = values[:]
    for j in range(1, n):
        a, b = v[0], v[j]
        if not b:
            continue
        g, u, w = td.bezout(a, b)
        old0, oldj = U[0], U[j]
        U[0] = [u * x + w * y for x, y in zip(old0, oldj)]
        U[j] = [-b // g * x + a // g * y for x, y in zip(old0, oldj)]
        v[0], v[j] = g, 0
    if v[0] < 0:
        U[0] = [-x for x in U[0]]
        v[0] = -v[0]
    check([dot(u, values) for u in U] == v, "gcd transform identity")
    check(abs(int(fmpz_mat(U).det())) == 1, "gcd transform unimodular")
    return U, v[0]


def reduce(rows):
    mat = fmpz_mat(rows).lll()
    return [[int(mat[i, j]) for j in range(mat.ncols())] for i in range(mat.nrows())]


def combine(U, B):
    return [
        [sum(u[k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))]
        for u in U
    ]


def integerize(row):
    den = math.lcm(*(int(x.q) for x in row))
    ans = [int(x * den) for x in row]
    g = math.gcd(*ans)
    return [x // g for x in ans]


def saturation(rows):
    """Intersection of exact integer normal kernels, not double nullspace."""
    rank, normals = sa.nullspace(rows)
    n = len(rows[0])
    normals = [integerize(row) for row in normals]
    B = [[int(i == j) for j in range(n)] for i in range(n)]
    for normal in normals:
        values = [dot(b, normal) for b in B]
        U, g = transform_gcd(values)
        check(g != 0, "independent normal")
        B = reduce(combine(U[1:], B))
    check(len(B) == rank, "image rank")
    check(all(dot(b, v) == 0 for b in B for v in normals), "all image equations")
    minors = [
        int(fmpz_mat([[row[j] for j in columns] for row in B]).det())
        for columns in itertools.combinations(range(n), rank)
    ]
    check(math.gcd(*minors) == 1, "maximal minor gcd: saturated image")
    return B, normals


def image(degree, zdegree, free):
    columns = [(i, j) for i in range(degree + 1) for j in range(zdegree + 1)]
    contact = len(columns) - free
    ff = sa.terms(contact + degree + 8)
    f0 = ff[0]
    ff[0] = Q(0)
    T = Poly(ff)
    powers = [Poly([1])]
    for i in range(degree):
        powers.append((powers[-1] * T).truncate(contact + 1))
    rows = [
        [powers[i][n - j] if n >= j else Q(0) for i, j in columns]
        for n in range(contact)
    ]
    rank, kernel = sa.nullspace(rows)
    C = 16 * sh.csk.C7
    original = []
    for vec in kernel:
        p = Poly(
            [
                sum(vec[k] for k, (i, j) in enumerate(columns) if i == e)
                for e in range(degree + 1)
            ]
        )
        p = p(Poly([-Q(35) / C - f0, -Q(27) / C]))
        original.append([p[i] for i in range(degree + 1)])
    B, normals = saturation(original)
    return B, {
        "degree": degree,
        "zdegree": zdegree,
        "free": free,
        "contact": contact,
        "contact_rank": rank,
        "image_rank": len(B),
        "columns": columns,
        "rational_image": [[str(x) for x in row] for row in original],
        "saturated_basis": [[str(x) for x in row] for row in B],
        "integer_normals": [[str(x) for x in row] for row in normals],
    }


def congruence(B, xi, V):
    modulus = 1 << V
    values = [
        sum(a * pow(xi, j, modulus) for j, a in enumerate(row)) % modulus for row in B
    ]
    U, g = transform_gcd(values)
    out = combine(U, B)
    factor = modulus // math.gcd(g, modulus)
    out[0] = [factor * x for x in out[0]]
    out = reduce(out)
    check(
        all(
            sum(a * pow(xi, j, modulus) for j, a in enumerate(row)) % modulus == 0
            for row in out
        ),
        "congruence",
    )
    return out, factor


def modular_guard(c):
    return all(sum(x * pow(a, j, 3) for j, x in enumerate(c)) % 3 for a in range(3))
