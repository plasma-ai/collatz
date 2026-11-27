"""Exact finite controls for all-cut prices and deep pd bursts.

Full mode checks two complete finite center covers, sampled same-source
convergents, fixed-source exceptional-cut paths, actual burst lifts, coupled
finite words, retained seeded paths, the departure box and two bounded beams.
Quick mode omits only the departure-box discovery and two cycle beams.
Integer/Fraction predicates certify every obligation; floats summarize/rank.
No finite test asserts an infinite orbit or cofinal arithmetic supplier.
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
    import probes
    verdict=Checker()
    for name,floor in [('seeded',False),('seeded_floor',True)]:
        rows=json.loads((here/'assets'/f'{name}.json').read_text())
        verdict.check(name+' complete supplied paths',len(rows)==6)
        for row in rows:
            got=probes.replay(int(row['M']),row['edges'],floor)
            verdict.check(name+' '+row['name'],all(got[k]==row[k] for k in ('M','m','k','N','S','edges')))
    modules=['deep_bursts','source_phase','cut_tradeoff','complete_cut']
    try:
        for name in modules:
            before=checks.checks_performed
            log=io.StringIO()
            print('running '+name,flush=True)
            with contextlib.redirect_stdout(log):
                runpy.run_path(str(here/'util'/f'{name}.py'),run_name='__main__')
            (checks.OUT/f'{name}.txt').write_text(log.getvalue())
            verdict.check(name+' exact guards',checks.checks_performed>before)
        if not args.quick:
            for name in ['departure','cycle_search']:
                print('running '+name,flush=True)
                log=io.StringIO()
                with contextlib.redirect_stdout(log):
                    getattr(probes,name)()
                (checks.OUT/f'{name}.txt').write_text(log.getvalue())
            departed=json.loads((checks.OUT/'departure.json').read_text())['departures']
            verdict.check('complete departure domain',
                len(departed)==44 and sum(bool(x['transitions']) for x in departed)==16
                and sum(len(x['transitions']) for x in departed)==144)
            verdict.check('no pd transitions in that finite box',
                all(5*t['G']>3*x['K']-1 for x in departed for t in x['transitions']))
            beams=json.loads((checks.OUT/'cycles.json').read_text())
            verdict.check('two explicitly bounded cycle beams',
                [(x['N_target'],x['S_target'],x['depth_reached'],x['generated'],x['found'])
                 for x in beams]==[(125743,79335,4,7,False),(301994,190537,4,7,False)])
        complete=json.loads((checks.OUT/'complete_cut.json').read_text())
        verdict.check('complete fixed-cut exclusion domains',
            [(r['K'],r['checked_centers'],r['cheap']) for r in complete]
            ==[(6,79791,0),(8,1392,0)] and complete[1]['cells']==19973)
        rows=json.loads((checks.OUT/'cut_tradeoff.json').read_text())
        verdict.check('same-source finite domains',
            [(r['j'],r['candidates'],r['cheap']) for r in rows['same_source_history']]
            ==[(8,1067,0),(16,2604,0),(32,4571,0)])
        verdict.check('actual seed seven remains admitted',
            [r['cheap'] for r in rows['seed_seven']]==[2,4])
        verdict.check('unit control remains admitted',rows['unit_cycle'][0]['cheap']==1)
        verdict.check('all arithmetic guards',checks.checker.passed)
    except Exception:
        traceback.print_exc()
        verdict.check('exact evidence execution',False)
    return verdict.finish()

if __name__=='__main__':
    sys.set_int_max_str_digits(1000000)
    raise SystemExit(main())
