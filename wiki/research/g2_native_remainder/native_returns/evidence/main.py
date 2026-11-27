"""Exact native-return and count/carry checks for L9154-L9155.

Run from the repository root:
uv run --no-sync python wiki/research/g2_native_remainder/native_returns/evidence/main.py
Integer/Fraction arithmetic; floating point occurs only in unused diagnostic
fields of formal-word controls. Full and --quick have identical coverage.
Expected runtime: seconds, under 4 GiB. No infinite supplier is asserted.
"""

from util import obligations, returns, state_controls
from util.obligations import require

from tools import Checker, evidence_parser


def return_tests():
    fixtures = [
        (463964, 47120, '01', 17, [4], 1),
        (572072, 58100, '100', 291, [2, 10, 11], 3),
        (
            42663920682412258583204444,
            4333054444307495012356700,
            '000011101000',
            1612,
            [2, 11, 12],
            4,
        ),
    ]
    for source, smaller, word, edges, lengths, anywhere in fixtures:
        row = returns.test_source(source, smaller, word)
        require(row['all_return_edges'] == edges, 'complete return graph')
        require(
            [r['length'] for r in row['longest_chain_from_initial']] == lengths,
            'longest return chain from the original',
        )
        require(row['longest_chain_anywhere'] == anywhere, 'all starting anchors')
    bank = returns.packing_endpoint_tests()
    require(bank['zero_endpoints_tested'] == 4983, 'complete ordinary endpoint bank')
    require(bank['successful_certificates'] == 1290, 'ordinary certificate coverage')
    words = returns.exhaustive_word_packing()
    require(
        [r['finite_score_max'] for r in words] == [33, 45, 45, 87, 117],
        'complete finite-word packing scores',
    )
    controls = returns.control_tests()
    require(
        controls['minus_product_at_21'] == '4782969/2097152',
        'exact negative-forcing control',
    )
    print('  4983 ordinary endpoints; all packing words through 140 letters')
    print('  complete return graphs: 17, 291, 1612 edges; no infinite supplier')


def state_tests():
    lifts = state_controls.recurrence_lifts()
    require(
        [r['repeats'] for r in lifts] == [1, 2, 5, 10, 20, 50],
        'all prescribed positive lifts',
    )
    require(lifts[3]['endpoint'] == '8581881500510773257', 'long lift endpoint')
    loops = state_controls.branching_seed_loops()
    require(
        loops['ordinary_finite_lift']['native_steps'] == 103,
        'guarded half-original branching prefix',
    )
    require(
        all(r['largest_carry'] == '7' for r in loops['loops']),
        'exact branching carry bound',
    )
    packing = state_controls.ordinary_packing()
    require(packing['checks'] == 9801, 'all nonrepeated ordinary prefixes')
    clocks = state_controls.product_clocks()
    require(
        [r['first_missing'] for r in clocks] == [3, 5, 6],
        'complete product-clock supply failures',
    )
    require(
        clocks[2]['maximum_product'] == '1162261467/33554432',
        'full product maximum of the twelve-block fixture',
    )
    coefficients = state_controls.compact_coefficients()
    require(
        [r['ternary_exponent'] for r in coefficients] == [7, 64, 631],
        'separately unbounded exponents with compact quotient',
    )
    state_controls.control_cycles()
    formal = state_controls.balanced_formal_prefix()
    require(formal['zeros'] == 1000, 'balanced formal-word coverage')
    print('  exact recurrent carry lifts, branching prefix and variable clocks')


def main():
    evidence_parser(__doc__).parse_args()
    result = Checker()
    for name, run in [
        ('finite native-return certificates and controls', return_tests),
        ('count/carry recurrence and scoped rigidity controls', state_tests),
    ]:
        try:
            run()
        except Exception as error:
            result.check(name, False, f'{type(error).__name__}: {error}')
        else:
            result.check(name, True)
    result.check('all internal exact obligations', obligations.checks.passed)
    return result.finish()


if __name__ == '__main__':
    raise SystemExit(main())
