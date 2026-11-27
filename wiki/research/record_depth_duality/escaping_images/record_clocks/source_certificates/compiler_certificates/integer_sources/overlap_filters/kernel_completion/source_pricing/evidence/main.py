"""Exact source-pricing tests: 35 complete sparse minima; finite rank and
stitching controls; 96 two-minority cylinders; 11 first-defect kernel
fixtures; and two unchanged-root exit checks. Integer/Fraction, SymPy and
python-flint arithmetic. Run from the repository root with uv run --no-sync
python <this path>. Expected runtime below 10 seconds, one thread, under
4 GiB. No output files or cached pass flags. These finite checks do not
establish the universal supplier, E9 or L529.
"""
from tools import Checker, evidence_parser
from util import sparse_rank, two_defect, first_defect

def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker=Checker()
    for label,run in [('sparse minima and rank controls',sparse_rank.run),('96 two-minority cylinders',two_defect.run),('first-defect and unchanged-root certificates',first_defect.run)]:
        try:
            run()
        except Exception as exc:
            checker.check(label,False,str(exc))
        else:
            checker.check(label,True)
    return checker.finish()

if __name__=='__main__':
    raise SystemExit(main())
