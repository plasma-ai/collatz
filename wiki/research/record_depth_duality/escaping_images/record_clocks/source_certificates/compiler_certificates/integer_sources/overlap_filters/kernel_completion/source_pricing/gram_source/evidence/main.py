"""Exact finite evidence for the native Gram floor, two-minority graph
certificate, rotation minors and the U/V saturation counterexample. Uses
integer/Fraction and python-flint arithmetic; no cached pass flags. From the
repository root: uv run --no-sync python <this path>. Full mode recomputes
both 1200-order minors and the 1200-by-2400 Gram (about two minutes, one
thread, below 4 GiB). --quick omits that large witness and does not verify
L11886. Finite calibrations do not prove a universal supplier or E9.
"""
from pathlib import Path
from tools import Checker, evidence_parser
from util import checks

def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    jobs=[('native projection and Gram identities',checks.core),
          ('eleven first-defect original-source projections',checks.first_defect_projection),
          ('two-minority graph construction',checks.two_atoms),
          ('96 unchanged minority sources and binary Gram controls',checks.original_fixtures),
          ('three-atom extrapolation counterexamples',checks.three_atoms),
          ('circular-interval minors',checks.circle),
          ('multi-interval rotation bounds',checks.multi_arc)]
    if not args.quick:
        jobs.append(('exact saturated U/V cutoff refutation',lambda: checks.uv_certificate(Path(__file__).parent/'assets/uv_witness.json')))
    else:print('QUICK: omits the large U/V witness; no L11886 verification.')
    for name,run in jobs:
        try:run()
        except Exception as exc:checker.check(name,False,str(exc))
        else:checker.check(name,True)
    return checker.finish()

if __name__=='__main__':raise SystemExit(main())
