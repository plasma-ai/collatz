"""Exact finite tests of affordable kernel completion and rational stitching.

Checks 100 unchanged-source windows, 6358 complete no-000 census windows,
every binary word of length 3m for m=1,...,7, four six-scale rational
chains, the positive rational root, the sharp overlap boundary and QR263.
Uses exact integers/Fraction and python-flint; no floating inference.
The complete native census implementation is imported from its owner.
Run from the repository root with uv run --no-sync python <this path>.
Expected runtime: two minutes, one thread, below 4 GiB; no output writes.
These are author finite checks, not the universal chain supplier or L529.
"""
from pathlib import Path
import json
from tools import Checker, evidence_parser
from util import census, pricing, qr, roots, stitching
from util.helpers import need


def fixture_checks():
    actual=pricing.fixtures()
    expected=json.loads((Path(__file__).parent/'assets/kernel_fixtures.json').read_text())
    need(actual==expected, '100 exact retained source windows')
    binary=[r for r in actual if r['K']==1]
    controls=[r for r in actual if r['K']==7]
    need(len(binary)==60 and all(r['affordable_cap']==0 for r in binary), 'binary finite sources never enter affordability range')
    need(len(controls)==40 and all(r['affordable_cap']>0 and r['affordable_shift_rank']==r['N']-1 for r in controls), 'larger-alphabet paid codimension-one controls')


def main():
    evidence_parser(__doc__,quick=False).parse_args()
    checker=Checker()
    for label,run in [
        ('same-source kernel fixtures',fixture_checks),
        ('complete no-000 affordability census',census.run),
        ('rational recurrence stitching and boundary',stitching.run),
        ('QR263 primitive complete kernel',qr.run),
        ('complete binary whole-kernel root census through m7',roots.run),
    ]:
        try:
            run()
        except Exception as exc:
            checker.check(label,False,str(exc))
        else:
            checker.check(label,True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
