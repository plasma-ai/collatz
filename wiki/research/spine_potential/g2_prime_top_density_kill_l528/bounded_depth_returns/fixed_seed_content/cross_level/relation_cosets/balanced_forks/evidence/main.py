"""Exact finite evidence for L4313--L4316 and their scoped controls.

Run this file with `uv run --no-sync python`. All inputs are reconstructed
from the seeds and bounded searches in util/, or from retained cross-level
selector assets. Output JSON and logs are disposable. No scratch input is
required. Each worker uses explicit Checker obligations, including under -O.

Coverage: 150 cross-level phase expansions, all nonempty word pairs through
length six, balanced split image ideals, full-content counterexamples,
96 polynomial deflations, 15000 branch-balanced pd banks, 23367 transitions
and 8321 canonical banks, bounded raw-row mixing and signed/quinary controls.
These finite histories are controls; the infinite occurrence implication
is proved in the claim pages, not by this computation.

Expected resources: one CPU thread, under 4 GiB, under fifteen minutes.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
RELATION_EVIDENCE = HERE.parents[1] / 'evidence'
FIXED_HELPERS = HERE.parents[3] / 'evidence' / 'util'
OUTPUT = HERE / 'output'
checker = Checker()


def run(name, *inputs):
    """Run a deterministic worker and retain only disposable products."""
    result = OUTPUT / f'{name}.json'
    command = [sys.executable]
    if sys.flags.optimize:
        command.append('-O')
    command.extend(
        [str(HERE / 'util' / f'{name}.py'), str(RELATION_EVIDENCE)]
        + [str(item) for item in inputs]
        + [str(result)]
    )
    print(f'Reconstructing {name}...', flush=True)
    environment = dict(os.environ, OPENBLAS_NUM_THREADS='1', OMP_NUM_THREADS='1')
    with (OUTPUT / f'{name}.log').open('w') as log:
        completed = subprocess.run(
            command, stdout=log, stderr=subprocess.STDOUT, env=environment, check=False
        )
    if not checker.check(f'{name} exact obligations', completed.returncode == 0):
        print((OUTPUT / f'{name}.log').read_text(), file=sys.stderr)
        raise RuntimeError(f'{name} failed')
    return json.loads(result.read_text())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    OUTPUT.mkdir(exist_ok=True)
    phase = run('phase_and_split', FIXED_HELPERS)
    checker.check('150 retained cross-level expansions', len(phase['sparse']) == 150)
    checker.check(
        'all nonempty words through length six',
        phase['leading_term']
        == dict(words=126, pairs=15876, zero=210, nonzero=15666, largest_contact=9),
    )
    checker.check(
        'eleven balanced split banks and 295 genuine representatives',
        len(phase['splits']) == 11
        and sum(len(row['samples']) for row in phase['splits']) == 295,
    )
    run('coupled_shifts')
    run('branch_balance', OUTPUT / 'phase_and_split.json')
    dominance = run('pair_dominance')
    checker.check('two pair-dominance counterexamples', len(dominance) == 2)
    deflations = run('deflated_eliminants')
    cases = [row for bank in deflations for row in bank['rows']]
    checker.check(
        '96 eliminants with six polynomial zeros and eight source-root deflations',
        len(cases) == 96
        and sum(row['identically_zero'] for row in cases) == 6
        and sum(bool(row.get('removed_source_multiplicity')) for row in cases) == 8,
    )
    run('genuine_controls', OUTPUT / 'deflated_eliminants.json')
    balanced = run('balanced_shifts')
    checker.check(
        '15000 balanced banks and 7187 distinct-exponent families',
        balanced['tested'] == 15000 and balanced['distinct_shift_families'] == 7187,
    )
    forks = run('pd_forks')
    checker.check(
        'complete finite pd and canonical-fork coverage',
        forks['transition_sources'] == 1000
        and forks['transitions'] == 23367
        and forks['canonical_banks'] == 8321
        and forks['padded_matches'] == 1572,
    )
    mixtures = run('bounded_mixtures', OUTPUT / 'pd_forks.json')
    checker.check(
        'seven banks with all coprime weights of l1 norm at most 32', len(mixtures) == 7
    )
    selected = {(row['seed'], tuple(row['cuts'])): row for row in mixtures}
    small = selected[(28, (20, 43, 44, 61))]['best']
    medium = selected[(704, (13, 22, 23, 47))]['best']
    checker.check(
        'source-28 mixture retains its complete content and pair',
        small['weights'] == [5, 2]
        and small['form']['content'] == 567
        and small['form']['primitive']
        == [-320786025397143133383, -462724254619282692668]
        and small['form']['value'] == -(2**73),
    )
    checker.check(
        'source-704 mixture retains its complete content and pair',
        medium['weights'] == [27, 2]
        and medium['form']['content'] == 2187
        and medium['form']['primitive'] == [96622239552080355, 312127139401664]
        and medium['form']['precision'] == 60,
    )
    controls = run('map_controls', OUTPUT / 'bounded_mixtures.json')
    checker.check(
        'signed cycle and finite signed/quinary two-failure controls',
        controls['signed_cycle'] == [4, 6, 9, 4]
        and [row['precisions'] for row in controls['controls']] == [[17, 16], [26, 24]],
    )
    local = {
        (row['seed'], tuple(row['cuts'])): row['smallest_local']
        for row in controls['mixed_local_identifications']
    }
    small_local = local[(28, (20, 43, 44, 61))]
    medium_local = local[(704, (13, 22, 23, 47))]
    checker.check(
        'minimum local heights over the two stated finite histories',
        (small_local['t'], small_local['height']) == (54, 88026067844084)
        and (medium_local['t'], medium_local['height']) == (30, 14115633788913),
    )
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
