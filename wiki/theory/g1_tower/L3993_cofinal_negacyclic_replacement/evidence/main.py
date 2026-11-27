"""Rebuild signed inverses, cofinal-selection identities, both loss-four controls, and the loss-eleven witness.

Run from the repository root:
  uv run --no-sync python wiki/theory/g1_tower/L3993_cofinal_negacyclic_replacement/evidence/main.py
Arithmetic is exact over Q or the stated prime-power quotient; dependencies
are the repository environment, python-flint and numpy where used.
Coverage: exact signed inverses and rational border comparisons; the literal
inverse-loss-four controls at (d,b)=(128,129),(192,257); the non-Hankel
Schur complement; product residues for 3<=m<=20 and complete geometric
border certificates for 3<=m<=200 modulo 3^12; polynomial reciprocity,
border determinant and multiplicity-descent identities at finite inputs.
The m=46,50 Smith witnesses are reconstructed rather than trusted from JSON.
Every int64 sum/product in the fixed modular domains is below 2^63.
Default and --quick perform the same complete stated finite replay.
Expected runtime: about two minutes. Infinite assertions rely on the written proof.
No cached success output is accepted. Products go only to ignored output/.
"""
import contextlib
import json
import runpy
import sys
from pathlib import Path
from tools import evidence_parser
HERE=Path(__file__).resolve().parent
UTIL=HERE/'util'
sys.path.insert(0,str(UTIL))
from checks import checker,require

def main():
    evidence_parser(__doc__).parse_args()
    output=HERE/'output';output.mkdir(exist_ok=True)
    old=sys.argv[:]
    try:
        with (output/'replay.txt').open('w') as stream,contextlib.redirect_stdout(stream):
            for name in ['negacyclic_inverse.py', 'derivation_checks.py', 'complement_and_border.py', 'product_border.py', 'jet_border.py', 'geometric_comparison.py', 'cofinal_selection.py']:
                sys.argv=[str(UTIL/name)]
                runpy.run_path(str(UTIL/name),run_name='__main__')
    finally:
        sys.argv=old
    actual={r['m']:r for r in json.loads((output/'border_jets.json').read_text())}
    for witness in json.loads((HERE/'assets/border_witnesses.json').read_text()):
        row=actual[witness['m']]
        require(all(row[k]==v for k,v in witness.items()),'exact retained high-loss border witness')
    require(len(actual)==198,'finite jet coverage m=3 through 200')
    require(all(r['sufficient_certificate'] for r in actual.values()),'actual geometric borders pay the stated finite inverse bound')
    signed=json.loads((output/'negacyclic_inverse.json').read_text())
    require(next(r for r in signed if r['B']==64)['mu']==4,'first full inverse-loss-four control')
    complement=json.loads((output/'complement_and_border.json').read_text())
    require(next(r for r in complement['complements'] if r['B']==64)['mu']==4,'second full inverse-loss-four control')
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
