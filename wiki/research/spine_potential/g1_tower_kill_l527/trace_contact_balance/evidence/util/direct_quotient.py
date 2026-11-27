"""A scoped countermodel to generic cheap direct confluent quotients.

The source below is NOT the trace source. Every complete contact and
primitive-content assertion is exact. It cannot refute the commissioned win.
"""
from common import *

def run(n, A, B):
    require(n >= 3 and 0 < A < B and (gcd(A, B) == 1), 'direct_quotient: n >= 3 and 0 < A < B and (gcd(A, B) == 1)')
    X = fmpq_poly([0, 1])
    D = B * X - A
    T = 2 * n - 1
    G = D * (1 - X ** n)
    U = (1 + X ** n, D)
    V = (X ** (n - 1), D * X ** (n - 1))
    H = B ** n + A ** n
    J = A ** (n - 1) * B
    require(gcd(H, J) == 1, 'direct_quotient: gcd(H, J) == 1')
    W = []
    for i in range(2):
        w, rem = divmod(H * V[i] - J * U[i], D)
        require(not rem, 'direct_quotient: not rem')
        require(all((x.denominator == 1 for x in w.coeffs())), 'direct_quotient: all((x.denominator == 1 for x in w.coeffs()))')
        W.append(w)
    W = tuple(W)
    require(gcd(*(int(x) for p in W for x in p.coeffs())) == 1, 'direct_quotient: gcd(*(int(x) for p in W for x in p.coeffs())) == 1')
    for v in (U, V, W):
        M.contact(v, G, T, n + 1)
    require(M.determinant(U, V) == D * X ** T, 'direct_quotient: M.determinant(U, V) == D * X ** T')
    require(M.determinant(U, W)(fmpq(A, B)) != 0, 'direct_quotient: M.determinant(U, W)(fmpq(A, B)) != 0')
    require(M.norm(W) >= B ** n, 'direct_quotient: M.norm(W) >= B ** n')
    print(json.dumps({'n': n, 'A': A, 'B': B, 'T': T, 'input_norm': max(M.norm(U), M.norm(V)), 'relation_height': H + J, 'output_norm': M.norm(W), 'primitive_content': 1, 'lower_bound': B ** n}), flush=True)
