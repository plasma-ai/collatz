"""Replay the finite replacement tests alongside the current-row sketch.

Default: sparse and larger-depth greedy seed blocks, all certified normal
cuts through n=200, and integer/rational approximation profiles through
200 bits. About one second, exact arithmetic with python-flint. --quick
retains the small approximation profile and omits both greedy constructions.
These tests neither prove H1 for a seed nor refute a cofinal size supplier.
"""

from pathlib import Path
from fractions import Fraction as F
import sys

wiki = Path(__file__).resolve().parents[6]
sys.path.insert(
    0, str(wiki / 'theory/g1_tower/L3356_short_contact_primitive_witness/evidence/util')
)
sys.path.insert(0, str(Path(__file__).parent / 'util'))
from tools import evidence_parser
from checks import CHECKER, check
from seed_profiles import sparse_blocks, integer_profile


def main():
    args = evidence_parser(__doc__).parse_args()
    if not args.quick:
        for mode, ones, shallow, cuts, bits in (
            ('sparse', [8, 16, 31], 298, 197, 207),
            ('pd_scale', [52, 201, 744], 0, 130, 1360),
        ):
            row = sparse_blocks(mode)
            check(
                [s['ones'] for s in row['stages']] == ones, 'exact seed-block popcounts'
            )
            check(
                row['middle_shallow_pd_count'] == shallow,
                'declared finite shallow pd count',
            )
            check(
                not row['fixed_bank_2_to_89_pass'],
                'both finite words fail the prescribed real envelope',
            )
            required = F(row['required_real_chart_bank'])
            check(
                2**bits < required < 2 ** (bits + 1),
                'exact finite required-bank bracket',
            )
            check(len(row['normal_cuts']) == cuts, 'declared certified normal cuts')
            selected = next(r for r in row['normal_cuts'] if r['n'] == 24)
            check(selected['M'] == 58, 'normal-cut original source precision')
            lower2 = F(selected['normalized_minimum_lower_square'])
            check(
                lower2**5 > 2 ** (4 * 24 + 30),
                'finite lower bound exceeds the normal target by more than three bits',
            )
    profile = integer_profile()
    check(profile['maximum']['M'] == 176, 'exact nearest-integer maximum location')
    row = profile['rational_maximum']
    check(
        (row['M'], row['u'], row['v']) == (37, '-259', '746'),
        'exact odd-denominator rational profile maximum',
    )
    check(
        profile['longest_bit_block']['length'] == 9,
        'declared finite seed-bit block length',
    )
    print(
        'Finite replacement probes passed; all asymptotic alignment questions remain open.'
    )
    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
