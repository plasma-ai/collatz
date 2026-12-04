"""Exact finite return-graph and maximal-run evidence.

Run from the repository root. Full coverage repeats all dyadic first-exit
cuts through 2^20 and maximal-run cuts 32,4096,65536,1048576; --quick keeps
cuts through 2^12 and macro cuts 32,4096. Both modes check all twelve rational
price/record bridges, six large-integer families, mixed-word witnesses and
the minus/five cycles. Finite observations do not certify asymptotic decay.
"""
from fractions import Fraction

from tools import Checker, evidence_parser
from util import exact_flow, maximal_runs, return_graph
from util.return_graph import require


def rational_bridges():
    expected = [Fraction(57038869,5929616016), Fraction(311189,32535616),
                Fraction(145,61504), Fraction(0)]
    for N in (32,64,128):
        for i,H in enumerate((2,4,16,64)):
            row=exact_flow.solve(N,H)
            if N==32:
                require(Fraction(row['cohort_escape_upper'])==expected[i],
                        'exact original-cohort charge')


def step_censuses(quick):
    expected={5:(8,56,3,3),12:(2496,51,11,1032),
              20:(423768,183,19,240772)}
    for k in range(1,13 if quick else 21):
        row=return_graph.census(k)
        if k in expected:
            require(tuple(row[x] for x in ('open_sources','return_max',
                    'quotient_max_depth','survives_first_return'))==expected[k],
                    'complete first-return and later-root census')
    five=return_graph.census(8,5,1)
    require(five['states']['unknown']==18 and five['unknown_roots']==65,
            'finite five-map unknowns retained, no divergence inference')
    return_graph.census(8,3,-1)


def macro_censuses(quick):
    expected={32:(14,2),4096:(14,523),65536:(29,8783),1048576:(44,144298)}
    for N in ((32,4096) if quick else (32,4096,65536,1048576)):
        row=maximal_runs.run_census(N)
        require((row['max_blocks'],row['profiles'][0]['unresolved_sources'])==expected[N],
                'full macro-return graph and original-source residual')
        require(row['profiles'][-1]['unresolved_sources']==0,
                'finite tested macro coverage')


def integer_families():
    for r in range(1,7): maximal_runs.power_two_family(r)
    maximal_runs.mixed_budget_tests()
    maximal_runs.controls()


def main():
    args=evidence_parser(__doc__).parse_args()
    checker=Checker()
    checks=[('reentry retains the actual source-27 trace',return_graph.small_exact),
            ('twelve rational graph prices and buffered record cuts',rational_bridges),
            ('finite complete step-return graphs',lambda:step_censuses(args.quick)),
            ('finite complete maximal-run graphs',lambda:macro_censuses(args.quick)),
            ('integer families, mixed-word budgets and cycle controls',integer_families)]
    for label,run in checks:
        try: run()
        except Exception as exc: checker.check(label,False,str(exc))
        else: checker.check(label,True)
    return checker.finish()


if __name__=='__main__':
    raise SystemExit(main())
