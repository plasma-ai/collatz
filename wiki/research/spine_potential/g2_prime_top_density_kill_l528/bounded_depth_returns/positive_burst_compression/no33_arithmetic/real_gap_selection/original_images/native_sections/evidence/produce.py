"""Bounded optional discovery of complete polynomial coefficient sections.

Writes proposed witnesses only to an explicit output path. The evidence
checker, rather than a discovery transcript, determines their standing.
"""

import argparse
import json
import sys
from collections import deque
from math import gcd, lcm
from pathlib import Path
from time import monotonic

from flint import fmpq_mat, fmpq_poly, fmpz_mat, nmod_mat

from util.model import exponents, index, profiles, require, word


def construct(n, bits, cutoff, weighted, seconds):
    exponent = exponents(n, bits)
    width = 2 * n + 1
    lower, upper = profiles(n)
    weights = [upper[k] - lower[k] if weighted else 0 for k in range(width)]
    penalty = n * (max(map(max, exponent)) + 1) + 1
    indeterminate = fmpq_poly([0, 1])
    graph = [[fmpq_poly([int(k == j)]) for j in range(width)]
             + [indeterminate ** exponent[a][k] for a in range(n)] for k in range(width)]

    def leading(vec):
        return max((pol.degree() + (penalty if j >= width else -weights[j]), j)
                   for j, pol in enumerate(vec) if pol)

    start = monotonic()
    queue, owners = deque(range(width)), {}
    reductions = 0
    while queue:
        require(monotonic() - start < seconds and reductions <= 150000,
                'bounded graph reduction reached its limit')
        i = queue.popleft()
        di, pos = leading(graph[i])
        if pos not in owners:
            owners[pos] = i
            continue
        j = owners[pos]
        dj, _ = leading(graph[j])
        if di < dj:
            i, j, di, dj = j, i, dj, di
            owners[pos] = j
        first, second = graph[i][pos], graph[j][pos]
        factor = first[first.degree()] / second[second.degree()] * indeterminate ** (di - dj)
        graph[i] = [a - factor * b for a, b in zip(graph[i], graph[j])]
        queue.append(i)
        reductions += 1
    polynomials = [vec[:width] for vec in graph if not any(vec[width:])]
    require(len(polynomials) == n + 1, 'rational graph did not expose the full polynomial kernel')
    caps = [cutoff + weight for weight in weights]
    slots = [(j, k) for j in range(max(caps) + 1) for k in range(width) if j <= caps[k]]
    positions = {jk: i for i, jk in enumerate(slots)}
    generators = []
    for pols in polynomials:
        denominator = lcm(*(int(pol[j].denominator) for pol in pols for j in range(pol.degree() + 1)))
        coeffs = [[int(pol[j] * denominator) for j in range(pol.degree() + 1)] for pol in pols]
        content = gcd(*(c for pol in coeffs for c in pol))
        coeffs = [[c // content for c in pol] for pol in coeffs]
        degree = max(len(pol) - 1 - weights[k] for k, pol in enumerate(coeffs) if pol)
        for shift in range(cutoff - degree + 1):
            vec = [0] * len(slots)
            for k, pol in enumerate(coeffs):
                for j, coeff in enumerate(pol):
                    vec[positions[j + shift, k]] = coeff
            generators.append(vec)
    require(generators, 'this cutoff exposes no kernel rows')
    initial = fmpz_mat(generators)
    rank = initial.nrows()
    require(initial.rank() == rank, 'dependent graph kernel generators')
    hermite = initial.transpose().hnf()
    active = [[hermite[i, j] for j in range(rank)] for i in range(hermite.nrows())
              if any(hermite[i, j] for j in range(rank))]
    basis = fmpz_mat(active).transpose()
    saturated = fmpq_mat(basis).solve(fmpq_mat(initial))
    require(all(saturated[i, j].denominator == 1 for i in range(rank) for j in range(len(slots))),
            'column-image saturation lost integrality')
    integral = fmpz_mat([[int(saturated[i, j]) for j in range(len(slots))] for i in range(rank)])
    require(index(integral) == 1, 'coefficient lattice is not primitive')
    constraints = nmod_mat(n * (max(caps) + max(map(max, exponent)) + 1), len(slots), 1000003)
    for col, (j, k) in enumerate(slots):
        for a in range(n):
            constraints[(j + exponent[a][k]) * n + a, col] = 1
    require(constraints.rank() == len(slots) - rank, 'bounded coefficient space is not complete')
    reduced = integral.lll()
    result = []
    for i in range(rank):
        coeffs = [[int(reduced[i, positions[j, k]]) for j in range(caps[k] + 1)] for k in range(width)]
        for pol in coeffs:
            while pol and not pol[-1]:
                pol.pop()
        polys = list(map(fmpq_poly, coeffs))
        require(all(not sum(indeterminate ** exponent[a][k] * polys[k] for k in range(width))
                    for a in range(n)), 'final exact polynomial kernel identity')
        result.append(coeffs)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--n', type=int, required=True)
    parser.add_argument('--label', required=True, help='zero, ones, left, right, near_right, struct, TM, expensive, or maskN')
    parser.add_argument('--cutoff', type=int, required=True)
    parser.add_argument('--unweighted', action='store_true')
    parser.add_argument('--seconds', type=float, default=300)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    require(not args.output.exists(), 'output must be a new explicit working file')
    sys.set_int_max_str_digits(0)
    bits = word(args.n, args.label)
    basis = construct(args.n, bits, args.cutoff, not args.unweighted, args.seconds)
    payload = dict(n=args.n, label=args.label, prefix=bits, cutoff=args.cutoff,
                   weighted=not args.unweighted, basis=basis)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, separators=(',', ':')) + '\n')
    print(f'Wrote a proposed complete rank-{len(basis)} coefficient basis; evaluate and verify it before retention.')


if __name__ == '__main__':
    main()
