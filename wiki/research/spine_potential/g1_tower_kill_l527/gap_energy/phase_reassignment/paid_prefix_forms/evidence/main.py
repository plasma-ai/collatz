"""Check exact paid prefix forms and finite moving-bank repairs.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/evidence/main.py

Default: full declared unit census, retained free-chain witness replay,
deep/CRT reconstruction, full chart controls, CRT refill witnesses, twenty
dense sequence tests, twelve sparse periodic cases and eighteen dense
periodic cases through length 120. The witness search is not rerun and no
optimality of a beam is claimed. --quick omits the full unit census, dense
sequence sweep and large periodic sweep. All integer obligations use exact
integers/Fractions or FLINT rationals from the pinned Python environment;
floating logarithms display prices only. Typical full runtime is under a few
minutes. Generated output/ is disposable. No arbitrary-H1 theorem, fixed-term
external theorem or independent tier is verified by these finite tests.
"""
import contextlib
import json
from pathlib import Path
import sys
import time
import traceback
from tools import Checker, evidence_parser

HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/theory/g1_tower/L3864_arithmetic_depth_ramps/evidence/util'))
sys.path.insert(0,str(HERE/'util'))
import bank_checks as bank
import refill_checks as refill
import pade_checks as pade

def main():
    args=evidence_parser(__doc__).parse_args()
    sys.set_int_max_str_digits(1000000)
    output=HERE/'output'; output.mkdir(exist_ok=True)
    checker=Checker()
    steps=[('source_charts',bank.controls_and_repairs),
           ('free_path_replay',bank.replay_paths),
           ('unit_census',bank.unit_scan),
           ('boundary_loops',bank.boundary_cycles),
           ('phase_refills',refill.refills),
           ('original_fixture_forms',pade.fixtures),
           ('dense_sequence_forms',pade.sequences),
           ('sparse_periodic_forms',pade.periodic),
           ('dense_periodic_forms',pade.dense_periodic),
           ('form_controls',pade.controls)]
    if args.quick:
        omitted={'unit_census','dense_sequence_forms','dense_periodic_forms'}
        steps=[(name,fn) for name,fn in steps if name not in omitted]
        print('Reduced coverage: full unit census and dense sequence/periodic sweeps omitted.')
    for name,fn in steps:
        started=time.monotonic()
        try:
            with (output/(name+'.json')).open('w') as stream:
                with contextlib.redirect_stdout(stream):
                    result=fn()
                    print(json.dumps(result,indent=2,default=str))
        except Exception:
            checker.check(name,False,traceback.format_exc())
        else:
            checker.check(name,True)
        print(name,'seconds',round(time.monotonic()-started,2),flush=True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
