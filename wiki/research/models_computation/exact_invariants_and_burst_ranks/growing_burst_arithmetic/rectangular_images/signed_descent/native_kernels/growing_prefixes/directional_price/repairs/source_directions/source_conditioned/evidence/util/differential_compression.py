"""Try constant combinations of all two-row differential escapes.

The exact high-coefficient kernel pays integral cancellation coefficients.
This is a construction test, not a shortest-vector or infinite-source claim.
"""
from .common import need
from itertools import combinations
from pathlib import Path
import json
from fractions import Fraction as F
from flint import fmpz_mat, fmpz_poly, ctx
from .differential_escape import make_pairs, ev, coeffs, paid_pair
ctx.threads = 1

def compressed_case(p, q, N):
    M = N + 1 + 3 * N // 4
    e, ys = ([], [1])
    for _ in range(M):
        a = -p * ys[-1] % q
        e.append(a)
        ys.append((p * ys[-1] + a) // q)
    pairs = make_pairs(e, ys, N)
    generated, generators = ([], [])
    width = 2 * N
    for i, j in combinations(range(len(pairs)), 2):
        A1, P1 = pairs[i]
        A2, P2 = pairs[j]
        C = A1.derivative() * A2 - A2.derivative() * A1
        D = P1.derivative() * A2 - P2.derivative() * A1
        if not C and (not D):
            continue
        row = [int(C[k]) for k in range(width)] + [int(D[k]) for k in range(width)]
        generated.append(row)
        generators.append((i, j))
    high = [[r[k] for k in list(range(N + 1, width)) + list(range(width + N + 1, 2 * width))] for r in generated]
    H, U = fmpz_mat(high).hnf(transform=True)
    kernel = [[int(U[i, j]) for j in range(len(generated))] for i in range(H.nrows()) if all((H[i, k] == 0 for k in range(H.ncols())))]
    if kernel:
        full = fmpz_mat(kernel) * fmpz_mat(generated)
        IH = full.hnf()
        rows = [[int(IH[i, j]) for j in range(IH.ncols())] for i in range(IH.nrows()) if any((IH[i, j] for j in range(IH.ncols())))]
    else:
        rows = []
    output = dict(p=p, q=q, N=N, M=M, zero_pairs=len(pairs), differential_generators=len(generated), high_constraint_rank=fmpz_mat(high).rank(), combination_kernel_dimension=len(kernel), compressed_image_rank=len(rows))
    perm = [j for k in range(width - 1, -1, -1) for j in (k, width + k)]
    EH = fmpz_mat([[r[j] for j in perm] for r in generated]).hnf()
    degrees, useful_degrees, useful_echelon = ([], [], [])
    for i in range(EH.nrows()):
        r = [int(EH[i, j]) for j in range(EH.ncols())]
        if not any(r):
            continue
        back = [0] * (2 * width)
        for j, k in enumerate(perm):
            back[k] = r[j]
        A, P = (fmpz_poly(back[:width]), fmpz_poly(back[width:]))
        degree = max(A.degree(), P.degree())
        degrees.append(degree)
        if p * ev(A, F(q, p)) + ev(P, F(q, p)):
            useful_degrees.append(degree)
            useful_echelon.append((degree, A, P))
    output['entire_differential_span_rank'] = len(degrees)
    output['minimum_nonzero_degree_in_span'] = min(degrees)
    output['minimum_source_nonzero_degree_in_span'] = min(useful_degrees) if useful_degrees else None
    need(min(degrees) > N if not rows else min(degrees) <= N, 'Exact evidence obligation at source line 76')
    if useful_echelon:
        low_degree = min(useful_degrees)
        priced = [paid_pair(A, P, e, p, q, 1, 1, M - 1) for degree, A, P in useful_echelon if degree == low_degree]
        output['best_minimum_degree_witness'] = min(priced, key=lambda z: F(z['exact_full_bill']))
    if rows:
        B = fmpz_mat(rows).lll()
        newpairs = [(fmpz_poly([int(B[i, j]) for j in range(width)]), fmpz_poly([int(B[i, width + j]) for j in range(width)])) for i in range(B.nrows())]
        useful = []
        for A, P in newpairs:
            need(max(A.degree(), P.degree()) <= N, 'Exact evidence obligation at source line 88')
            if p * ev(A, F(q, p)) + ev(P, F(q, p)):
                useful.append(paid_pair(A, P, e, p, q, 1, 1, M - 1))
        output['useful_basis_rows'] = len(useful)
        output['best_displayed_useful'] = min(useful, key=lambda z: F(z['exact_full_bill'])) if useful else None
        output['source_zero_on_entire_compressed_span'] = not useful
    print(json.dumps({k: v for k, v in output.items() if k not in ('best_displayed_useful', 'best_minimum_degree_witness')}), flush=True)
    if 'best_minimum_degree_witness' in output:
        z = output['best_minimum_degree_witness']
        print('minimum degree price', p, N, z['primitive_degree'], z['precision'], z['log2_bill_over_conductor'], z['full_common_factor'], flush=True)
    if output.get('best_displayed_useful'):
        z = output['best_displayed_useful']
        print('best', p, N, z['primitive_degree'], z['precision'], z['log2_bill_over_conductor'], flush=True)
    return output
