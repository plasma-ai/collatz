"""Target low-rank divided images using rational recurrence continuations."""

import importlib.util
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from flint import fmpz_mat, fmpq_mat

from . import guards as g


def root(row, e):
    degree = len(row) - 1
    aa = sum(F(a) * 243**i * 128 ** (degree - i) for i, a in enumerate(row))
    bb = 115 * sum(
        F(a)
        * 128 ** (degree - i)
        * sum(e[h] * 128**h * 243 ** (i - 1 - h) for h in range(i))
        for i, a in enumerate(row)
    )
    return -bb / aa if aa else None


def inspect():
    counts, examples = {}, []
    for j in (3, 4, 5, 6, 7):
        count = dict(
            invertible=0,
            binary_continuations=0,
            positive_recurrence_roots=0,
            positive_common_roots=0,
        )
        for prefix in itertools.product((0, 1), repeat=2 * j + 2):
            h = fmpz_mat([[prefix[i + t] for t in range(j + 1)] for i in range(j + 1)])
            if not h.det():
                continue
            count['invertible'] += 1
            solution = fmpq_mat(h).solve(
                fmpq_mat([[prefix[i + j + 1]] for i in range(j + 1)])
            )
            c = [
                F(int(x[0].numerator), int(x[0].denominator)) for x in solution.tolist()
            ]
            e = list(prefix)
            while len(e) < 3 * j + 1:
                value = sum(a * b for a, b in zip(c, e[-j - 1 :]))
                if value not in (0, 1):
                    break
                e.append(int(value))
            if len(e) < 3 * j + 1:
                continue
            count['binary_continuations'] += 1
            rr = root(c + [-1], e)
            if rr is None or rr <= 0:
                continue
            count['positive_recurrence_roots'] += 1
            image = g.divide_images(e, j)
            if image['positive_real_root']:
                count['positive_common_roots'] += 1
            examples.append(
                dict(
                    J=j,
                    word=e,
                    recurrence=[str(x) for x in c],
                    recurrence_root=str(rr),
                    image=image,
                )
            )
        counts[j] = count
        print(dict(J=j, **count), flush=True)
    return dict(counts=counts, examples=examples)
