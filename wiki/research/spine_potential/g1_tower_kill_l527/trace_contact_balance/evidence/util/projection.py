"""Exact rational projection and complete integer reduction of the partner."""
from common import *
from flint import fmpq_mat
import math
import time

def run(k):
    start = time.monotonic()
    T, r, c, b, h = params(k)
    eps = M.signs(r)
    data = load_basis(k)
    rows = data['P']
    edges = fmpz_mat([[v[h], v[-1]] for v in rows])
    H, U = edges.hnf(transform=True)
    sub = []
    for i in range(H.nrows()):
        if not any((H[i, j] for j in range(2))):
            sub.append([sum((int(U[i, j]) * rows[j][t] for j in range(len(rows)))) for t in range(2 * h + 1)])
    sub = lll(sub)
    sub.sort(key=lambda v: sum((x * x for x in v)))
    seed = sub[0]
    require(seed[h] == seed[-1] == 0, 'projection: seed[h] == seed[-1] == 0')
    q = seed[:h + 1]
    y = [sum((q[j] * eps[(i - j) % T] for j in range(h + 1))) for i in range(T)]
    require(not any(y[h - 1:]), 'projection: not any(y[h - 1:])')
    p = [0] + [x // 2 for x in reversed(y[:h - 1])] + [0]
    require(len(p) == h + 1 and all((x % 2 == 0 for x in y)), 'projection: len(p) == h + 1 and all((x % 2 == 0 for x in y))')
    B = fmpz_mat([v[:h + 1] for v in rows])
    G = B * B.transpose()
    a = fmpq_mat([p]) * fmpq_mat(B.transpose()) * fmpq_mat(G).inv()
    qp = (a * fmpq_mat(B)).tolist()[0]
    den = math.lcm(*(int(x.denominator) for x in qp))
    raw = [int(x * den) for x in qp]
    content = math.gcd(*raw)
    require(content, 'projection: content')
    prim = [x // content for x in raw]
    V = pair_rows([prim], eps, T, h)[0]
    Up = (fmpq_poly(seed[:h + 1]), fmpq_poly(seed[h + 1:]))
    Vp = (fmpq_poly(V[:h + 1]), fmpq_poly(V[h + 1:]))
    M.contact(Up, fmpq_poly(list(eps)), T, h)
    M.contact(Vp, fmpq_poly(list(eps)), T, h)
    cross = M.determinant(Up, Vp)
    result = {'k': k, 'T': T, 'denominator_bits': log2(den), 'numerator_content_bits': log2(abs(content)), 'input_norm_log2': 0.5 * log2(sum((x * x for x in seed))), 'output_norm_log2': 0.5 * log2(sum((x * x for x in V))), 'cross_nonzero': {}, 'margins': {}, 'seconds': None}
    for aa, eta in ((3, 1), (3, -1), (5, 1)):
        w = fmpq(2 ** (2 * k + 25), aa ** (2 * k + 18))
        result['cross_nonzero'][str(aa)] = bool(cross(w))
        uform = M.stage_form(Up, k, M.grade(Up), True, aa, eta)
        vform = M.stage_form(Vp, k, M.grade(Vp), True, aa, eta)
        result['margins'][str((aa, eta))] = [uform[0], vform[0]]
    result['seconds'] = time.monotonic() - start
    (OUTPUT / f'projection_{k}.json').write_text(json.dumps({'summary': result, 'input': seed, 'output': V}))
    print(json.dumps(result), flush=True)
