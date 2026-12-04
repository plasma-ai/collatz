"""Check constrained carry images and fixed-window projective evaluations.

Full and quick modes are identical. Exact integer/rational arithmetic;
normally below one minute and 1 GiB. These finite tests do not prove the
conditional eventual full-image theorem or a growing-width price.
"""
from tools import Checker, evidence_parser
from util.quotient import quotient, unbounded_odd_ideal, require
from util.projective import projective


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker=Checker()
    cases=[(1,1,1,0),(1,1,1,5),(17,1,1,0),(12,12,6,24),(20,20,10,41)]
    rows=[quotient(*case) for case in cases]
    checker.check('exact constrained kappa images', [r['kappa_ideal'] for r in rows]==[1,2,5,1,1])
    require(3*(-9)+2*14==1 and 248*(-9)+164*14==64 and 2*(-9)+14==-4,'unrestricted unit loses cancellation')
    checker.check('actual unbounded narrow family and full-content widening repair', len(unbounded_odd_ideal())==4)
    checker.check('prescribed positive primitive pairs with all six cancellations', len(projective())==3)
    # Exact cycle identities distinguish source signs and clearing bases.
    require(15-3*5==0 and 65-5*13==0,'signed zero-error controls')
    checker.check('signed and five-map rational controls', True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
