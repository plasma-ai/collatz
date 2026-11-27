"""Do not identify a polynomial point evaluation with the full native Gamma."""
from checks import require
from flint import fmpz_mat
from fractions import Fraction as F
from pathlib import Path
import json
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def native(seed, steps, a=3, c=1):
    xs = [seed]
    gs = [1]
    ys = [seed]
    ds = []
    for _ in range(steps):
        bit = xs[-1] % 2
        ds.append(bit * gs[-1])
        xs.append((a * xs[-1] + c) // 2 if bit else xs[-1] // 2)
        gs.append(gs[-1] if bit else a * gs[-1])
        ys.append(gs[-1] * xs[-1])
    require(all((gs[k + 1] == a * gs[k] - (a - 1) * ds[k] for k in range(steps))), 'all((gs[k + 1] == a * gs[k] - (a - 1) * ds[k] for k in range(steps)))')
    require(all((2 * ys[k + 1] == a * ys[k] + c * ds[k] for k in range(steps))), 'all((2 * ys[k + 1] == a * ys[k] + c * ds[k] for k in range(steps)))')
    return (xs, gs, ys, ds)

def kernel(mat):
    T = fmpz_mat(mat)
    H, U = T.transpose().hnf(transform=True)
    rows = [[int(U[j, i]) for i in range(U.ncols())] for j in range(H.nrows()) if all((H[j, k] == 0 for k in range(H.ncols())))]
    K = fmpz_mat(rows).lll()
    return [[int(K[j, i]) for i in range(K.ncols())] for j in range(K.nrows())]

def run(seed, N, a=3, c=1):
    L = 3 * N // 4
    b = N + 1
    M = N + L
    xs, gs, ys, ds = native(seed, M + 1, a, c)
    T = [[ds[k - i] for i in range(N + 1)] for k in range(b, M + 1)]
    G = [gs[b - i] for i in range(N + 1)]
    P = [a ** (N - i) for i in range(N + 1)]
    witnesses = {}
    for label, extra, target in [('gamma_zero_point_nonzero', G, P), ('point_zero_gamma_nonzero', P, G)]:
        rows = kernel(T + [extra])
        cand = [row for row in rows if sum((x * y for x, y in zip(row, target)))]
        if not cand:
            witnesses[label] = None
            continue
        row = min(cand, key=lambda row: sum(map(abs, row)))
        require(all((sum((x * y for x, y in zip(row, line))) == 0 for line in T + [extra])), 'all((sum((x * y for x, y in zip(row, line))) == 0 for line in T + [extra]))')
        gamma = sum((x * y for x, y in zip(row, G)))
        point = F(sum((x * y for x, y in zip(row, P))), a ** N)
        point_two = F(sum((row[i] * 2 ** i * a ** (N - i) for i in range(N + 1))), a ** N)
        if label == 'gamma_zero_point_nonzero' and (a, c) == (3, 1):
            require(point_two != 0, 'point_two != 0')
        source = sum((row[i] * ys[b - i] for i in range(N + 1)))
        witnesses[label] = dict(row=list(map(str, row)), gamma=str(gamma), point=str(point), point_two=str(point_two), source=str(source), l1=sum(map(abs, row)))
    return dict(original=seed, N=N, L=L, multiplier=a, carry=c, witnesses=witnesses)
