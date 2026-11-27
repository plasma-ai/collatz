"""Finite Hermite representative and height tests in a permutation-term lattice."""

import json
from itertools import permutations
from math import gcd
from pathlib import Path

from flint import fmpz_mat, fmpz_poly, nmod_mat

from tools import Checker, evidence_parser


def valuation(value, prime):
    value = abs(int(value))
    if not value:
        raise ArithmeticError('finite valuation requested at zero')
    exponent = 0
    while value % prime == 0:
        value //= prime
        exponent += 1
    return exponent


def tape(length, checker):
    beta = [1]
    for m in range(1, (length+1)//2+1):
        for start, signed in ((1, False), (2, True)):
            for bit in (0, 1):
                trial = beta+[bit]
                matrix = [[(2*trial[start+i+j]-1 if signed else trial[start+i+j]) % 3
                           for j in range(m)] for i in range(m)]
                if nmod_mat(matrix, 3).det():
                    beta = trial
                    break
            else:
                raise ArithmeticError('binary extension failed in the finite domain')
            checker.check(f'finite binary extension m={m},signed={signed}',
                          bool(nmod_mat(matrix, 3).det()))
    bits = [0]+[1-b for b in beta[1:]]
    depths = [4*j+5+b for j, b in enumerate(bits)]
    S, T, E = [0], [0], [0]
    for j in range(len(depths)-1):
        S.append(S[-1]+depths[j])
        T.append(T[-1]+1+depths[j+1])
        E.append(3**depths[j]*E[-1]+2**T[-2])
    return beta, depths, S, T, E


def hermite_basis(rows, checker):
    current = []
    for start in range(0, len(rows), 24):
        matrix = fmpz_mat(current+rows[start:start+24])
        hermite, transform = matrix.hnf(transform=True)
        checker.check('exact unimodular Hermite step',
                      transform*matrix == hermite and abs(transform.det()) == 1)
        current = [[int(hermite[i, j]) for j in range(hermite.ncols())]
                   for i in range(hermite.nrows()) if any(hermite[i, j] for j in range(hermite.ncols()))]
    return current


def evaluate(row, value, modulus):
    result = 0
    for coefficient in reversed(row):
        result = (result*value+coefficient) % modulus
    return result


def run(n, checker):
    beta, depths, S, T, E = tape(2*n+10, checker)
    Z = [j*(j-1)//2 for j in range(2*n-1)]
    W = [t+z for t, z in zip(T, Z)]
    rows, seen, costs, jet_costs = [], set(), [], []
    for permutation in permutations(range(n)):
        signature = tuple(sorted(i+permutation[i] for i in range(n)))
        if signature in seen:
            continue
        seen.add(signature)
        weight = sum(Z[j] for j in signature)-n*Z[n-1]
        checker.check('integral term weight', weight >= 0)
        costs.append(weight+sum(T[j] for j in signature))
        jet_costs.extend(costs[-1]-T[j] for j in signature)
        polynomial = fmpz_poly(1)
        for j in signature:
            polynomial *= fmpz_poly([E[j], 3**S[j]])
        polynomial *= 1 << weight
        rows.append([int(polynomial[k]) for k in range(n+1)])
    V, J, m = n*T[n-1], min(jet_costs), n-1
    formula = min(Z[s]+(m-abs(s-m))*W[m]+abs(s-m)*W[m-(1 if s > m else -1)]-n*Z[m]
                  if s != m else Z[m]+m*W[m]-n*Z[m] for s in range(2*n-1))
    checker.check(f'exact finite value budget n={n}', min(costs) == V)
    checker.check(f'exact finite cofactor budget n={n}', formula == J)
    modulus = 1 << T[-1]
    rho = -E[-1]*pow(3**S[-1], -1, modulus) % modulus
    checker.check(f'odd compatible bank n={n}', rho % 2 == 1 and T[-1] > V+64)
    results = []
    for reverse in (False, True):
        basis = hermite_basis([list(reversed(row)) if reverse else row for row in rows], checker)
        if reverse:
            basis = [list(reversed(row)) for row in basis]
        checker.check(f'finite full rank n={n},reverse={reverse}', len(basis) == n+1)
        statistics = []
        for row in basis:
            content = gcd(*row)
            primitive = [x//content for x in row]
            while not primitive[-1]:
                primitive.pop()
            removed = next(k for k, c in enumerate(primitive) if c)
            stripped = primitive[removed:]
            norm = sum(abs(c) for c in stripped)
            v, j = V-valuation(content, 2), J-valuation(content, 2)
            root_escape = stripped[0] % 3 != 0 and not any(c % 3 for c in stripped[1:])
            derivative = [k*stripped[k] for k in range(1, len(stripped))]
            jet_escape = all(evaluate(stripped, x, 3) or evaluate(derivative, x, 3) for x in range(3))
            checker.check('finite first-jet residue escape', bool(jet_escape))
            for coefficients, bound in ((stripped, v), (derivative, j)):
                checker.check('same-bank normalized divisibility',
                              bound <= 0 or evaluate(coefficients, rho, modulus) % (1 << bound) == 0)
            threshold = j if reverse else v
            checker.check('exact finite height failure', threshold < 0 or norm > 1 << threshold)
            statistics.append(dict(removed_x_power=removed, coefficients=stripped, norm_bits=norm.bit_length(),
                                   value_budget=v, jet_budget=j, mod3=[c % 3 for c in stripped],
                                   root_escape=root_escape, jet_escape=bool(jet_escape)))
        results.append(dict(reverse_columns=reverse, rows=statistics))
    return dict(n=n, beta=beta, depths=depths, S=S, T=T, E=E, Z=Z, V=V, J=J, bases=results)


def main():
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--output', type=Path, help='Optional disposable exact input and row table')
    args = parser.parse_args()
    checker = Checker(quiet=True)
    results = []
    for n in range(3, 8):
        result = run(n, checker)
        results.append(result)
        print(f'n={n}: V={result["V"]}, J={result["J"]}; both Hermite choices checked', flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(results, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
