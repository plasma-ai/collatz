"""Finite evidence for fixed-source flow equations and dilation rigidity.

Run from the repository root using uv run --no-sync python -O and this path.
Default coverage includes six complete bounded-source trees, all dimension-one
binary contact windows R=k=2,...,8 at three ratios, exact flow/section/terminal
identities, conditional-relation rank tests, analytic bank bounds and local
valuation criteria. The two largest trees have about two million nodes.
Uses exact Python integers/rationals and python-flint from the project
environment; only the explicitly labeled cosine calibration uses floats.
Expected runtime is several minutes and memory below 3 GiB. --quick retains
all fixed witnesses but uses the three smaller trees and k<=5 in the census.
Finite computations do not prove any infinite survivor or height statement.
The all-orders claims rest on their accompanying author proofs.
"""
import json
from pathlib import Path
import sys
from tools import Checker, evidence_parser

BASE=Path(__file__).resolve().parent
sys.path.insert(0,str(BASE/'util'))
from common import details, require
import flows
import sections
import contacts
import readings
import census


def main():
    args=evidence_parser(__doc__).parse_args()
    checks=Checker()
    results={}
    legs=[('weighted counts and independent brute force',flows.source_count_checks),
          ('native branch flow, positive sections and complete endpoints',flows.functional_checks),
          ('cosine numerical calibration only',flows.fourier_checks),
          ('effective-modulus retained counterexample',flows.source_reading_counterexample),
          ('finite Cartier ranks on the actual infinite q2 control',flows.cartier_control),
          ('finite dilation relation matrices and periodic control',sections.resonance_checks),
          ('uniform analytic bank and full monomial price',sections.bank_checks),
          ('every dilated finite endpoint',sections.truncated_module_fixture),
          ('missed-contact valuation and integral-chain criteria',contacts.run),
          ('complete one-dimensional source-reading panel',lambda:readings.run(args.quick)),
          ('complete bounded-source survivor trees',lambda:census.run(args.quick))]
    for name,run in legs:
        print('Checking',name,flush=True)
        try:
            results[name]=run()
        except Exception as error:
            checks.check(name,False,repr(error))
            raise
        checks.check(name,True)
    if not args.quick:
        panel=results['complete one-dimensional source-reading panel']
        require((panel['checked'],panel['positive'],len(panel['records']))==(245001,20554,0),
                'complete dimension-one panel counts')
    require(len(results['finite dilation relation matrices and periodic control']['full_rank_cases'])==128,
            'complete specified branch-matrix panel')
    require(len(results['uniform analytic bank and full monomial price'])==466,
            'complete section-bank panel')
    require(len(results['every dilated finite endpoint'])==40,'complete terminal panel')
    require(results['missed-contact valuation and integral-chain criteria']['rows']==1309,
            'deduplicated row/window panel')
    output=BASE/'output'
    output.mkdir(exist_ok=True)
    (output/'results.json').write_text(json.dumps(results,indent=2)+'\n')
    checks.check('all explicit arithmetic obligations',details.passed)
    return checks.finish()


if __name__=='__main__':
    raise SystemExit(main())
