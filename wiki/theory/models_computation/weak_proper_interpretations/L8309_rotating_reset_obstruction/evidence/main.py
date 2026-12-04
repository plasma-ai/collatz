"""Exact algebra and literal carries for the rotating-reset obstruction."""

import sympy as sp

from tools import Checker, evidence_parser


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    check = Checker(quiet=True)
    a = sp.Symbol('a', real=True)
    t = sp.Symbol('t')
    zero = sp.Matrix([[1, -1, 0], [0, a, -1], [a - 1, 1 - a, 0]])
    nil = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    one = sp.eye(3) + nil

    def product(word):
        result = sp.eye(3)
        for bit in word:
            result = (one if bit == '1' else zero) * result
        return result

    source = product('001')
    target = product('011')
    check.check('zero-map characteristic polynomial', sp.expand(
        zero.charpoly(t).as_expr() - t * (t*t - (a+1)*t + 1)) == 0)
    check.check('stable-source polynomial', sp.expand(
        source.charpoly(t).as_expr() - t * (t*t - (a+1)*t + a*(2-a))) == 0)
    check.check('target polynomial', sp.expand(
        target.charpoly(t).as_expr() - t * (t*t - 2*t - 3*a*a + 5*a - 1)) == 0)
    row = sp.Matrix([[0, 0, 1]])
    obs = sp.Matrix.vstack(row, row*target, row*target*target)
    check.check('every target eigenvector has nonzero last coordinate',
                sp.factor(obs.det()) == a*(a-1)**2)

    seed = sp.Matrix(sp.symbols('s0:3'))

    def initialized(k):
        return one**k*seed + sp.Matrix([sp.binomial(k, 3), sp.binomial(k, 2), k])

    prefixes = sp.Matrix.hstack(*[
        sp.Matrix.vstack(initialized(k), sp.ones(1, 1)) for k in (1, 3, 5, 7)])
    check.check('arbitrary-seed actual prefix affine span', sp.expand(prefixes.det()) == 64)
    v = sp.Matrix(sp.symbols('x y z'))
    check.check('three odd suffix powers span', sp.factor(
        sp.Matrix.hstack(one*v, one**3*v, one**5*v).det()) == -8*v[2]**3)
    check.check('rank-two image annihilator',
                sp.Matrix([[1-a, 0, 1]])*zero == sp.zeros(1, 3))

    exceptional_source = product('00011').subs(a, sp.Rational(2, 3))
    exceptional_target = product('01001').subs(a, sp.Rational(2, 3))
    check.check('exceptional source polynomial', sp.expand(
        exceptional_source.charpoly(t).as_expr() - t*(27*t*t-46*t+27)/27) == 0)
    check.check('exceptional target polynomial', sp.expand(
        exceptional_target.charpoly(t).as_expr() - t*(3*t-2)*(27*t-32)/81) == 0)
    eigenvector = sp.Matrix([-sp.Rational(11, 2), -sp.Rational(3, 2), 1])
    check.check('exceptional visible growing mode',
                exceptional_target*eigenvector == sp.Rational(32, 27)*eigenvector)

    checked = 0
    for block, output in (('001', '011'), ('00011', '01001')):
        base = 2**len(block)
        for length in (2, 4, 6):
            suffix = (2**length-4)//3
            out_suffix = 2**length-2
            for prefix in (3, 15, 63, 255):
                for repeats in range(1, 13):
                    repunit = (base**repeats-1)//(base-1)
                    m = ((prefix//3)*base**repeats + int(block, 2)*repunit)*2**length + suffix
                    target_n = (prefix*base**repeats + int(output, 2)*repunit)*2**length + out_suffix
                    check.check('actual positive native carry',
                                m >= 1 and 3*m+2 == target_n)
                    check.check('changed carry constant is rejected', 3*m+1 != target_n)
                    checked += 1
    check.check('declared carry coverage', checked == 288)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
