"""Exact finite m14 tail-cone exclusion using integer linear arithmetic.

This trusts Z3's UNSAT result at author computational standing. It is not an
independently checked proof object. Unknown or exhausted limits fail.
"""
import math
from fractions import Fraction as Q

import z3

from .common import ASSETS, need
from .lattice import Source, lll, normal_basis
from .literal_words import literal
from .pd_density import bursts
from .positive_cones import coordinates, evaluate


def main():
    word, _, _, _ = bursts(5)
    c = literal(word)
    m = 14
    basis = lll(normal_basis(Source(c, None), m), m)
    need(len(basis) == m, 'entire rank-fourteen saturated normal basis')
    mass = evaluate(c[:m - 1])
    deposits = sum(bool(v) for v in c[:2 * m - 2])
    allowance = (1 + mass)**2 * Q(4, 3)**deposits
    need(mass == Q(199936, 531441) and deposits == 8, 'exact finite P10 endpoint inputs')
    x = [z3.Int('x' + str(i)) for i in range(len(basis))]
    co = [sum(x[i] * basis[i][j][a] for i in range(len(basis)))
          for j in range(3) for a in range(m)]
    weight = sum(z3.If(v >= 0, v, -v) * 2**(k % m) * 3**(m - 1 - k % m)
                 for k, v in enumerate(co))
    points = [coordinates(A, mass) for A in basis]
    denominator = math.lcm(*(v.denominator for row in points for v in row))
    point = [sum(x[i] * int(points[i][j] * denominator) for i in range(len(basis)))
             for j in range(3)]
    s = z3.Solver()
    s.set(timeout=120000)
    s.add(*(v >= 0 for v in point))
    s.add(sum(point) >= 1)
    bound = allowance * 3**(m - 1)
    s.add(weight <= bound.numerator // bound.denominator)
    recorded = z3.parse_smt2_file(str(ASSETS / 'tail_cone_allowance.smt2'))
    expected = s.assertions()
    need(len(recorded) == len(expected) and all(z3.simplify(a).eq(z3.simplify(b)) for a, b in zip(recorded, expected)), 'retained SMT constraints equal the complete reconstructed integer problem')
    result = s.check()
    need(result == z3.unsat, 'full tail cone is infeasible within the finite allowance: ' + str(result))
    print('m14 entire tail-cone allowance: UNSAT (author solver evidence)')
