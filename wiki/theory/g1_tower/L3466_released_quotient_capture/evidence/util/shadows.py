from tools import Checker

CHECKER = Checker(quiet=True)


def ck(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)


"""A first test of using rank-one Padé images with the full primitive guard."""
import json
import math
from fractions import Fraction as F
from audit import qm, ex, HERE, enc, lg
from mechanisms import slow_source


def inspect(phi, D, L):
    rows = ex.kernel(phi, D, L)
    if not rows:
        return dict(D=D, L=L, rank=0)
    vals = [ex.evaluate(r, D) for r in rows]
    rank = qm.matrix(vals).rank()
    rec = dict(D=D, L=L, rank=rank)
    if rank != 1:
        return rec
    best = None
    for row, v in zip(rows, vals):
        A, B = v
        if not (A or B):
            continue
        e = qm.source_precision(phi, [v])
        g = math.gcd(A, 3 * B)
        const, slope = (A // g, 3 * B // g)
        root_free = not (slope and -const % slope == 0 and (-const // slope >= 1))
        cost = ex.dot(ex.weights(D, 1, 3), list(map(abs, row)))
        gain = F(2**e * ex.oddpart(g), cost)
        item = dict(
            row=row,
            image=v,
            precision=e,
            content=g,
            primitive=[const, slope],
            root_free=root_free,
            cost=cost,
            gain=gain,
            gain_bits=lg(gain),
        )
        if best is None or gain > best['gain']:
            best = item
    rec['best_basis_row'] = best
    ck(best['root_free'], "best['root_free']")
    ck(
        best['primitive'] in [[1346485, 7153], [-1346485, -7153]],
        "best['primitive'] in [[1346485, 7153], [-1346485, -7153]]",
    )
    ck(2**145 < best['gain'] < 2**146, "2 ** 145 < best['gain'] < 2 ** 146")
    print(
        'shadow',
        D,
        L,
        'primitive',
        best['primitive'],
        'e',
        best['precision'],
        'guard',
        best['root_free'],
        'gain bits',
        round(best['gain_bits'], 5),
        flush=True,
    )
    return rec


def main():
    phi, _, _, _ = slow_source(1400)
    out = []
    for D, L in [
        (30, 49),
        (40, 65),
        (60, 97),
        (80, 129),
        (100, 161),
        (120, 193),
        (160, 257),
    ]:
        out.append(inspect(phi, D, L))
        (HERE / 'shadows.json').write_text(
            json.dumps(out, default=enc, indent=1) + '\n'
        )
    ck(
        [row['rank'] for row in out] == [1, 1, 1, 1, 2, 2, 2],
        'declared rank-one intervals and return to rank two',
    )
