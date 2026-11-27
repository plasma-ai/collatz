"""Replay exact pd clock budgets and complete source-chart controls.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L3865_pd_chain_clock_budget/evidence/main.py

The deterministic check reconstructs the retained deep and CRT finite
fixtures from their in-tree constructors. It verifies every full row, the
exact total phase telescope, the local pd margin by integer powers, and
four ordinary-integer control orbits. The pinned Python environment is
required; runtime is typically seconds. This does not verify an infinite
H1 orbit, the proposed finite super-solution, or an independent tier.
"""
import contextlib
import json
from pathlib import Path
import sys
import traceback
from tools import Checker,evidence_parser
HERE=Path(__file__).resolve().parent
ROOT=next(p for p in HERE.parents if (p/'pyproject.toml').is_file())
sys.path.insert(0,str(ROOT/'wiki/research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/evidence/util'))
import bank_checks as bank

def main():
    evidence_parser(__doc__,quick=False).parse_args()
    sys.set_int_max_str_digits(1000000)
    output=HERE/'output'; output.mkdir(exist_ok=True)
    checker=Checker()
    try:
        with (output/'budgets.json').open('w') as stream:
            with contextlib.redirect_stdout(stream):
                fixtures=bank.fixtures()
                for fixture in fixtures:
                    rows=fixture['path']
                    K=sum(r['k'] for r in rows); P=sum(r['D'] for r in rows)
                    E=sum(r['G']-r['o'] for r in rows)
                    bank.need(P==K+rows[0]['depth']-rows[-1]['next_depth']-E,
                              'whole original phase telescope')
                result=dict(fixtures=fixtures,controls=bank.controls_and_repairs())
                print(json.dumps(result,indent=2))
    except Exception:
        checker.check('complete original-clock budgets',False,traceback.format_exc())
    else:
        checker.check('complete original-clock budgets',True)
    return checker.finish()
if __name__=='__main__':
    raise SystemExit(main())
