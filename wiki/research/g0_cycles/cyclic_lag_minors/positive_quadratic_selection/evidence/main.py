"""Replay positive quadratic certificates and the precise failed selector families.

Run from the repository root with uv run --no-sync python and this path.
Default and --quick execute the same thirteen finite domains, normally within
two minutes and four GiB. Exact integers and Fraction decide every mathematical
comparison; displayed logarithms and Fourier approximations decide nothing.
The universal arguments are on the claim pages, not inferred from finite tests.
All mathematical guards remain effective under Python -O. Outputs are disposable.
"""
from fractions import Fraction
from pathlib import Path
import json
import subprocess
import sys
import time
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
OUTPUT=HERE/'output'


def read(name):
    return json.loads((OUTPUT/(name+'.json')).read_text())


def main():
    evidence_parser(__doc__).parse_args()
    checker=Checker()
    OUTPUT.mkdir(exist_ok=True)
    legs=('exact_pairs','shortcut_pairs','mixed_pairs','global_even_pair',
          'logic_checks','board_tests','descent_graph','square_selector',
          'paid_squares','weighted_squares','precision_criterion',
          'content_controls','compact_replay')
    for name in legs:
        started=time.monotonic()
        command=[sys.executable,*(['-O'] if sys.flags.optimize else []),
                 str(HERE/'util'/(name+'.py'))]
        log=OUTPUT/(name+'.txt')
        with log.open('w') as stream:
            result=subprocess.run(command,stdout=stream,stderr=subprocess.STDOUT,check=False)
        checker.check(name,result.returncode==0,f'{time.monotonic()-started:.1f}s')
        if result.returncode:
            print(log.read_text()[-6000:])
            return checker.finish()
    pairs=read('shortcut_pairs')
    checker.check('all shortcut-pair strict counts',
                  [r['wins'] for r in pairs[:5]]==[3,1585,0,0,60])
    mixed=read('mixed_pairs')
    checker.check('complete local native coefficient decisions',
                  [(r['base_pairs'],r['native_coefficients_tested'],r['successes'])
                   for r in mixed[:2]]==[(315,4928,0),(315,5258,0)])
    glob=read('global_even_pair')
    checker.check('all actual even pairs with the fixed strongest odd pair',
                  [(r['even_states'],r['even_pairs'],r['tested'],r['wins'])
                   for r in glob]==[(179,15931,36332,0),(179,15931,36592,0)])
    logic=read('logic_checks')
    checker.check('nonminimal ordinary offset cycles without positive carries',
                  [len(r['cycles']) for r in logic['descent']]==[3,2]
                  and all(r['nonminimal_stuck'] for r in logic['descent']))
    checker.check('structural valuation cancellation witness',
                  logic['valuation_undercount']['word']==[1,2,5]
                  and logic['valuation_undercount']['actual']==2
                  and logic['valuation_undercount']['lower']==1)
    census=read('descent_graph')['summary']
    checker.check('full declared offset census',
                  (census['multi_cycle_totals'],census['ordered_pairs'],census['positive_carry_pairs'])
                  ==(36,618,304) and not census['c1_cycle_totals'])
    cases=read('descent_graph')['cases']
    nondegenerate=[r for r in cases if r['c']%(2**r['A']-3**r['K'])]
    checker.check('five nondegenerate offset total sets',
                  len(cases)-len(nondegenerate)==31 and sorted(
                      (r['c'],r['A'],r['K'],r['ncycles'],r['positive_edges']) for r in nondegenerate)
                  ==[(83,12,7,2,1),(95,11,5,3,2),(167,17,9,2,1),
                     (215,19,9,2,0),(233,13,8,15,105)])
    paid=read('paid_squares')
    checker.check('all five frozen rational sources have paid quadratic certificates',
                  len(paid)==5 and all(all(Fraction(b['ratio'])<1 for b in r['bounds']) for r in paid))
    upper=[Fraction(51,1000),Fraction(1,10**13),Fraction(94,125),
           Fraction(13,40),Fraction(347,10**6)]
    checker.check('filed rational upper bounds for sixteen bins',
                  all(Fraction(r['bounds'][0]['ratio'])<cap for r,cap in zip(paid,upper)))
    weighted=read('weighted_squares')
    checker.check('complete positive-weight counts at the first successful precisions',
                  [r['positive_solutions'] for r in weighted['sources'][0]['tests'][:3]]==[0,0,1]
                  and [r['positive_solutions'] for r in weighted['sources'][1]['tests'][:6]]
                  ==[0,0,0,0,7,15])
    precise=read('precision_criterion')
    checker.check('all native ordinary controls reject all precisions by content',
                  len(precise['controls'])==31 and all(Fraction(r['rho'])>=1 for r in precise['controls']))
    checker.check('charged eventual witnesses constructed',
                  [r['t'] for r in precise['sources']]==[1191,1202]
                  and all(Fraction(r['paid_ratio'])<1 for r in precise['sources']))
    checker.check('wide-interval nonintegrality is insufficient',
                  Fraction(precise['wide_interval']['rho'])==Fraction(49,36))
    local=read('content_controls')
    checker.check('large ordinary local paths preserve the norm floor',
                  len(local)==2 and all(int(r['ordinary_start'])>2**71
                  and r['all_local_states_distinct'] and r['actual_local_minimum_is_root']
                  and Fraction(r['local_native_norm'])>=1 for r in local))
    frozen=json.loads((HERE/'assets/compact_certificates.json').read_text())
    actual=read('compact_replay')
    checker.check('exact compact witness replay',len(frozen)==len(actual)==2
                  and all(all(got[k]==v for k,v in want.items())
                          for want,got in zip(frozen,actual)))
    checker.check('compact clearing restores ordinary floor',
                  all(Fraction(r['height_ratio'])<1 and Fraction(r['cleared_native_norm'])>=1
                      and r['cleared_divisor_unchanged'] for r in actual))
    checker.check('filed compact and affine upper bounds',
                  Fraction(actual[1]['height_ratio'])<Fraction(27,200)
                  and all(Fraction(h)<cap for h,cap in zip(
                      precise['linear_repair']['paid_heights'],[Fraction(57,1000),Fraction(153,250)])))
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
