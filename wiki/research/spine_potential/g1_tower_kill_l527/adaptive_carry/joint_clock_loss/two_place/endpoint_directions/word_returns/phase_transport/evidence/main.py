"""Exact phase and terminal-price controls; full mode includes both center scans.

Quick mode omits the complete center cover and the two fresh-center scans.
No finite check supplies an infinite integer history or cofinal saving.
"""
from pathlib import Path
import contextlib
import io
import json
import runpy
import sys
import traceback
from tools import Checker, evidence_parser

def main():
    args=evidence_parser(__doc__).parse_args()
    here=Path(__file__).resolve().parent
    sys.path.insert(0,str(here/'util'))
    import local_checks as checks
    import phase_tests as phase
    import monotone
    verdict=Checker(quiet=True)
    try:
        counts,_=phase.replay()
        verdict.check('complete phase replay',counts==dict(integer_sources=94,edges=5002,grouped_pairs=13310))
        verdict.check('finite depth ramp',phase.crt_control()['x0']=='84947970392873344812214042134063')
        xs,bits=phase.orbit(7)
        verdict.check('seed seven remains admitted',xs[0]==7 and xs[-1]==1 and len(bits)>0)
        for name in ('monotone_0_1','monotone_1_1'):
            data=json.loads((here/'assets'/(name+'.json')).read_text())
            for row in data['rows']:
                if row.get('exhausted'):continue
                m,N,S,z,last=row['initial_M'],0,0,4,3
                for D,K,C,zin,zout,G,o,w in row['path']:
                    verdict.check(name+' input bank and floor',m>0 and zin==z and C**1000<=1<<(951*K))
                    top=3**D*m+C
                    verdict.check(name+' integer transition',top%(1<<K)==0 and K>=last+data['strict'])
                    m=top>>K;N+=K;S+=D;last=K;z=zout
                    verdict.check(name+' phase witness',monotone.phase(zin,D,K,C)==(zout,G,o,w))
                verdict.check(name+' complete path clock',N==row['N'] and S==row['S'])
        modules=['placed_bursts','repair_controls']
        if not args.quick:modules+=['phase_tests','press_terminal']
        for name in modules:
            before=checks.checks_performed
            print('running '+name,flush=True)
            capture=io.StringIO()
            with contextlib.redirect_stdout(capture):
                runpy.run_path(str(here/'util'/(name+'.py')),run_name='__main__')
            (checks.OUT/(name+'.txt')).write_text(capture.getvalue())
            verdict.check(name+' executed arithmetic',checks.checks_performed>before)
        controls=json.loads((checks.OUT/'repair_controls.json').read_text())
        verdict.check('four-edge exact counterexample',controls['plateau']['x0']=='15029586169307262975' and controls['plateau']['partitions_checked']==8 and not controls['plateau']['valid_strictly_increasing_clock_partitions'])
        if not args.quick:
            p=json.loads((checks.OUT/'phase_tests.json').read_text())
            cover=[s for row in p['controls'] for s in row['scans'] if row['model']['x0']=='33554431' and s['N']==249]
            verdict.check('complete potential-saving cover',len(cover)==1 and cover[0]['cells']==80096 and cover[0]['candidates']==525595 and cover[0]['cheap']==0 and cover[0]['all_divisors'])
            t=json.loads((checks.OUT/'press_terminal.json').read_text())
            verdict.check('terminal domains and exact exclusions',[(r['counts']['candidates'],r['counts']['formula_checks'],r['counts']['valuation_exceptions'],r['counts']['one_percent_savings']) for r in t]==[(2441,2441,0,160),(2671,2668,3,0),(206,205,1,0)])
            f=json.loads((checks.OUT/'press_refresh.json').read_text())
            verdict.check('joint-center finite domains',[(r['candidates'],r['one_percent_savings']) for r in f]==[(26786,84),(87234,0),(25387,0)])
            verdict.check('unit residual still pays both heights',abs(int(f[-1]['best']['Q']))==1 and not f[-1]['best']['finite_saving'])
        verdict.check('all exact guards',checks.checker.passed)
    except Exception:
        traceback.print_exc()
        verdict.check('exact evidence execution',False)
    return verdict.finish()

if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
