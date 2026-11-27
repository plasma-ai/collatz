"""Both native updates obey the same conductor-normalized minor identity."""
from checks import require
from fractions import Fraction as F
from pathlib import Path
from math import log2
import json
from attack_tests import h, d
from flint import fmpz_mat
HERE = Path(__file__).resolve().parents[1] / 'output'
ASSETS = Path(__file__).resolve().parents[1] / 'assets'
HERE.mkdir(exist_ok=True)

def native(seed, n, a=3, c=1):
    xs, gs, ys, ds = ([seed], [1], [seed], [])
    for _ in range(n):
        e = xs[-1] % 2
        ds.append(e * gs[-1])
        xs.append((a * xs[-1] + c) // 2 if e else xs[-1] // 2)
        gs.append(gs[-1] if e else a * gs[-1])
        ys.append(gs[-1] * xs[-1])
    return (xs, gs, ys, ds)

def run(seed, a, c, n=100):
    xs, gs, ys, ds = native(seed, n, a, c)
    count = both = zero = 0
    cost = []
    witness = None
    for l in range(1, 13):
        for j in range(20):
            H = h(ds, j + 2, l)
            H0 = h(ds, j, l + 1)
            H1 = h(ds, j + 1, l + 1)
            G = d(ds, gs, j, l + 1)
            G1 = d(ds, gs, j + 1, l)
            G2 = d(ds, gs, j + 2, l)
            Y = d(ds, ys, j, l + 1)
            Y1 = d(ds, ys, j + 1, l)
            Y2 = d(ds, ys, j + 2, l)
            require(a * G * H == H0 * G2 - H1 * G1, 'a * G * H == H0 * G2 - H1 * G1')
            require(a * Y * H == 2 * (H0 * Y2 - H1 * Y1), 'a * Y * H == 2 * (H0 * Y2 - H1 * Y1)')
            require(Y % 2 ** (l + 1) == Y1 % 2 ** l == Y2 % 2 ** l == 0, 'Y % 2 ** (l + 1) == Y1 % 2 ** l == Y2 % 2 ** l == 0')
            require(a * (Y // 2 ** (l + 1)) * H == H0 * (Y2 // 2 ** l) - H1 * (Y1 // 2 ** l), 'a * (Y // 2 ** (l + 1)) * H == H0 * (Y2 // 2 ** l) - H1 * (Y1 // 2 ** l)')
            count += 1
            if H and G:
                both += 1
                ratio = F(abs(H0 * G2) + abs(H1 * G1), abs(a * G * H))
                require(ratio >= 1, 'ratio >= 1')
                if not cost or ratio > max((x[0] for x in cost)):
                    zeta = F(H0 * G2, a * G * H)
                    rr = F(Y, 2 ** (l + 1) * G)
                    r1 = F(Y1, 2 ** l * G1) if G1 else None
                    r2 = F(Y2, 2 ** l * G2) if G2 else None
                    if r1 is not None and r2 is not None:
                        require(rr == zeta * r2 + (1 - zeta) * r1, 'rr == zeta * r2 + (1 - zeta) * r1')
                    witness = dict(zeta=str(zeta), other=str(1 - zeta), output_ratio=str(rr), input_ratio1=str(r1), input_ratio2=str(r2), H=str(H), H0=str(H0), H1=str(H1), G=str(G), G1=str(G1), G2=str(G2))
                    ell = l + 1
                    cf = [(-1) ** (ell + s) * int(fmpz_mat([[ds[j + i + t] for t in range(ell + 1) if t != s] for i in range(ell)]).det()) for s in range(ell + 1)]
                    require(sum((cf[s] * gs[j + s] for s in range(ell + 1))) == G, 'sum((cf[s] * gs[j + s] for s in range(ell + 1))) == G')
                    require(sum((cf[s] * ys[j + s] for s in range(ell + 1))) == Y, 'sum((cf[s] * ys[j + s] for s in range(ell + 1))) == Y')
                    den = a ** ell * G
                    weights = [F(cf[s] * gs[j + ell + s], den) for s in range(ell + 1)]
                    require(sum(weights) == 1, 'sum(weights) == 1')
                    require(sum((weights[s] * xs[j + ell + s] for s in range(ell + 1))) == rr, 'sum((weights[s] * xs[j + ell + s] for s in range(ell + 1))) == rr')
                    witness['future_weight_variation'] = str(sum(map(abs, weights)))
                    witness['price'] = str(F(sum((abs(cf[s]) * ys[j + s] for s in range(ell + 1))), 2 ** ell * abs(G)))
                cost.append((ratio, j, l))
            elif H:
                zero += 1
    best = max(cost) if cost else (None, None, None)
    return dict(seed=seed, a=a, c=c, cases=count, nondegenerate_gamma=both, zero_gamma=zero, max_cancellation=str(best[0]), at_j=best[1], at_l=best[2], witness=witness, initial_orbit=xs[:12])
