"""Exact author evidence for guarded relational completion, L8255--L8260.

Full command from the repository root:
uv run --no-sync python wiki/research/models_computation/relational_induction/guard_completion/evidence/main.py

Standard-library exact integer/rational arithmetic plus tools.Checker.
The input is the retained paired_refill/evidence/assets/words.json, located
relative to this script. Checks include source-conditioned CRT clauses;
first-crossing code sums through length 300; complete three-even-block
exclusion with E<=171 and i<=460 plus unpruned calibration E<=18;
native unbounded-rule calibrations through run length 1000 and full original
price lifts; finite helper searches through depth 20; a bounded two-run test
on the fixed 631-bit integer; and disjoint-cycle controls. Runtime under a
minute, memory under 2 GiB, one CPU. --quick has identical coverage.
No generated output is consumed. Infinite quantifiers are proved in the
linked text; finite searches do not prove universal termination. Failures
remain nonzero with python -O. This is not independent verification.
"""
from tools import evidence_parser
from util import actual_two, conditioned, departures, pair, three_blocks
from util.check import CHECK, require

def main():
    evidence_parser(__doc__).parse_args()
    conditioned.conditioned()
    conditioned.run_guard_avoidance()
    for rho in (2,4,8,16,32,64):
        conditioned.first_crossing(rho)
    conditioned.seed()
    conditioned.controls()
    three_blocks.run()
    three_blocks.calibrate(18)
    departures.certificates()
    departures.return_macros()
    departures.lift_to_original_price()
    for y,a,b in ((6,3,-1),(9,5,1)):
        require(departures.control_orbit(3*y-17,a,b).isdisjoint(
            departures.control_orbit(4*y-17,a,b)), 'helper disjoint-cycle control')
    for descent,count in ((False,890539),(True,109296)):
        result=pair.run(20,descent)
        require(result['levels'][-1]['residual']==count,'complete finite helper census')
    result=actual_two.run(64)
    require(result['scanned']==1161 and result['examined']==4640064 and not result['hits'],
            'bounded actual-integer two-run exclusion')
    return CHECK.finish()

if __name__=='__main__':
    raise SystemExit(main())
