"""Exact author evidence for native lifts, finite fibers and continuation covers.

Default checks all mathematical panels, including the complete negative fibers
at cuts32768 and131072, plus two explicitly heuristic construction searches.
Python integers/Fraction and installed gmpy2 supply exact arithmetic. Expected
runtime is several minutes and memory below2GiB. No giant source is expanded.
The optional --scalar cross-check additionally compiles a retained C++ checker;
it is not required by the Python avoidance proof. --quick skips the long
131072 fiber and both heuristic searches and reports that reduced scope.
No part supplies an independent review, an all-source payer or a Collatz proof.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
OUT=HERE/'output'


def main():
    parser=evidence_parser(__doc__,quick=True)
    parser.add_argument('--group',choices=('all','joint','fibers','covers','searches'),default='all')
    parser.add_argument('--scalar',action='store_true',help='also compile and run the optional scalar C++ cross-check')
    args=parser.parse_args()
    OUT.mkdir(exist_ok=True)
    checker=Checker()
    sys.path.insert(0,str(HERE/'util'))
    from lift_core import N
    checker.check('later-factorization scale for the stated corollary',N>=3*63928+8*131072+10)
    optimized=['-O'] if sys.flags.optimize else []
    jobs=[]
    if args.group in ('all','joint'):
        jobs += [('one_block_closure',[]),('first_tests',[]),('first_cutoff',[]),('envelope_controls',[]),('moving_roots',[])]
    if args.group in ('all','fibers'):
        jobs += [('later_fiber',['--cut','7359','--calibration','--block','16']),
                 ('later_fiber',['--cut','32768','--block','18','--audit-only']),
                 ('later_fiber',['--cut','32768','--block','18'])]
        if not args.quick:
            jobs += [('later_fiber',['--cut','131072','--block','20','--audit-only']),
                     ('later_fiber',['--cut','131072','--block','20'])]
    if args.group in ('all','covers'):
        jobs += [('frontier_probe',[]),('interval_avoidance',[]),('cover_controls',[]),('affine_cover',[])]
    if args.group in ('all','searches') and not args.quick:
        jobs += [('variable_words',['--width','3000','--evens','100']),
                 ('bank_beam',['--width','20000','--evens','100','--shadow','8'])]
    if args.scalar:
        compiler=shutil.which('clang++') or shutil.which('c++')
        checker.check('optional scalar compiler available',compiler is not None)
        if compiler is None:return checker.finish()
        result=subprocess.run([compiler,'-O3','-std=c++17',str(HERE/'assets/avoid_frontier.cpp'),'-o',str(OUT/'avoid_frontier')],capture_output=True,text=True)
        checker.check('optional scalar checker compiled',result.returncode==0,result.stderr if result.returncode else '')
        if result.returncode:return checker.finish()
        jobs.append(('run_avoidance',[]))
    for number,(name,argv) in enumerate(jobs):
        print('checking '+name+' '+' '.join(argv),flush=True)
        log_path=OUT/(str(number)+'_'+name+'.log')
        with log_path.open('w') as log:
            result=subprocess.run([sys.executable,*optimized,str(HERE/'util'/(name+'.py')),*argv],stdout=log,stderr=subprocess.STDOUT)
        checker.check(name+' exact execution',result.returncode==0,str(log_path) if result.returncode else '')
        if result.returncode:return checker.finish()
    def read(name):return json.loads((OUT/(name+'.json')).read_text())
    if args.group in ('all','joint'):
        r=read('one_block_closure')
        checker.check('held one-block premise replayed at the actual entry',r['complete'] and r['a_ge_N'] and r['previous_a_lt_N'] and all(row['price_comparison']>=0 for row in r['candidate_rows']))
        r=read('first_tests')
        checker.check('complete stated lift panel',r['first_interruptions']==24 and r['nonminimal_first_interruptions']==21 and r['second_endings']==256 and not r['payers'])
        r=read('first_cutoff')
        checker.check('first root crosses the proved price envelope at4703',r['cutoff_v']==4703 and r['a_ge_2N'] and r['previous_a_lt_2N'])
    if args.group in ('all','fibers'):
        r=read('later_fiber_cal_7359')
        checker.check('separate paying calibration',r['hit']['shift']==-1 and r['source_odds']==3644 and r['hit']['donor_odds']==3645)
        for cut,odds,evens in [(32768,18065,14703)]+([] if args.quick else [(131072,67173,63899)]):
            r=read('later_fiber_'+str(cut))
            checker.check('complete negative fiber at'+str(cut),r['source_odds']==odds and r['source_evens']==evens and r['negative_counts_tested']==evens and r['complete_negative_fiber'] and r['hit'] is None)
    if args.group in ('all','covers'):
        sys.path.insert(0,str(HERE/'util'))
        from frontier_probe import layer_at,prune,replay
        fixture=json.loads((HERE/'assets/frontier_fixture.json').read_text())
        z=fixture['source']
        frontier=layer_at(z,fixture['cut'])
        kept=prune(frontier,1,fixture['width'])
        checker.check('exact retained fixture and source identity',z==(235*3**17-1)//512 and fixture['residue_modulus']==3 and len(frontier)==15 and sorted(kept)==fixture['retained'])
        checker.check('native full-price payer through discarded state',replay(z,fixture['inverse_payer_word'])==fixture['payer']<z and replay(z,fixture['inverse_payer_word'][:8]) not in kept)
        r=read('interval_avoidance')
        checker.check('all smaller ordinary originals covered',r['outcome']=='all_avoid' and r['exclusive_bound']==z and r['covered']==z-1)
        r=read('cover_controls')
        checker.check('no cheaper inverse head before the cut',min(r['prefix_minima'])==z and r['first_inverse_payer_clock']==22)
        r=read('affine_cover')
        checker.check('actual-source complete frontier scopes',[p['frontier_count'] for p in r['panels']]==[11,35,111,346] and all(p['full_minimum']['original_price_comparison']==1 for p in r['panels']))
        checker.check('bounded-depth precision preserves every tested profile',all(t['first_exact_depth_failure'] is None and t['kept']==p['frontier_count'] for p in r['panels'] for t in p['tests'] if t['digits']==16))
    if args.scalar:
        r=read('run_avoidance')['result']
        checker.check('optional scalar all-depth exclusion agrees',r['outcome']=='all_avoid' and r['checked_starts']==59273316)
    if args.quick:print('REDUCED COVERAGE: no131072 fiber or heuristic searches.',flush=True)
    return checker.finish()


if __name__=='__main__':sys.exit(main())
