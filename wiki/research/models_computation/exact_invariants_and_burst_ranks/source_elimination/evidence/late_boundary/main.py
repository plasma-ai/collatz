"""Exact evidence for L11641 and L11642 at their stated scopes.

Run: uv run --no-sync python -O <this path> from the repository root.
The full default checks the fixed original, literal entry identities,
all-sign transfer constants, all 8196 exceptional templates through cut
1024, ordinary endpoint inequalities, complete excess 12/24/32 decisions,
and a positive partial-O calibration with original price and both clocks.
It also checks finite static/dynamic ancestry refinements and independent
endpoint/carry enumerations. Integer/Fraction arithmetic only; dependencies
are the standard library and tools.Checker/evidence_parser. Required inputs
are assets/fixed_source.json and ../late_donors/assets/long_words.json.
Typical runtime is about one minute, with memory below 1 GiB. Generated
reports go only to ignored output/. There is no reduced default or cached
PASS input. Infinite assertions depend on the written proofs, and no
unrestricted cut, excess, donor, or Collatz conclusion is checked here.
"""

import json
from pathlib import Path

from tools import Checker, evidence_parser
from util import (
    acyclic_corrector,
    anchor29,
    boundary,
    dynamic_shadow,
    endpoint_compiler,
    first_departure,
    inverse_search,
    positive_cut_transfer,
    review_checks,
    shadow_escape,
    trit_lift,
)

HERE = Path(__file__).resolve().parent


