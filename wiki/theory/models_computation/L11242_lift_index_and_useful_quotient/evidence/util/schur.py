"""Pay the exact toric elimination index in the mixed integer kernel."""

import importlib.util
import itertools
import json
import math
import random
from pathlib import Path

from flint import fmpz_mat, fmpq_mat

CLAIMS = Path(__file__).resolve().parents[3]
path = CLAIMS / 'L11241_integral_quadratic_source_quotient/evidence/util/quadratic.py'
spec = importlib.util.spec_from_file_location('schur_qd', path)
qd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qd)


def block(a, rs, cs):
    return fmpz_mat([[a[i, j] for j in cs] for i in rs])


def need(test, msg):
    if not test:
        raise RuntimeError(msg)


def inspect(word, j, keep=False):
    d = j + 1
    k = 2 * j
    if not any(word[:d]):
        return None
    E, monos, _ = qd.reduced_generators(word, d)
    A = qd.efficient_contacts(word, E, monos, k)
    T = block(A, range(j), range(j))
    det = int(T.det())
    if not det:
        return None
    toric_full = block(A, range(2 * j), range(j))
    # gcd of maximal minors, via Smith normal form; this is the whole
    # toric-contact saturation index, not just the first square block.
    smith = toric_full.snf()
    toric_index = math.prod(abs(int(smith[i, i])) for i in range(j))
    U = block(A, range(j), range(j, 3 * j + 2))
    V = block(A, range(j, 2 * j), range(j))
    W = block(A, range(j, 2 * j), range(j, 3 * j + 2))
    TIU = fmpq_mat(T).inv() * fmpq_mat(U)
    B = fmpz_mat([[int(TIU[i, h] * det) for h in range(2 * j + 2)] for i in range(j)])
    S = det * W - V * B
    # Remove content from equations only, never from the inverse congruences.
    S = fmpz_mat(
        [
            [int(x) // math.gcd(*(int(v) for v in row)) for x in row]
            if any(row)
            else [0] * len(row)
            for row in S.tolist()
        ]
    )
    relaxed = qd.kernel(S)
    mixed = qd.kernel(A)
    projected = block(mixed, range(mixed.nrows()), range(j, 3 * j + 2))
    need(relaxed.nrows() == mixed.nrows() == j + 2, 'kernel ranks')
    gram0 = int((relaxed * relaxed.transpose()).det())
    gram = int((projected * projected.transpose()).det())
    need(gram % gram0 == 0, 'integral squared index')
    idx = math.isqrt(gram // gram0)
    need(
        idx * idx * gram0 == gram and abs(det) % idx == 0 and toric_index % idx == 0,
        'lift index divides complete toric saturation index',
    )
    denominators = []
    for row in relaxed.tolist():
        c = fmpq_mat([[int(v)] for v in row])
        x = TIU * c
        order = math.lcm(*(int(x[i, 0].denominator) for i in range(j)))
        need(abs(det) % order == 0, 'single-direction lift order')
        denominators.append(order)
    result = dict(
        J=j,
        hankel_abs=abs(det),
        toric_saturation_index=toric_index,
        lift_index=idx,
        row_orders=denominators,
        max_adjacent_norm=max(
            sum(abs(int(v)) for v in row) for row in relaxed.tolist()
        ),
        max_mixed_norm=max(sum(abs(int(v)) for v in row) for row in mixed.tolist()),
    )
    if keep or idx > 1:
        result['word'] = word
    return result
