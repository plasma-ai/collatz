"""Exact reference moments, signed source fibres and periodic controls.

Run from the repository root with uv run --no-sync python and this path.
Allow one minute and 2 GiB, one thread. Default and --quick have identical
coverage: all 630 word/parameter cells through length six, four fixed-source
collision witnesses, seven signed-cycle cuts and the switch indicators.
No finite check is offered as an all-level H1 theorem. Nothing is written.
"""
from fractions import Fraction as F
from itertools import product
import json
from pathlib import Path
import sys

from tools import evidence_parser

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/'util'))
import residual_model as c
from residual_model import checker,require
from source_relations import relation_report


def main():
    evidence_parser(__doc__).parse_args()
    cells=0
    for a,toll in [(3,1),(3,-1),(5,1),(5,-1),(9,1)]:
        for length in range(1,7):
            for word in product((0,1),repeat=length):
                W=c.formal_skeleton(word,a,toll)
                square=c.quadratic_square(W)
                exact=sum(v*v for v in square.values())
                B=len(c.blocks(word))
                require(exact==c.universal_formula(word),'complete quadratic fourth moment')
                require(exact<=72*B*B-36*B,'sharp reference bound')
                if B==length:require(exact==72*B*B-36*B,'singleton sharpness')
                cells+=1
    require(cells==630,'all prescribed word and parameter cells')
    cases=json.loads((HERE/'assets/source_relations.json').read_text())
    require([(r['n'],r['N']) for r in cases]==[(9,11),(27,20),(123,32),(5,24)],
            'required source collision witnesses')
    for row in cases:
        actual=relation_report(row['n'],row['N'],row['a'],row['c'])
        require(actual==row,'signed weights, multiplicities and primitive equations')
    for m in [1,2,3,4,8,12,20]:
        xs=c.orbit(5,3,-1,3*m)
        Q,W=c.direct_pair(xs,3,-1)
        s2=c.dot(c.multiply(W,W),c.multiply(W,W))
        ref=c.universal_formula([x%2 for x in xs])
        require(s2==112*m**3+56*m,'signed-cycle actual fourth moment')
        require(ref==240*m*m-72*m,'signed-cycle reference fourth moment')
        require(s2-ref==16*m*(m-1)*(7*m-8),'signed-cycle excess polynomial')
        report=relation_report(5,3*m,3,-1)
        require(all(r['coefficients']==[0,1,-5] for r in report['profiles']),
                'one primitive equation with growing weighted multiplicity')
    switches=0
    for a,toll in [(3,1),(3,-1),(5,1),(5,-1),(9,1)]:
        for n in range(1,41):
            xs=c.orbit(n,a,toll,129)
            zs=[c.zval(x,a,toll) for x in xs]
            if min(zs)<=0:
                require((a,toll)==(3,-1) and 1 in xs,'excluded bounded signed fixed point')
                continue
            for t in range(128):
                rho=(zs[t]&-zs[t]).bit_length()-1
                require((rho==1)==(xs[t]%2!=xs[t+1]%2),'exact parity-switch specialization')
                switches+=1
    require(switches==23552,'all nonzero-mark switch transitions')
    print('Reference moment formula, signed multiplicities and cycle/switch controls passed.')
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
