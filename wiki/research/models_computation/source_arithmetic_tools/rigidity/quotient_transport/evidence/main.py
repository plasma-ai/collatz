"""Exact quotient transport and binary circulant evidence.

Checks full rational circuit bodies, exhaustive odd-image minima, augmented
fibers, grouped transitions, all four cycle controls and six explicit
quadratic-residue primes, with a complete 631-digit native realization.
Uses Python Fraction, integers and python-flint from the pinned environment.
Run from the repository root: uv run --no-sync python -O followed by this
path. Allow several minutes and 2 GiB. These finite tests do not certify
an eventual fixed-source bound; L11325 has a separate asymptotic proof.
"""
from pathlib import Path
import sys
from tools import evidence_parser
BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'util'))
from common import OUT,checks
import transport
import grouped_transport
import paley_ceiling
import controls
import published
def main():
    evidence_parser(__doc__,quick=False).parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    for name,run in [('complete native quotient and repairs',transport.main),
                     ('grouped complete bodies',grouped_transport.run),
                     ('explicit superexponential family',paley_ceiling.main),
                     ('signed and ratio controls',controls.run),
                     ('published exact finite values',published.run)]:
        print('Checking',name,flush=True)
        run()
        checks.check(name,True)
    return checks.finish()
if __name__=='__main__':
    raise SystemExit(main())
