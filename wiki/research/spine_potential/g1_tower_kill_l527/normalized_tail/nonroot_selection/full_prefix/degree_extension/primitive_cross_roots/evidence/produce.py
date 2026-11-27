"""Optional deterministic saturated-kernel discovery; normally three minutes.

Requires python-flint. Writes proposed exact pairs to an explicit working
path, never to the retained assets. The independent main.py checks them.
"""

import argparse
import json
import sys
from fractions import Fraction
from math import gcd, log2
from pathlib import Path

from flint import fmpz_mat

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / 'pyproject.toml').is_file())
sys.path.insert(0, str(ROOT))
from util.common import original_form, prefix, primitive_pair, require, source, stage, valuation


def discover(k, extra):
    signs = stage(k)
    length = len(signs)
    n = (length + 1) // 2 + extra
    constraints = fmpz_mat([[signs[i - j] for j in range(n + 1)]
                            for i in range(n, length)])
    hermite, transform = constraints.transpose().hnf(transform=True)
    require(hermite == transform * constraints.transpose(), 'exact HNF transform')
    # HNF returns a unimodular transformation. Directly audit its determinant
    # only in the small domain; the verifier consumes the resulting vectors,
    # not this transformation or its potentially very costly determinant.
    if length <= 255:
        require(abs(int(transform.det())) == 1, 'small HNF transform is unimodular')
    basis = []
    for i in range(hermite.nrows()):
        if all(hermite[i, j] == 0 for j in range(hermite.ncols())):
            q = [int(transform[i, j]) for j in range(transform.ncols())]
            r = [sum(q[j] * signs[t - j] for j in range(min(t, n) + 1))
                 for t in range(n)]
            basis.append(q + r)
    reduced = fmpz_mat(basis).lll(delta=0.75)
    depth = k + 8
    m, s, intercept = prefix(source(k) + [(depth + 1, 2), (depth + 1, 3)], 3, 1)
    bank = Fraction(-intercept, 3**m)
    rows = []
    for i in range(reduced.nrows()):
        vector = [int(reduced[i, j]) for j in range(reduced.ncols())]
        content = gcd(*vector)
        vector = [value // content for value in vector]
        q, r = vector[:n + 1], vector[n + 1:]
        slope, constant = original_form(q, r, k)
        slope, constant, _ = primitive_pair(slope, constant)
        val = valuation(slope * bank + constant)
        require(val < s + depth + 1 + valuation(slope), 'finite prefix fixes value')
        margin = val - log2(abs(slope) + abs(constant))
        rows.append((margin, slope, constant, sum(abs(x) for x in vector).bit_length(),
                     val, q, r))
    rows.sort(reverse=True)
    selected = []
    for row in rows:
        if not selected or selected[0][1] * row[2] != selected[0][2] * row[1]:
            selected.append(row)
        if len(selected) == 2:
            break
    require(len(selected) == 2, 'two specialized independent forms found')
    print(f'found k={k}, extra={extra}, dimension={len(basis)}', flush=True)
    return {'k': k, 'extra': extra,
            'pairs': [{'q': row[5], 'r': row[6]} for row in selected]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    cases = [discover(k, extra) for k, extra in ((4, 2), (4, 15), (5, 2), (5, 31))]
    args.output.write_text(json.dumps({'cases': cases}, indent=2) + '\n')


if __name__ == '__main__':
    main()
