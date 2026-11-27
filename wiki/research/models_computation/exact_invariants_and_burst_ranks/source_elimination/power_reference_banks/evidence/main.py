"""Exact author evidence for power-reference banks and first-integer entry.

Default runs all complete checks: the small ordinary kernel and reverse cut,
the fixed input's first-integer panel, complete terminal and periodic repairs,
the explicitly bounded joint-wait test, same-count guard codebook, and adaptive
and positive-rational reference tests. Arithmetic is Python integers/Fraction.
The fixed input, prior paid calibration and compiler are declared sibling
evidence dependencies; all paths resolve from this file. Generated panels are
recomputed before their consumers, never accepted from a prior success cache.
Runtime is several minutes under 2 GiB; exact measured scope is on the owner.
No Lean, external program, network service, or giant actual orbit is required.
These checks support written finite reductions, not independent review or C.
"""
import json
import subprocess
import sys
from pathlib import Path
from tools import Checker,evidence_parser

HERE=Path(__file__).resolve().parent
OUT=HERE/'output'

def main():
    parser=evidence_parser(__doc__,quick=False)
    parser.add_argument('--group',choices=('core','entry','repairs','guards','all'),default='all')
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker=Checker()
    optimized=['-O'] if sys.flags.optimize else []
    jobs=[]
    if args.group in ('core','all'):
        jobs += [('reference_bank',[]),('core_checks',[]),('reference_escape',[])]
    if args.group in ('entry','repairs','all'):
        jobs += [('integer_heads',[]),('press_checks',[])]
    if args.group in ('repairs','all'):
        jobs += [('rational_reference',[]),('head_terminal',[]),('fractional_entry',[]),
                 ('periodic_terminal',[]),('paired_extension',[]),('joint_waits',[])]
    if args.group in ('guards','all'):
        jobs += [('guard_code',['24','16']),('adaptive_reference',['6','7','8','10','11','12','13'])]
    for name,argv in jobs:
        with (OUT/(name+'.log')).open('w') as log:
            result=subprocess.run([sys.executable,*optimized,str(HERE/'util'/(name+'.py')),*argv],
                                  stdout=log,stderr=subprocess.STDOUT)
        checker.check(name+' exact obligations',result.returncode==0,
                      'full transcript: '+str(OUT/(name+'.log')) if result.returncode else '')
        if result.returncode:
            return checker.finish()
    def read(name):return json.loads((OUT/(name+'.json')).read_text())
    if args.group in ('core','all'):
        r=read('reference_bank')
        checker.check('complete positive-reference kernel',r['maxval']==638468 and
                      [(x['p'],x['s'],x['c'],x['q'],x['l'],x['o']) for x in r['hits']]==[(1,0,2,2031,9,7)])
        e=read('reference_escape')
        checker.check('coherent root and completed finite bank',e['root']==28916742224 and
                      e['bank']['status']=='complete_budget' and not e['bank']['hits'])
    if args.group in ('entry','repairs','all'):
        r=read('integer_heads')
        checker.check('complete fixed head panel',len(r['rows'])==21 and
                      sum(x['admits_first_fraction'] for x in r['rows'])==10 and r['target_count']==576)
    if args.group in ('repairs','all'):
        for name in ('head_terminal','fractional_entry','periodic_terminal'):
            r=read(name)
            checker.check(name+' all-parameter closures',all(x['complete'] and not x['payers'] for x in r['rows']))
        r=read('rational_reference')
        checker.check('complete positive denominator panel',r['inputs']==162604 and
                      r['compatible_hits']==159 and '7' not in r['by_first_mismatch_depth'] and not r['usable_hits'])
        r=read('joint_waits')
        checker.check('bounded joint-wait nonhit only',len(r['rows'])==256 and not r['payers'])
        r=read('paired_extension')
        checker.check('matched-clock scope and paid calibration',r['hard']['checked']==32768 and
                      not r['hard']['contacts'] and r['calibration']['contacts'][0]['r']==7359)
    if args.group in ('guards','all'):
        r=read('code_24_16')['summary']
        checker.check('complete same-count codebook',r['words']==735471 and r['covered_classes']==1882 and r['hard_word'] is None)
        for k in (6,7,8,10,11,12,13):
            checker.check('adaptive reference '+str(k),not read('adaptive_ref_'+str(k))['usable_hits'])
    return checker.finish()

if __name__=='__main__':sys.exit(main())
