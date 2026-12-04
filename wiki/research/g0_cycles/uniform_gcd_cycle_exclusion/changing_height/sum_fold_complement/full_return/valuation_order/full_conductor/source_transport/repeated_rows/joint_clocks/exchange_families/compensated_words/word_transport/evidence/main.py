"""Exact evidence for L2371--L2373 and the limits of word transport.

The default reconstructs the full sources, independent literal cycles,
all flag counts, fixed-window identities, high-letter first tests and
explicit countercontrols. --extended also repeats the large finite
one-copy/asymmetric failures, five complete base tests and finite seed
observations. All counts are regenerated; no cached PASS is a premise.
This is author evidence, not independent verification.
"""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

from tools import Checker, evidence_parser


def main():
    here = Path(__file__).resolve().parent
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--extended', action='store_true',
                        help='repeat the larger explicitly bounded search failures')
    parser.add_argument('--calibration', action='store_true',
                        help='repeat the preliminary 1296-source transport calibration')
    args = parser.parse_args()
    sys.path.insert(0, str(here / 'util'))
    sys.path.insert(1, str(here.parents[1] / 'evidence/util'))
    import global_block_probe as blocks
    import high_generator_probe as high
    import press_validation as complete
    import rigidity

    blocks.HERE.mkdir(parents=True, exist_ok=True)
    checker = Checker()
    row = rigidity.run()
    checker.check('fixed-window gcd and signed norm identities',
                  row == dict(mirrored=305, signed=872, norm=117))
    row = blocks.audit_random()
    checker.check('complete CRT, exact decoder and Gaussian kernel checks',
                  row['tested'] == 1200)
    with redirect_stdout(StringIO()):
        free = blocks.free_kernel_counter()
        scope = blocks.scope_counters()
        primitive = blocks.primitive_global_test()
        result = complete.run()
    checker.check('free signed numerator passes the initial grid but has no realizing flags',
                  free['new_J2'] == 135 and free['complete_K'] == 547155
                  and free['realizable_even_signed_numerators'] == [-233, 215])
    checker.check('signed collisions and local digit event retain their precise limits',
                  scope['signed_zero']['signed'] == -31
                  and scope['digit_control']['seed_vertices'] == 18)
    checker.check('primitive nonfolding height-changing descent at unchanged forcing 59',
                  primitive['words'] == 126 and primitive['ordinary'] == 36
                  and primitive['best']['rank'] == [6, 559])
    checker.check('complete repeated and primitive-sum source descents at original forcing',
                  result['first_descent_max_floor'] == 95103
                  and result['source_max_floor'] == 100736
                  and result['target_max_floor'] == 29368
                  and result['target_min_floor'] == 74
                  and result['source_period'] == result['target_period'] == 1304
                  and result['actual_difference_bits'] == 1033)
    checker.check('uniform flag family and independent backward residue recursion',
                  result['twenty_one_flag_options'] == 296010
                  and result['total_odd_flag_options'] == 67108864
                  and result['twists_at_least_19'] == 2533987
                  and result['uniform_min_floor'] >= 67
                  and result['max_sum_floor'] < 63478)
    checker.check('the fixed-residue shortcut and forcing-one conditions stay limited',
                  result['fixed_residue_limit'] == 5
                  and result['forcing_one_residual_bits'] == [511, 1033]
                  and result['forcing_one_sum_denominator_bits'] == 512)
    checker.check('natural changed-forcing and multiplier-five controls',
                  result['controls'] == dict(literal_cycles=6, local_transition=True,
                                             p5_transports=4))
    with redirect_stdout(StringIO()):
        high.run()
        high.neutrality()
    # These are just-produced outputs, not retained success caches. Each
    # accepted word was decoded and independently recomposed by high.run.
    rows = json.loads((blocks.HERE / 'high_generator_probe.json').read_text())
    checker.check('complete declared high-letter first-test grammar',
                  [(r['H'], r['tested'], r['found']) for r in rows] ==
                  [(4, 4056, 34), (21, 14664, 18), (40, 26520, 16), (49, 32136, 34)])
    rows = json.loads((blocks.HERE / 'high_generator_neutrality.json').read_text())
    checker.check('specific high-letter fixed-residue repair has only the retained support',
                  [(r['generators'], r['neutral_moduli']) for r in rows] ==
                  [(32, [1,5,7,53]), (18, [1,5,7]), (13, [1,5]), (34, [1,5,7])])
    if args.extended:
        with redirect_stdout(StringIO()):
            single = blocks.dense_one_copy()
            asymmetric = blocks.dense_asymmetric()
        checker.check('whole one-copy failure in the declared necessary maximum boxes',
                      sum(r['tested'] for r in single['records']) == 56009
                      and all(not r['decoded'] for r in single['records']))
        checker.check('455 local proposals with an arbitrary other whole word in the maximum box',
                      asymmetric['proposals'] == 455
                      and asymmetric['tested'] == 2880383
                      and asymmetric['repeated_candidates'] == 150
                      and not asymmetric['asymmetric_decoded'])
        import primitive_transport_completion as alternatives
        for i, expected in enumerate([13, 9, 15, 17, 9]):
            with redirect_stdout(StringIO()):
                succeeded = alternatives.run(i)
            data = json.loads((blocks.HERE / f'primitive_transport_base_{i}.json').read_text())
            c = data['counts']
            checker.check(f'exact base {i} on all 104 specified generator cuts',
                          succeeded == (i == 4) and c['orders'] == 104
                          and c['unsigned'] == expected
                          and c['signed'] == (9 if i == 4 else 0)
                          and c['lower'] == (9 if i == 4 else 0))
        compiler = shutil.which('cc')
        if compiler is None:
            raise RuntimeError('--extended requires a C compiler with __int128 support')
        exe = blocks.HERE / 'lambda_hits'
        subprocess.run([compiler, '-O2', '-std=c11', str(here/'util/lambda_hits.c'),
                        '-o', str(exe)], check=True)
        expected = [(5,18,1),(7,98,1),(9,346,0),(11,1512,1),(13,5746,2),
                    (15,23826,0),(17,96540,2),(19,382508,1),(21,1530217,0)]
        for H, size, hits in expected:
            run = subprocess.run([str(exe), str(H), str(H+2)],
                                 capture_output=True, text=True, check=True)
            match = re.search(r'S (\d+).*lambda_hits (\d+).*eligible_hits (\d+)', run.stdout)
            checker.check(f'exact finite digit observation at height {H}',
                          match is not None and tuple(map(int, match.groups())) == (size,hits,0))
        fail = subprocess.run([str(exe), '5', '1'], capture_output=True, text=True)
        checker.check('table exhaustion fails closed', fail.returncode == 2)
    if args.calibration:
        import coupled_word_transport
        with redirect_stdout(StringIO()):
            coupled_word_transport.run()
        calibration = json.loads((blocks.HERE / 'coupled_word_transport.json').read_text())
        checker.check('preliminary complete-source calibration completed',
                      (calibration['sources'],calibration['joint'],calibration['descents'])
                      == (1296,7891,2543))
    print('All sources were reconstructed at their original changed forcing. '
          'Actual-height reachability, primitive-sum cancellation and E_min remain open.')
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
