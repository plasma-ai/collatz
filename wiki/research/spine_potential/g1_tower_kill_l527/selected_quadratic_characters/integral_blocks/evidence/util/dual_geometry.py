"""Exact evaluation-dual comparisons with lattice-reduction candidates."""
import math

from flint import fmpz_mat

from .common import need
from .lattice import I_value, Source, flat, integer_source, lll, normal_basis


def run(start, m):
    c, C, _ = integer_source(start, 2 * m + 2)
    basis = lll(normal_basis(Source(c, C), m), m)
    r = len(basis)
    vectors = fmpz_mat([flat(A, m) for A in basis])
    gram = vectors * vectors.transpose()
    det, inverse = gram.det(), gram.inv()
    entries = [[inverse[i, j] * det for j in range(r)] for i in range(r)]
    need(all(v.denominator == 1 for row in entries for v in row), 'adjugate entries are integral')
    adj = fmpz_mat([[int(v.numerator) for v in row] for row in entries])
    ident = fmpz_mat([[int(i == j) for j in range(r)] for i in range(r)])
    need(gram * adj == det * ident, 'exact Gram inverse identity')
    values = [I_value(A, C, m) for A in basis]
    g = math.gcd(*values)
    need(g > 0, 'nonzero original evaluation ideal')
    a = [v // g for v in values]
    need(math.gcd(*a) == 1, 'primitive evaluation dual coordinates')
    norm = sum(a[i] * int(adj[i, j]) * a[j] for i in range(r) for j in range(r))
    reduced, transform = adj.lll(rep='gram', transform=True)
    need(transform * adj * transform.transpose() == reduced and abs(int(transform.det())) == 1, 'unimodular dual basis and exact reduced Gram')
    i = min(range(r), key=lambda k: reduced[k, k])
    short = int(reduced[i, i])
    candidate = [int(transform[i, j]) for j in range(r)]
    same = a == candidate or a == [-v for v in candidate]
    if start == 27 and m in (20, 28):
        need(same and norm == short, 'evaluation matches a shortest reduced-basis candidate, with no shortest-vector claim')
    else:
        need(norm > short, 'an explicit integral dual vector is strictly shorter than the evaluation dual')
    print('dual comparison', start, m, 'equal candidate' if same else 'strictly shorter candidate exists')


def main():
    for start in (27, 837799):
        for m in (12, 20, 28):
            run(start, m)
