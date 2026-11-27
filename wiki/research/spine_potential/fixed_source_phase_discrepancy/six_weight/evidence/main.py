"""Exact evidence for six-weight phases, source cuts and matching bounds.

Run from the repository root with Python -O. NumPy and the tools harness
are the only non-standard-library dependencies. All comparisons use integers
or Fractions. No solver is invoked. Both default and --quick retain the full
declared domain: all six-weight and smoothed maximum windows through depth
22; direct positive-source reconstruction through depth 7; phase identities
through depth 9; matching depths 8,10,12; finite source-cut bounds and the
three retained head certificates. This certifies no all-depth head estimate.
Expected runtime is under five minutes on a contemporary workstation.
"""

import json
from fractions import Fraction as Q
from pathlib import Path
import sys
import time

from tools import Checker, evidence_parser
from util import phase, four_weight, controls, capacity, matching, local_dual
from util.certificates import formal_profile, finite_dual, head_certificate
from util.primitives import prefix, word_hinge, word_child_hinge


ASSETS=Path(__file__).resolve().parent/'assets'
checker=Checker(quiet=True)


def need(ok,label):
    if not checker.check(label,bool(ok)):
        raise ValueError(label)


def run():
    need(7**22<2**63,'six-weight int64 profile bound')
    data=phase.run()
    ratios=[Q(r['ratio']) for r in data['rows']]
    need(max(ratios)==Q(47,162),'all six-weight windows through depth 22')
    bad=next(r for r in data['rows'] if r['n']==16 and r['h']==14)
    need(Q(bad['ratio'])>Q(bad['bulk_ratio']),'signed phase can exceed the bulk')
    four=four_weight.run()
    need(max(Q(r['Kmax'],r['denominator']) for r in four['rows'])==Q(55,144),
         'all smoothed maximum windows through depth 22')
    bad=next(r for r in four['rows'] if r['n']==3 and r['h']==3)
    need(Q(bad['Ksum'],bad['denominator'])==Q(451,864),
         'linear four-weight smoothing fails')
    controls.scalar_fakes()
    need(controls.progressions()>3000,'Bernoulli formula includes every positive zero lift')
    samples,moving=controls.controls_and_sources()
    minus=next(r for r in samples if r['a']==3 and r['c']==-1)
    five=next(r for r in samples if r['a']==5)
    need(minus['first_half_bit_failure']['n']==31,'minus cycle defeats the half-bit bound')
    need(five['first_half_bit_failure']['n']==33,'finite five-map control fails the half-bit bound')
    for n in range(1,11):
        for r,q,o,m in matching.labelled_words(n):
            need(prefix(m,n)==(r,o),'positive source label and trajectory')
    words=phase.word_phases(7)
    words.remove((728,729,6)); words.append((13,729,6))
    for h,j,A,_ in phase.win(7):
        R=Q(A,128)
        need(2*sum((word_hinge(*w,R) for w in words),Q(0))<R*6**h,
             'one-word displacement preserves parent windows')
    R=Q(4*3**7,256)
    need(sum((word_child_hinge(*w,R) for w in words),Q(0))/(R*6**7)
         ==Q(185130739,306110016),'one-word displacement breaks propagation')
    for item in json.loads((ASSETS/'formal_profiles.json').read_text()):
        ratio=formal_profile(item)
        need(ratio>1,f"joint formal counterexample at suffix depth {item['suffix']}")
    for item in json.loads((ASSETS/'finite_duals.json').read_text()):
        need(finite_dual(item)<Q(1,2),'finite dual with every residual paid')
    print('Phase, formal-profile and dual checks passed.',flush=True)
    regular=[]
    for n in (3,4,5,6,7,8,9,10,13,16,18):
        regular.extend(capacity.run(n))
    need(all(r['passes'] for r in regular),'ordered full-capacity first tests')
    unpaid=next(r for r in regular if r['n']==3 and r['h']==4)
    need(Q(unpaid['unrestricted'])==Q(26761,34992),'unrestricted seven-fold estimator fails')
    for n in (7,8,10,13,16):
        need(all(r['passes'] for r in capacity.run(n,causal=True)),
             'causal source-quota first tests')
    for n in (8,10,12):
        rows=matching.run(n)
        need(all(r['passes'] for r in rows),'height-compatible matching first tests')
    for n in (3,4,5,6,7,8,10,12):
        need(all(r['passes'] for r in local_dual.run(n)),
             'local source price first tests')
    need(6**5>3**8 and 108*256<9*3125,'source-tail analytic constants')
    for item in json.loads((ASSETS/'head_cuts.json').read_text()):
        total=head_certificate(item)
        need(total<Q(264,1000),'rounded head cuts plus the infinite-source tail')
        print(f"Head certificate n={item['n']}, h={item['h']}: {total}",flush=True)


def main():
    evidence_parser(__doc__).parse_args()
    started=time.monotonic()
    print('FULL DECLARED FINITE COVERAGE',flush=True)
    try:
        run()
    except Exception as error:
        checker.check('completed all declared evidence',False,str(error))
        print(f'Evidence failed: {error}',flush=True)
    print(f'Elapsed seconds: {time.monotonic()-started:.2f}',flush=True)
    return checker.finish()


if __name__=='__main__':
    sys.exit(main())
