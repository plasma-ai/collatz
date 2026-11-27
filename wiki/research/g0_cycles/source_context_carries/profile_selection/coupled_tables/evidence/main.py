"""Exact finite evidence for coupled profiles and variable clocks; no ordinary coverage theorem."""
from pathlib import Path
import runpy
import sys
from tools import Checker, evidence_parser

BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'util'))
from seed_checks import check_controls, check_seeds

def main():
    evidence_parser(__doc__).parse_args()
    ck=Checker()
    try:
        table=runpy.run_path(str(BASE/'util/signed_table.py'))
        clocks=runpy.run_path(str(BASE/'util/variable_clock.py'))
        seeds=check_seeds(); controls=check_controls()
        ck.check('seven exact table identities and all orientation adjacencies',table['transition_checks']==20)
        ck.check('source-derived native target and entire determinant',table['first']['target_minimum']==372769 and table['first']['laps']==2)
        ck.check('all declared one/two-block source tuples',table['counts']['tuples']==5700 and table['counts']['constructed']==88)
        rows=clocks['results']
        ck.check('complete transfer agrees with direct target compositions',len(rows)==33 and sum(r['composition']['words_tested'] for r in rows)==440)
        ck.check('negative-clock cells retain the endpoint seam',sum(r['minplus']['B']<0 for r in rows)==7)
        ck.check('guarded single-seed failure and both literal repairs',seeds['source_minimum']==254120003 and seeds['repairs']==2)
        ck.check('signed and multiplier-five control cycles preserved',controls==4)
    except (ValueError,RuntimeError,ArithmeticError,OSError) as err:
        ck.check('exact reconstruction',False,str(err))
    return ck.finish()

if __name__=='__main__':
    sys.exit(main())
