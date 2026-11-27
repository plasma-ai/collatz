"""Exhaust exact finite binary-prefix cones; no source-uniform inference."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

import sympy as sp

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
ROOT = next(p for p in HERE.parents if (p / "pyproject.toml").is_file())
sys.path.insert(0, str(ROOT / "wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/arithmetic/util"))
import balanced as b


def check(ok, why):
    b.m.require(ok, why)


def eval_at(coeffs, q):
    return sum((F(int(c))*q**i for i, c in enumerate(coeffs)), F(0))


def main():
    rows, empties, bad_basis = [], [], []
    for r in (1, 2, 3, 4):
        d, order = 2*r, 3*r+1
        census = dict(r=r, words=0, rank_one=0, positive_rank_one=0,
                      rank_two=0, empty=0, no_positive_basis_row=0)
        for tail in product((0, 1), repeat=order-1):
            bits = [1, *tail]
            mat = sp.Matrix([[bits[t-i] for i in range(d+1)]
                             for t in range(d+1, order)])
            basis = mat.nullspace()
            images = []
            pairs = []
            for raw in basis:
                scale = sp.ilcm(*[c.q for c in raw])
                den = [int(c*scale) for c in raw]
                num = [sum(den[i]*bits[t-i] for i in range(t+1))
                       for t in range(d+1)]
                qval, pval = eval_at(den, b.Q), eval_at(num, b.Q)
                images.append((qval, pval))
                pairs.append((den, num))
            nonzero = [im for im in images if im != (0, 0)]
            check(nonzero, "evaluation image not zero in tested prefix")
            first = nonzero[0]
            rank_two = any(q*first[1] != p*first[0] for q,p in images)
            exists = rank_two or first[0]*first[1] > 0
            basis_positive = any(q*p > 0 for q,p in images)
            census['words'] += 1
            census['rank_two' if rank_two else 'rank_one'] += 1
            if not rank_two and exists:
                census['positive_rank_one'] += 1
            if not exists:
                census['empty'] += 1
                if len(empties) < 12:
                    empties.append(dict(r=r, bits=bits, pairs=pairs,
                                        image=[str(x) for x in first]))
            if exists and not basis_positive:
                census['no_positive_basis_row'] += 1
                if len(bad_basis) < 4:
                    bad_basis.append(dict(r=r, bits=bits, pairs=pairs,
                                          images=[[str(x) for x in im] for im in images]))
        rows.append(census)
        print(census, flush=True)
    (OUTPUT / "cone_exhaust.json").write_text(json.dumps(dict(census=rows, empty_witnesses=empties,
                                                        nonpositive_basis_witnesses=bad_basis), indent=2)+'\n')


if __name__ == '__main__':
    main()
