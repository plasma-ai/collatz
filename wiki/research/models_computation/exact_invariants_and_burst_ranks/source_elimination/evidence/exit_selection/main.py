"""Author evidence for the finite power-suffix decoder and scoped repair tests.

Run from the repository root:
  uv run --no-sync python -O wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/exit_selection/main.py

Expected runtime: about fifteen seconds. Exact integer/rational arithmetic;
the optional log-size output is diagnostic only. Reads the sibling
late_boundary/assets/fixed_source.json, never cached output. Recomputes
actual-source carry failures, a complete small decoder cross-check, positive
size-potential counterexamples, finite prefix/delay tests, nearby entrances,
fixed-seed iid diagnostics and all four control cycles. No universal
supplier, all-height exclusion, tail theorem or independent review is claimed.
"""

import json
from fractions import Fraction
from pathlib import Path
import sys

sys.dont_write_bytecode = True

from tools import Checker, evidence_parser
from util import selection as s

HERE = Path(__file__).resolve().parent


def small_decoder():
    states = {(0, 0)}
    count = 0
    for i in range(1, 13):
        states = ({(3*m, b+1) for m, b in states}
                  | {(m+(1 << (i-1)), b) for m, b in states})
        for j in range(16):
            m, _ = s.source_numerators(s.bits_at(j, i))[-1]
            expected = sorted(b for n, b in states if n == m)
            if s.native_representations(j, i) != expected:
                return False, count
            count += 1
    return True, count


def controls():
    rows = []
    for m, kappa, seed, length in ((3, -1, 5, 3), (3, -1, 17, 11),
                                   (5, 1, 13, 7), (5, 1, 17, 7)):
        x = seed
        cycle = []
        for _ in range(length):
            cycle.append(x)
            h = x+1
            y = (m*x+kappa)//2 if x % 2 else x//2
            shifted = Fraction(m*h+kappa+2-m, 2) if x % 2 else Fraction(h+1, 2)
            if shifted != y+1:
                return None
            x = y
        if x != seed or len(set(cycle)) != length or 1 in cycle:
            return None
        rows.append(cycle)
    return rows


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = {}
    checker.check('concrete_meeting_without_zero_defect',
                  Fraction(2, 3)+Fraction(4, 3) == 2
                  and (3*1+1)//2 == 4//2 == 2,
                  'a=1,b=4 merge with r=-1 and Phi=4/3')
    good, count = small_decoder()
    checker.check('complete_small_decoder', good and count == 192,
                  'all words through length 12 versus the odd-count decoder on 16 actual family residues')
    rows = s.cancellation_tests()
    output['cancellation'] = rows
    checker.check('actual_source_constant_failures',
                  [r['first_nonnegative_shadow'] for r in rows] == [20, 473]
                  and all(not p['representable'] for r in rows for p in r['probes'][:3])
                  and rows[0]['probes'][-1]['odd_donor_counts'] == [56, 57]
                  and len(rows[1]['probes'][-1]['odd_donor_counts']) == 22
                  and max(rows[1]['probes'][-1]['odd_donor_counts']) == 586,
                  'positive constants need not belong to the donor language; the known payers are reconstructed')
    actual = s.source_numerators(s.bits_at(s.JSTAR, 475))
    checker.check('positive_carry_above_minimum_still_fails',
                  actual[474][0] >= 1 << 473 and actual[475][0] >= 1 << 474,
                  'the two post-crossing failures are not explained by the least-positive-member bound')
    size = s.algebra()
    output['size'] = size
    checker.check('positive_size_potential_counterexamples',
                  [r['blocks'] for r in size] == [3, 5, 11]
                  and all(r['donor_rank'] < r['source_rank']
                          and r['source_rank'] % 2 == r['donor_rank'] % 2 == 0
                          and r['source_rank'] % 3 and r['donor_rank'] % 3
                          and Fraction(r['size_growth']) > 1 for r in size),
                  'literal OOE blocks return the defect while increasing source size')
    prefix = s.nonperiodic_prefix()
    output['nonperiodic_prefix'] = prefix
    checker.check('aperiodic_rule_finite_prefix',
                  prefix['length'] == 256 and prefix['odd_count'] == 184
                  and prefix['all_shifted_numerators_negative'],
                  'one positive ordinary family member realizes the prescribed 256 letters')
    delay = s.delays()
    output['delays'] = delay
    checker.check('scoped_prefix_delay_panel',
                  [r['delay'] for r in delay if r['cycle'] == 1] == [85, 156, 440, 139, 932]
                  and [r['delay'] for r in delay if r['cycle'] == 17] == [15, 19, 165, 37, 20],
                  'only centers 1,5,7,10 and shifts -64..64; panel meetings need their own entrance price')
    nearby = s.nearby_donors()
    output['nearby'] = nearby
    checker.check('nearby_entrance_diagnostic',
                  nearby['canonical_donors'] == 3333 and not nearby['hits'],
                  'Q=R-2d, d<=5000, source/donor clocks<=1000: no coefficient-zero meeting')
    tail = s.tail()
    output['iid'] = tail
    checker.check('fixed_seed_iid_diagnostic', tail['survivors'] == [186, 135, 83, 56],
                  '256 trials, no claimed tail law or all-integer consequence')
    control_rows = controls()
    output['controls'] = control_rows
    checker.check('full_control_cycles', control_rows is not None,
                  '3x-1 through 5,17 and 5x+1 through 13,17, with their own shifted letters')
    outdir = HERE/'output'
    outdir.mkdir(exist_ok=True)
    (outdir/'selection.json').write_text(json.dumps(output, indent=2)+'\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
