"""Exact canonical endpoints, conductor splits and full-source collision guards.

Run from the repository root with uv run --no-sync python -O and this path.
Full and quick modes coincide. Expected under one minute and 2 GiB.
Dependencies: Python standard library and tools.Checker/evidence_parser.
All decisive calculations use integers and Fraction arithmetic. Checks all
binary words through length 12 for p=3,5; nine integer boundaries; six finite
conductor splits at s=2; original 27's deep head; signed periodic twins;
the 115/57 model inequality; shifts through width 8; suffixes through width
16 on 27,31; the 39-symbol witness; and finite three/five-map controls.
No census proves the unknown uniform deep occupation estimate. The written
proof supplies all-depth identities and the subcritical range 1<s<2.
"""

import importlib.util
import json
from pathlib import Path

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / 'util' / f'{name}.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main():
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    collisions = load('collision_checks')
    transport = load('transport_checks')
    conductor = load('conductor_checks')

    # Any failed obligation in a helper raises even under python -O.
    entry = transport.main()
    checker.check('complete canonical entry and collision-class identities',
                  entry['integer_entry_checks'] == 147420
                  and entry['collision_classes'] == 2398
                  and entry['example_class_weighted_error_s2'] == '3/32')
    split = conductor.check()
    checker.check('finite conductor split, original-27 head and signed controls',
                  len(split['finite_split']) == 6
                  and split['source27']['deep']
                  and split['fair_model_counterexample'])
    windows = collisions.main()
    checker.check('original-27 full JOIN and fixed-count cycle-tail obstruction',
                  windows['original27']['first_join'] == 59)
    all_widths = {
        n: collisions.window_tests(n, 3, 1, 59 if n == 27 else 56, range(1, 17))
        for n in (27, 31)
    }
    first = all_widths[27]['first_improving_window']
    checker.check('first local collision fails the entire original conductor',
                  (first['t'], first['h'], first['prefix_P'], first['candidate'])
                  == (26, 23, 17, 444)
                  and first['full_guard_remainder'] == 1
                  and not first['full_lift'])
    checker.check('all suffix widths through 16 retain the full-prefix obstruction',
                  all(row['full_prefix_lifts'] == 0
                      for result in all_widths.values() for row in result['summary']))
    checker.check('reported local window counts on original 27',
                  [row['improving_windows'] for row in all_widths[27]['summary']
                   if row['width'] in (4, 8, 12, 16)] == [9, 15, 15, 14])
    checker.check('minus cycle maximal carry on every tested window',
                  all(row['maximal_C'] == row['windows']
                      for result in windows['minus3'] for row in result['summary']))
    expected = ([47, 70, 87], [47, 71, 87])
    checker.check('five-map finite collisions retain their original prefix guard',
                  all([row['improving_windows'] for row in result['summary']
                       if row['width'] in (8, 12, 16)] == counts
                      and all(row['full_prefix_lifts'] == 0 for row in result['summary'])
                      for result, counts in zip(windows['plus5'], expected)))
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'exact_checks.json').write_text(json.dumps(
        dict(entry=entry, split=split, windows=windows, all_widths=all_widths),
        indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
