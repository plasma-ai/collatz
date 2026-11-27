"""Exact evidence for L2366--L2370 and complete-word compensation.

Run with uv run --no-sync python -O <this path>. The default rebuilds every
retained source, exhausts the finite selector counterexample, verifies the
uniform constructions on their declared sample heights, and cross-checks
the bounded-defect C algorithm against complete integer enumeration.
A C compiler with signed 128-bit arithmetic is required. It is used only
for the small algorithm checks; no large H49 calculation or denominator
census is repeated. The infinite claims are proved in their written proofs.
All results are author evidence, not independent verification.
"""
from pathlib import Path
import sys

from tools import Checker, evidence_parser


def main():
    here = Path(__file__).resolve().parent
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--scratch', type=Path, default=here / 'output',
                        help='directory for temporary compiled evidence')
    args = parser.parse_args()
    sys.path.insert(0, str(here / 'util'))
    sys.path.insert(1, str(here.parents[1] / 'evidence/util'))
    from constructions import families, rigidity, selector_counterexample
    from examples import complete_examples, harmonic_control, local_contexts
    from valuation import bounds
    from odd_pairs import rotated_build
    from one_defect import changed_map_controls, fixed_denominator_certificate

    checker = Checker()
    rows = families()
    checker.check('same-forcing complete uniform constructions and changed multipliers',
                  rows == dict(equal_outer=1022, two_defect=202, multiplier_identities=20))
    rigid = rigidity()
    checker.check('sharp range and complete context at both multipliers',
                  rigid == dict(words=4002, contexts=2001))
    local = local_contexts()
    checker.check('fixed-context and sufficient-bound failures have exact repairs',
                  local['context_repairs'] == 2)
    sources = complete_examples(here / 'assets', rotated_build)
    checker.check('three complete mixed-context witnesses retain their exact actual-height limits',
                  len(sources) == 3 and sources[0]['period'] == 1304
                  and sources[0]['mean_denominator_bits'] == 1033)
    selector = selector_counterexample()
    checker.check('all admissible height-three total-sixteen replacements fail strict descent',
                  selector['candidates'] > 0 and selector['ordinary'] > 0
                  and selector['folded_period'] == 4)
    print('  selector domain:', selector)
    mass = harmonic_control()
    checker.check('harmonic charge and full-word relaxed upper-bound counterexample',
                  mass == dict(phases=1350, eligible=10))
    bounded = bounds(here / 'util', args.scratch)
    checker.check('fail-closed cylinders, exact growth failure and actual-height resets',
                  bounded == dict(partitions=20, bound_events=2829, actual_height_resets=6))
    h49 = fixed_denominator_certificate(49, 4432676798593)
    checker.check('held complete H49 one-exceptional-letter repair',
                  h49['core_pairs'] == 507 and h49['core_pairs_cut_by_size'] == 490
                  and h49['cylinders'] == 1067 and not h49['events'])
    controls = changed_map_controls()
    checker.check('positive, negative, multiplier-five and local controls',
                  controls['literal_cycles'] == 7
                  and controls['changed_reference_cases'] == 192
                  and controls['local_transition'])
    print('Every source and comparison was reconstructed. Actual-height arbitrary-prefix '
          'existence, primitive-sum cancellation and E_min remain open.')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
