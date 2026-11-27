import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path
from flint import fmpq_mat, fmpz_mat

sys.set_int_max_str_digits(0)
from .image import coefficients, gauss, dot

HERE = Path(__file__).resolve().parents[1] / 'output'

CHECKER = None


def check(condition, label):
    if CHECKER is not None:
        CHECKER.check(label, bool(condition))
    if not condition:
        raise ArithmeticError(label)


def direction(v):
    g = math.gcd(*v)
    w = [a // g for a in v]
    if w[1] < 0 or (not w[1] and w[0] < 0):
        w = [-a for a in w]
    return w


def run(kind, c, H, cases):
    cs = coefficients(kind, H + 10)
    mod = 2**H
    f = (
        sum((a * pow(2, n, mod) * pow(3, -n, mod) for n, a in enumerate(cs[:H]) if a))
        % mod
    )
    b = [[1, 0], [0, 1]]
    b, _ = gauss(b, c)
    last = direction(b[0])
    start = 0
    plateaux = []
    rows = []
    for h in range(H):
        parities = [(a - f * bb) // 2**h % 2 for a, bb in b]
        if parities == [1, 0]:
            b = [[2 * a for a in b[0]], b[1]]
        elif parities == [0, 1]:
            b = [b[0], [2 * a for a in b[1]]]
        elif parities == [1, 1]:
            b = [[a + bb for a, bb in zip(*b)], [a - bb for a, bb in zip(*b)]]
        else:
            raise RuntimeError('missing index-two split')
        b, _ = gauss(b, c)
        if abs(b[0][0] * b[1][1] - b[0][1] * b[1][0]) != 2 ** (h + 1):
            raise RuntimeError('wrong determinant')
        if any(((a - f * bb) % 2 ** (h + 1) for a, bb in b)):
            raise RuntimeError('wrong source congruence')
        now = direction(b[0])
        if now != last:
            plateaux.append(dict(first=start, last=h, direction=last))
            start = h + 1
            last = now
        if h + 1 in cases:
            z = json.loads((HERE / cases[h + 1]).read_text())
            eb = [[int(v) for v in row] for row in z['image_basis']]
            if dot(b[0], b[0], c) != dot(eb[0], eb[0], c):
                raise RuntimeError('image minimum mismatch')
            i = next((j for j in range(2) if b[j][0] % 3))
            j = z['escape_index']
            if dot(b[i], b[i], c) != dot(eb[j], eb[j], c):
                raise RuntimeError('image coset minimum mismatch')
            rows.append(
                dict(
                    H=h + 1,
                    reproduced=True,
                    minimum_log=math.log2(dot(b[0], b[0], c)) / 2,
                    escape_index=i,
                    primitive_direction=now,
                )
            )
    plateaux.append(dict(first=start, last=H, direction=last))
    return dict(
        kind=kind,
        H=H,
        comparisons=rows,
        changes=len(plateaux) - 1,
        longest_plateau=max(plateaux, key=lambda z: z['last'] - z['first']),
        final_plateau=plateaux[-1],
    )