def source_checks():
    need = boundary.need
    N0, P, D, C0 = boundary.N0, boundary.P, boundary.D, boundary.C0
    j = boundary.fixed_case()['j']
    need((N0, P, D, C0) == (181549864782, 188286357654, 3**23, 452462283127),
         'literal original progression')
    N = N0 + P*j
    A = 2*N//3 + 2
    need(N == 274803312333418196390772706189762998721715214084347692742606982844310604333461945046530952,
         'the specified fixed original exponent')
    need(N % 6 == 0 and pow(2, N+36, 3**24) == C0 % 3**24,
         'one integral odd original divisible by three')
    need(2**39 > D > 2**36 and C0 > D,
         'strict leading lower and upper original price bounds')
    need(N-3 > (C0-D).bit_length(), 'signed constant cannot defeat lower price')
    word = 'OOE'*10+'EOOO'
    length, odds, constant = boundary.affine(word)
    need((length, odds, constant) == (34, 23, C0-5*2**34), 'complete source entrance identity')
    modulus = 2**34
    nmod = (pow(2, N+36, modulus)-C0)*pow(D, -1, modulus) % modulus
    boundary.physical(nmod, word)
    need(A-1024 >= 1000*1025 and A+1024 < N-3 and A//200 >= 32,
         'all finite-cut transfer and combined-excess hypotheses')
    odd_rows = []
    for small_N in (6, 12, 18, 24, 30, 60, 120):
        B = 2*small_N//3+1
        H = 3**B-9
        for k in range(small_N//3+1):
            f = B-2*k
            need(H == 2**(3*k)*3**f-9, 'odd-reserve critical phase')
            need(2*H-1 == 2**(small_N+(5-3*f)//2)*3**f-19,
                 'odd-reserve exit20 identity')
            need(H % 3 == 0, 'first literal odd-reserve O'); H = 2*H//3
            if f == 1:
                break
            f -= 1
            need(2*H-1 == 2**(small_N+2-3*f//2)*3**f-13,
                 'odd-reserve exit14 identity')
            need(H % 3 == 0, 'second literal odd-reserve O'); H = 2*H//3
            H = 2*H-1
        need(H == 2**(small_N+1)-6, 'odd-reserve boundary; no price transfer')
        odd_rows.append(small_N)
    # A chosen early cut need not admit any smaller canonical donor.
    need(boundary.physical(3, 'O') == 5, 'rank-four early cut')
    need(boundary.physical(3, 'OOEE') == 2, 'rank-four later meeting')
    need(boundary.physical(1, 'OE') == 1, 'only smaller canonical head has cycle one-two')
    return dict(j=j, N=N, A=A, odd_reserve_identity_cases=odd_rows)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    output = HERE/'output'
    output.mkdir(exist_ok=True)

    def run(name, function, predicate=lambda result: True):
        try:
            result = function()
            ok = predicate(result)
            (output/(name+'.json')).write_text(json.dumps(result, indent=2, default=str)+'\n')
        except Exception as error:
            checker.check(name, False, str(error))
            return False
        return checker.check(name, ok, 'coverage or witness mismatch')

    legs = [
        ('fixed_source', source_checks, lambda r: len(r['odd_reserve_identity_cases']) == 7),
        ('negative_shadows', shadow_escape.run_checks,
         lambda r: r['ancestor_prefix_tests'] == 48012 and [x['leaves'] for x in r['entries']] == [2, 7, 45, 340, 18833]),
        ('anchor29', anchor29.run_checks,
         lambda r: len(r['ancestry_paths']) == 28 and r['finite_shadow_prefixes'] == 3109
         and r['even_cutoff'] == 35),
        ('all_sign_transfer', positive_cut_transfer.run_checks,
         lambda r: r['positive_shadow_tests'] == {'ordinary_prefixes': 54771, 'literal_steps': 103680}
         and r['zero_carry_tests'] == {'formal_words': 32767, 'literal_zero_carry_donors': 80}
         and len(r['controls']) == 4 and r['exceptional_panel']['templates'] == 8196
         and r['first_positive_shifted_cut'] == 473 and r['first_positive_physical_cut'] == 483),
        ('first_departure', first_departure.first_tests,
         lambda r: len(r['ancestry_paths']) == 27 and len(r['literal_cycle_tests']) == 7),
        ('static_ancestry', acyclic_corrector.run_checks),
        ('dynamic_ancestry', dynamic_shadow.run_checks,
         lambda r: sum(x['checks'] for x in r['results']) == 8573
         and sum(x['prefixes'] for x in r['results']) == 650
         and all(not x['unresolved'] for x in r['results'])),
        ('endpoint_inequality', endpoint_compiler.first_test, lambda r: r == 1555),
        ('long_guard_calibration', boundary.calibrate,
         lambda r: len(r['cases']) == 10 and len(r['cycles']) == 4),
        ('independent_enumerations', review_checks.run_checks),
        ('one_even_block_lift', trit_lift.run_checks,
         lambda r: r['root_odd_valuation'] == 4 and r['price_failures'] == 320 and not r['nonfailures']),
        ('eleven_center_panel', lambda: boundary.unpriced(boundary.FIXED_J, 1024),
         lambda r: [(x['center'], x['d'], x['t']) for x in r['hits']] == [(10, 0, 1)]),
        ('boundary_odd64', lambda: inverse_search.run(boundary.FIXED_J, 36, 64, 20000000, float('inf'), 2),
         lambda r: r['complete'] and r['hit'] is None and r['nodes'] == 14099049
         and r['unexplored_stack'] == 0),
    ]
    for leg in legs:
        if not run(*leg):
            return checker.finish()
    for e, expected in [(12, (119, 507, 6, 78, 82)),
                        (24, (285, 125195, 481, 3574, 13428)),
                        (32, (395, 4372898, 9280, 67224, 486455))]:
        def expected_decision(row, expected=expected):
            return (row['complete'] and row['hit'] is None
                    and row['visited_roots'] == row['total_roots']
                    and tuple(row[k] for k in ('total_roots', 'ordinary_endpoints_tested',
                                              'eligible_endpoints', 'nodes', 'max_endpoint_bound')) == expected)
        if not run('endpoint_excess_'+str(e), lambda e=e: endpoint_compiler.decision(e), expected_decision):
            return checker.finish()

    def calibration(row):
        hit = row['hit']
        return (hit is not None and hit['carry']['whole_residual_word'] == boundary.DATA['calibration_word']
                and hit['carry']['p'] == 27 and hit['carry']['q'] == 13
                and hit['carry']['source_clock'] == row['N']+36
                and hit['carry']['donor_clock'] == row['N']+42
                and row['nodes'] == 409)
    if not run('partial_odd_calibration', lambda: endpoint_compiler.decision(27, 25), calibration):
        return checker.finish()
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
