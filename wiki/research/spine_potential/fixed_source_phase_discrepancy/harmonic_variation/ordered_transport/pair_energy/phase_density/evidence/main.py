"""Exact phase-density certificates with complete source and scale tails.

Default coverage: all-scale cumulative and reciprocal-square bounds at n=0..14;
252 finite-cut reindexings; the source47 centered-bank counterexample at n44;
fixed-source necessary diagonal checks through2000; pointwise contraction
counterexamples; exact sector identities through12; rational Fourier majorants
through128 at five fixed frequencies; the resolution-scale resonance and
sector-Cauchy countertests; original 27/31/41/47 masks at22,55 and controls.
Arithmetic: integers, Fractions and outward integer fourth roots. Dependencies:
Python standard library and tools.Checker. From the repository root, run
uv run --no-sync python -O followed by this file's repository-relative path.
Expected runtime: a few minutes. No downloaded data or cached output is read.
The full run does not prove an all-depth density estimate or L529.
"""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
from tools import evidence_parser
from util import finite_bounds, reindexing, packets, characters
from util.checks import checker

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    output=Path(__file__).resolve().parent/'output'
    output.mkdir(exist_ok=True)
    for module in (finite_bounds,reindexing,packets,characters):
        name=module.__name__.rsplit('.',1)[-1]
        print('Checking '+name,flush=True)
        capture=StringIO()
        with redirect_stdout(capture):
            module.main()
        text=capture.getvalue()
        (output/(name+'.jsonl')).write_text(text)
        checker.check(name+' produced diagnostics',bool(text))
    return checker.finish()

if __name__=='__main__':
    sys.exit(main())
