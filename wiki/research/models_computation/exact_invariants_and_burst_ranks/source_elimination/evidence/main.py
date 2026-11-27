"""Exact finite evidence for L5250-L5253 and the guarded-merger experiments.

Run from the repository root with uv run --no-sync python followed by this path.
Uses integers and fractions, the shared Checker, and the retained sparse-core
integer implementation. Checks 200 inverse and 200 forward calibrations;
the full 145-source panel at depths 1,2,4,8; four fixed-depth packet lifts;
all smaller direct incoming parents for odd d<=41; all m<3**d at d=1,3,5,7,9;
two explicit packet exits; the stated bounded direct and multiple-inverse
screens; the uniform-potential constants and 57,315 cut nodes; both six-bit
adaptive guard partitions; and all native controls. The adaptive witnesses
are read from assets and exactly regenerated. There is no hidden external
input or output file. Full run only, expected to take a few seconds.
Universal statements rest on the written proofs. In particular these tests
do not prove extinction, arbitrary ancestor absence, or a density estimate.
"""

import json
from pathlib import Path

from tools import evidence_parser
from util import adaptive, barrier, multiburst, packets, stages, ternary
from util.common import checker, check


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    stage = stages.run()
    check(stage['inverse_calibration']['tested'] == 200, 'inverse calibration domain')
    check(stage['forward_calibration']['tested'] == 200, 'forward calibration domain')
    check(stage['finite_panel']['states'] == 145, 'source panel domain')
    check([row['remaining_states'] for row in stage['finite_panel']['stages']] == [21, 13, 8, 3],
          'finite panel residual counts')
    powers = ternary.run()
    check([row['D'] for row in powers['ternary_power_traps']] == [11, 267, 7435, 15627],
          'specified lifted exponents')
    check(all(row['smaller_predecessors'] == 0 for row in powers['all_smaller_integer_checks']),
          'complete finite smaller-integer domain')
    packet = packets.run()
    check([row['D'] for row in packet['packet_exit_examples']] == [5643, 50443],
          'specified expanding-exit exponents')
    check(all(not row['contracting_candidates'] for row in packet['symbolic_inverse_screen']),
          'bounded direct-inverse screen result')
    uniform = barrier.run()
    nodes = sum(row[key]['total_cut_nodes'] for row in uniform['cut_regressions']
                for key in ('canonical_fiber_endpoint', 'other_fiber_endpoint'))
    check(nodes == 57315, 'full declared inverse-cut domain')
    inverse = multiburst.run()
    check(all(not row.get('before_forward_reduction', False)
              for family in inverse for row in family['meeting_points'] if row['certificates']),
          'no new finite-budget fork before forward reduction')
    guards = adaptive.run()
    retained = json.loads((Path(__file__).parent / 'assets/adaptive_guards.json').read_text())
    check(guards == retained, 'exact retained guard words and residues')
    check([row['odd_meetings_examined'] for row in guards] == [46, 46], 'guard meeting domain')
    check([row['integer_cut_leaves_examined'] for row in guards] == [14760, 35309],
          'guard cut-leaf domain')
    check(all(not row['forks'] for row in guards), 'bounded guard search found no new fork')
    check([sum(t['reason'] == 'depth_cap' for t in row['terminals']) for row in guards] == [30, 30],
          'unresolved guards retained without success classification')
    print(json.dumps({'source_panel': 145, 'cut_nodes': nodes,
                      'unresolved_guard_branches': [30, 30], 'native_cycles': 4}))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
