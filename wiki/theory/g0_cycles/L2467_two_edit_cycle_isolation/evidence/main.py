"""Regenerate the exact finite certificate for L2467.

Default and --quick check the same declared scope. The infinite comparison
is a proof using L2921, not a finite test extrapolated to all periods.
"""
from pathlib import Path
import json
import sys
from tools import evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from checking import CHECK, need
import isolation
import profiles


def main():
    evidence_parser(__doc__).parse_args()
    cf, successor = isolation.cf_certificate()
    failures = isolation.finite_height_comparison()
    isolation.small_cycles()
    transfer_checks = isolation.controls_and_height_transfer()
    need(transfer_checks == 17590, 'complete finite height-transfer domain')
    need(cf[-1][2] == 111202 and successor == 1, 'continued-fraction coverage')
    for word, q, b in (((1, 2), 3, -1), ((1, 1, 1, 2, 1, 1, 4), 3, -1),
                       ((1, 3, 3), 5, 1), ((1, 1, 5), 5, 1)):
        profiles.run_rows(word, isolation.cycle(word, q, b), q, b)
    mountains = profiles.mountain_profiles()
    for row in mountains:
        word = tuple(row['exponents'])
        need(len({word[i:] + word[:i] for i in range(len(word))}) == len(word),
             'primitive mountain profile')
    survivors = [r['K'] for r in mountains if r['three_site_height'] and
                 r['minimum_above_33'] and r['all_run_pins_at_least_one']]
    need(survivors == [94, 147, 200], 'exact size-only mountain countermodels')
    pair = profiles.pair_maximum_countermodel()
    interiors = profiles.cross_segment_identities()
    need([(r['common_windows'], r['longest']) for r in interiors if r['positive']] == [(667, 19)],
         'three-interior shared-window test')
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'certificate.json').write_text(json.dumps(dict(
        cf=cf, successor=successor, height_failures=failures,
        height_transfer_checks=transfer_checks, small_minimum_ceiling=387,
        mountains=mountains, pair_height_countermodel=pair, three_interiors=interiors), indent=2) + '\n')
    print('All finite height exceptions have periods at most 31; periods through 40 have minimum below 387.')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
