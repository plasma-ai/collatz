# evidence: entry
"""Finite paired-block suppliers on three complete positive histories.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/seed_residue_carry/two_place_forms/evidence/paired_suppliers.py

Exact integers/Fractions and python-flint kernels; runtime about one second,
under 4 GiB. Checks the declared 95 primitive forms, 18 inherited inverse
witnesses, bounded searches, and signed/quinary controls. No infinite supplier.
"""
import json
from pathlib import Path
from tools import evidence_parser
from util.checks import checker
from util.paired_suppliers import run


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    result={}
    try:
        result=run()
    except (ArithmeticError,ValueError,RuntimeError,KeyError,StopIteration) as error:
        checker.check("all paired supplier obligations complete",False,str(error))
    output=Path(__file__).resolve().parent/"output"
    output.mkdir(exist_ok=True)
    (output/"paired_suppliers.json").write_text(json.dumps(result,indent=2)+"\n")
    return checker.finish()


if __name__=="__main__":
    raise SystemExit(main())
