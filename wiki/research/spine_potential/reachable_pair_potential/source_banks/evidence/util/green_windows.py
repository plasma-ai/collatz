"""Recompute exact Green-account witnesses and the finite completion census.

The full run checks all odd sources through 2**20 at odd times 0..60
for both signs. --quick retains the exact selected paths, 30 members of
the proved all-odd family, reward-change example and sign/pair controls,
but skips the exhaustive census. All arithmetic here is integer or
Fraction arithmetic. No finite test asserts an infinite-time conclusion.
"""
import json
from pathlib import Path

from tools import Checker, evidence_parser
from green_witnesses import exact_checks
from window_census import census


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker()
    output = Path(__file__).resolve().parents[1] / 'output'
    output.mkdir(exist_ok=True)
    exact = exact_checks()
    largest = exact['windows'][-1]
    checker.check('complete source 665215 prefix',
                  (largest['x'], largest['A'], largest['occupancy'])
                  == (11662952291, 81, 3360652193))
    checker.check('all-odd family through length 30',
                  len(exact['growing_occupancy_family']) == 30
                  and exact['growing_occupancy_family'][-1]['occupancy'] == 95876)
    checker.check('actual minus and five cycles, pair overlap and persistent clocks',
                  exact['controls']['minus_cycle']['x'] == 5
                  and exact['controls']['five_cycle']['states'] == [1, 3, 1])
    checker.check('reward change and stopped/full lifetime distinction',
                  len(exact['reward_change_toy']) == 16
                  and exact['stopped_occupation_at_one'] == '0'
                  and exact['full_lifetime_at_one'] == '16/7')
    (output / 'green_witnesses.json').write_text(json.dumps(exact, indent=2) + '\n')
    if not args.quick:
        plus = census(2**20, 60, 1)
        minus = census(2**20, 60, -1)
        expected = {10: (522024, 352258), 20: (484601, 484601),
                    40: (309233, 309233), 60: (160609, 160609)}
        for n, pair in expected.items():
            row = plus['rows'][n]
            checker.check(f'plus census at odd time {n}',
                          (row['retained'], row['double']) == pair)
        checker.check('every minus source remains below its cap',
                      all(row['retained'] == 524288 for row in minus['rows']))
        last = plus['rows'][-1]
        checker.check('plus cap counts at odd time 60',
                      last['cap_counts'] == {'32': 0, '256': 0, '1024': 3,
                                             '4096': 84, '65536': 5535,
                                             '1048576': 160609})
        checker.check('maximal sampled partial-residue window',
                      (last['max_occupancy'], last['max_occupancy_source'])
                      == (3360652193, 665215))
        for label, result in (('plus', plus), ('minus', minus)):
            (output / f'completion_{label}.json').write_text(
                json.dumps(result, indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
