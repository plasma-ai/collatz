"""Exact native waiting, exit and constant-shift evidence.

From the repository root run: uv run --no-sync python
wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/native_exit/main.py

Default runs every group sequentially, using exact integers and Fractions,
standard library and tools.Checker; ordinarily less than two minutes and
under 1 GiB. --only selects a stated group, with all its dependencies.
The written mathematical reductions are essential: finite replays do not
prove all-source payment or GE_bin, and the nearby-head result covers fixed
words and fixed shifts only. No ignored output is trusted without rerunning
its producer in this invocation. Failed obligations are active under -O.
"""
from pathlib import Path
import subprocess
import sys
from tools import Checker, evidence_parser
HERE=Path(__file__).resolve().parent
GROUPS={
    'waiting':['late_certificate','folded_return','final_checks'],
    'exit':['explore','blocks','positive_loop','all_offset_window','inverse_budget_barrier'],
    'nearby':['nearby_barrier','nearby_verify'],
    'repairs':['changed_anchor','phase_panel','reserve_crossing','reserve_crossing_eoe','interrupted_compression','induced_first_test'],
    'calibration':['calibrate','terminal_envelope','ge_bin_controls'],
    'ge_bin':['ge_bin_first_test','ge_bin_least_lifts','ge_bin_controls'],
}
def main():
    parser=evidence_parser(__doc__,quick=False)
    parser.add_argument('--only',choices=list(GROUPS))
    args=parser.parse_args();checker=Checker();out=HERE/'output';out.mkdir(exist_ok=True)
    names=['prepare']
    for group,items in GROUPS.items():
        if not args.only or group==args.only:
            for item in items:
                if item not in names:names.append(item)
    flags=['-O'] if sys.flags.optimize else []
    for name in names:
        log=out/(name+'.log')
        with log.open('w') as stream:
            result=subprocess.run([sys.executable,*flags,str(HERE/'util'/(name+'.py'))],stdout=stream,stderr=subprocess.STDOUT)
        if not checker.check(name,result.returncode==0, '' if result.returncode==0 else f'see output/{name}.log'):
            return checker.finish()
    return checker.finish()
if __name__=='__main__':raise SystemExit(main())
