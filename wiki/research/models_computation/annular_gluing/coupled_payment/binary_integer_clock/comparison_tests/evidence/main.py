"""Exact finite comparison searches and checks; no uniform exclusion theorem.

Recomputes the fixed seeded samples, using the existing 42 source witnesses.
Single threaded, less than 4 GiB. Output is temporary and never a premise.
--quick runs the same bounded suite. No minima are recomputed here.
"""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def run():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=output) as work:
        for name in ('attack_separation', 'pade_separation', 'press_pairs'):
            result = subprocess.run(
                [sys.executable, '-O', str(HERE / 'util' / (name + '.py')), work],
                capture_output=True, text=True, check=False,
            )
            checker.check(name, result.returncode == 0, result.stderr[-5000:])
            if result.returncode:
                return checker.finish()
        records = {name: json.loads((Path(work) / (name + '.json')).read_text())
                   for name in ('attack_separation', 'pade_separation', 'press_pairs')}
        repeated = records['attack_separation']
        checker.check('169403 split checks and 112 least-residue checks',
                      repeated['total_two_sided_checks'] == 169403
                      and repeated['total_least_past_checks'] == 112)
        checker.check('repetition does not imply GH on the 42 supplied witnesses',
                      repeated['minimizers_imply_GH'] == [])
        signed = records['pade_separation']
        checker.check('106 exact short positive comparisons',
                      signed['tested'] == signed['found'] == signed['within_N_squared'] == 106
                      and signed['worst_height'] == 869)
        paired = records['press_pairs']
        checker.check('103 pairs and three positive rank-one fallbacks',
                      paired['sample_count'] == 106 and paired['pair_count'] == 103
                      and paired['rank1_count'] == paired['coherent_fallback_count'] == 3)
        screen = paired['low_rank_screen']
        checker.check('1235 low-order cases, 461 quadratic guards, no negative value',
                      screen['accepted_total'] == 1235 and not screen['negative_values']
                      and sum(r['quadratic_guard_passes'] for r in screen['orders']) == 461)
        family = paired['positive_nonperiodic_rank1_family']
        checker.check('delayed overlap has rank one and positive short generator',
                      family['N'] == 84 and family['full_evaluation_rank'] == 1
                      and family['generator_height'] == 20 and family['no_repeated_state']
                      and family['first_nonbinary_index'] == 100)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(run())
