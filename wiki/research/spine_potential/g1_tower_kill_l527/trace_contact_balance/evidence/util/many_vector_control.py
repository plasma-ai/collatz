"""A rank-(R-1) cheap contact space whose evaluated escape is expensive.

This is a sparse, large-alphabet control, NOT the trace source.
"""
from common import *

def run(k, a):
    T, r, c, b, h = params(k)
    n = (T + 1) // 2
    slack = h - n
    X = fmpq_poly([0, 1])
    A = 2 ** (2 * k + 25)
    B = a ** (2 * k + 18)
    D = B * X - A
    G = D * (1 - X ** n)
    U = (1 + X ** n, D)
    V = (X ** (n - 1), D * X ** (n - 1))
    H = B ** n + A ** n
    J = A ** (n - 1) * B
    require(gcd(H, J) == 1, 'many_vector_control: gcd(H, J) == 1')
    WW = []
    for t in range(2):
        quot, rem = divmod(H * V[t] - J * U[t], D)
        require(not rem and all((x.denominator == 1 for x in quot)), 'many_vector_control: not rem and all((x.denominator == 1 for x in quot))')
        WW.append(quot)
    W = tuple(WW)
    require(M.grade(U) == M.grade(W) == n, 'many_vector_control: M.grade(U) == M.grade(W) == n')
    require(M.determinant(U, V) == D * X ** T, 'many_vector_control: M.determinant(U, V) == D * X ** T')
    require(M.determinant(U, W) == H * X ** T, 'many_vector_control: M.determinant(U, W) == H * X ** T')
    require(gcd(*(int(x) for P in W for x in P)) == 1, 'many_vector_control: gcd(*(int(x) for P in W for x in P)) == 1')
    vectors = [tuple((X ** i * P for P in U)) for i in range(slack + 1)]
    vectors += [tuple((X ** i * P for P in V)) for i in range(slack)]
    require(len(vectors) == 4 * k + 41, 'many_vector_control: len(vectors) == 4 * k + 41')
    for P in vectors + [W]:
        M.contact(P, G, T, h)
    rows = [[int(P[0][i]) for i in range(h + 1)] + [int(P[1][i]) for i in range(h)] for P in vectors]
    require(fmpz_mat(rows).rank() == len(rows), 'many_vector_control: fmpz_mat(rows).rank() == len(rows)')
    w = fmpq(A, B)
    require(all((P[1](w) == 0 for P in vectors)), 'many_vector_control: all((P[1](w) == 0 for P in vectors))')
    require(W[1](w), 'many_vector_control: W[1](w)')
    ans = {'k': k, 'multiplier': a, 'T': T, 'h': h, 'rank_full': 4 * k + 42, 'cheap_subspace_dimension': len(vectors), 'full_reduced_grades': [n, n], 'input_l1_norm_log2': log2(int(M.norm(U))), 'primitive_escape_l1_norm_log2': log2(int(M.norm(W))), 'universal_escape_l1_lower_log2': (T - h + 1) * log2(B) - log2(2 * (A + B)), 'common_residual_degree': 1, 'evaluated_rank_cheap': 1, 'primitive_content': 1, 'trace_source': False}
    (OUTPUT / f'press_many_vector_control_{k}_{a}.json').write_text(json.dumps(ans))
    print(json.dumps(ans), flush=True)
