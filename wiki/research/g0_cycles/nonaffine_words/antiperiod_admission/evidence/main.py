"""Replay antiperiod admission, exact coalescence and the finite basin bank.

Run from the repository root with uv run --no-sync python PATH.
All acceptance arithmetic is integral or Fraction-based. The default run
checks the full declared domain, including the 31202-letter native control.
The logarithmic lower bound and infinite constructions are written proofs,
not certified by this executable. Only disposable output/ is written.
"""
from pathlib import Path
import json
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))

import arithmetic
import basin
import construction
import reanchoring
from words import carry, conductor, decode, need, phases, step


def half_counterexample():
    U, V = (1,1,3,2,1,3), (5,1,1,1,1,2)
    cu, cv = carry(U), carry(V)
    H, E = 2**11-3**6, 2**11+3**6
    need((cu,cv,H,E) == (1441,6995,1319,2777), 'half counterexample constants')
    need(cv-cu == 2*E and conductor(U+V) == H, 'full E but not H cancellation')
    need((cu+cv)//4 == 2109 and (cu+cv)%8 == 4, 'complete normalization')
    need(decode(2109,6,11) is None, 'literal half decoder failure')
    c,k,a = 2109,6,11
    letters=[]
    while k>1:
        z=c-3**(k-1)
        e=(z & -z).bit_length()-1
        letters.append(e)
        c,k,a=z//2**e,k-1,a-e
    need((letters,c,a) == ([1,2,1,2,1],9,4), 'terminal residual is not 1')
    X=phases(U+V,H)
    need(X == [5537,8965,14107,5455,4421,7291,2899,313,1129,2353,4189,6943],
         'whole primitive native source')
    z=2109
    for y in (3823,3197,5455):
        z=step(z,H)[0]
        need(z == y, 'literal folded transient')
    return {'U':U,'V':V,'forcing':H,'phases':X}


def basin_check():
    result=basin.first_tests()
    rows=result['basin']
    expected=[(0,0),(0,0),(0,0),(1,2101),(0,0),(14,518),
              (0,0),(14,518),(1,22),(0,0),(111,9293),(90,8018)]
    need(len(rows) == len(expected), 'complete twelve-source domain')
    for row,counts in zip(rows,expected):
        actual=tuple(row[b]['counts'].get('lower_nonconstant',0) for b in ('eight','wide'))
        need(actual == counts, 'declared lower-rank slot counts')
        need(sum(row['eight']['counts'].values()) == 8*len(row['source']),
             'all eight-state anchor slots')
        need(sum(row['wide']['counts'].values()) == 384*len(row['source']),
             'all wider-bank anchor slots')
    witness=rows[3]['eight']['witnesses']['lower_nonconstant']
    need((witness['anchor'],witness['seed'],witness['trace']['preperiod']) ==
         (615954425,1234337159,922), 'large-prime exact useful return')
    need(witness['trace']['word'] == [2,1,2,1,1,4,2,2,1,1,1,1,1,1,3]
         and max(witness['trace']['values']) == 335727089,
         'large-prime literal target and original-rank maximum')
    return result


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    out=HERE/'output'
    out.mkdir(exist_ok=True)
    checker=Checker()
    jobs=[('full half-factor counterexample',half_counterexample),
          ('signed seeds and all finite controls',basin_check),
          ('anti-state rows and single-loop witnesses',construction.run),
          ('whole-word reanchoring',reanchoring.run),
          ('admission quotient and many-loop repair',arithmetic.run)]
    for name,job in jobs:
        started=time.monotonic()
        try:
            result=job()
        except Exception as error:
            checker.check(name,False,str(error))
            return checker.finish()
        checker.check(name,True)
        (out/(job.__module__+'_'+job.__name__+'.json')).write_text(
            json.dumps(result,indent=2)+'\n')
        print(f'{name}: {time.monotonic()-started:.1f}s',flush=True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
