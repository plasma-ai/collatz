"""Path-based exact evidence for the arithmetic continuation arguments."""

import contextlib
import importlib
import importlib.util
import io
import json
from fractions import Fraction as F
from pathlib import Path
import sys

from tools import Checker

import height
import records
import returns
import runs
import stopping

PAID = Path(__file__).resolve().parents[4]


def phase_controls():
    spec = importlib.util.spec_from_file_location(
        'asymptotic_phase_inputs', PAID/'evidence/util/__init__.py',
        submodule_search_locations=[str(PAID/'evidence/util')])
    if spec is None or spec.loader is None:
        raise RuntimeError('The retained finite-phase package is missing')
    package = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = package
    spec.loader.exec_module(package)
    phase = importlib.import_module('asymptotic_phase_inputs.finite_phase')
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        phase.run()
    records = [json.loads(line) for line in output.getvalue().splitlines()]
    return (sum(row['test'] == 'paid' for row in records) == 11
            and sum(row['test'] == 'cuts' for row in records) == 4)


def run(section='all'):
    if section not in {'all', 'height', 'relaxed', 'width', 'stopping', 'profile',
                       'records', 'chains', 'returns', 'runs'}:
        raise ValueError(section)
    check = Checker()
    cases = json.loads((PAID/'evidence/assets/inputs.json').read_text())['finite_optima']

    if section in {'all', 'height'}:
        rows = [height.finite_shadow(case) for case in cases]
        floors = height.ge_shifted_product()
        ge = [height.ge_width_tests(k) for k in (6, 12, 20)]
        native_five = [height.five_control(m) for m in (7, 9)]
        check.check('eleven exact optima keep their original and full height product',
                    len(rows) == 11 and all(F(row['product_min']) == 1 for row in rows))
        check.check('shifted GE products retain their complete native normalization',
                    floors == {'shifted_product_lower': '17/115',
                               'shifted_product_upper': '43/115'}
                    and len(ge) == 3)
        check.check('native-five finite positive shadow has its own floor',
                    all(F(row['product_min']) == F(1, 3) for row in native_five))
        stress = [height.stress(m) for m in (63728127, 217740015)]
        check.check('two named ordinary originals have exact first dips and safe height sizes',
                    [row['sigma'] for row in stress] == [376, 395]
                    and [row['max_state_bits'] for row in stress] == [39, 41])
        xs, ls, _, _ = height.trace(5, 3, sign=-1)
        check.check('native minus keeps the positive cycle with the opposite shadow sign',
                    xs == [5, 7, 10, 5] and ls[-1] == F(9, 8))

    if section in {'all', 'relaxed'}:
        row = height.relaxed_unbounded_shadow()
        check.check('ten exact stages retain the rational guard failure and shadow lower bounds',
                    row['states'] == 2267 and row['first_wrong_input_time'] == 2
                    and row['gamma_increment_majorant'] == '2592/6049'
                    and row['stages'][-1]['zeros'] == 377)

    if section in {'all', 'width'}:
        rows = [height.width_tests(p, q, k)
                for p, q in ((9, 8), (2187, 2048)) for k in (6, 12, 20)]
        ge = [height.ge_width_tests(k) for k in (6, 12, 20)]
        patterns = [height.all_short_patterns(p, q)
                    for p, q in ((9, 8), (2187, 2048))]
        universal = height.universal_width_countercontrol()
        check.check('each required language has a full-width positive native length-42 control',
                    all(row['exceeds_one_over_p'] for row in rows if row['k'] == 20)
                    and all(F(row['separation_lower']) > F(1, 243) for row in ge))
        check.check('all short binary carry patterns retain full source admission',
                    [row['patterns'] for row in patterns] == [510, 510])
        check.check('the universal two-over-p exclusion has its positive ceiling control',
                    universal['first_states'] == [1, 2, 3, 5, 8, 12, 18, 27, 41, 62, 93, 140]
                    and height.parity_block(-5, '110') == -5
                    and height.parity_block(-17, '11110111000') == -17)

    if section in {'all', 'stopping'}:
        rows = [stopping.finite_consumer(case['m'], case['H']) for case in cases]
        cycles = [stopping.cycle(1, 3, 1, 2), stopping.cycle(5, 3, -1, 3),
                  stopping.cycle(1, 5, 1, 5)]
        check.check('every prefix price and full original carry is retained at all eleven optima',
                    len(rows) == 11
                    and all(row['optimum'] == case['optimum']
                            for row, case in zip(rows, cases)))
        check.check('the polynomial degree and conditional small moment have exact margins',
                    F(16, 15)**7 > F(3, 2)
                    and 2*F(483, 500)**21 < 1 and F(8, 169) < F(1, 21))
        check.check('native cycle contractions distinguish the signs and multiplier',
                    [row['rho'] for row in cycles] == ['3/4', '9/8', '25/32']
                    and F(5, 2) > F(8, 5))

    if section in {'all', 'profile'}:
        row = stopping.profile_tests()
        a, q = F(483, 500), F(8, 5)
        check.check('every ordinary interval through8192 retains the stated finite-precision bound',
                    row['intervals_through'] == 8192
                    and row['native_failure'] == dict(m=8, actual_sigma=1, artificial_sigma=2))
        check.check('the complete large-scale cube counts force the claimed divergent moment',
                    [item['exact_mean_lower'] for item in row['scales']]
                    == ['8', '128', '32768', '2147483648'])
        check.check('all tail and cutoff comparisons have exact rational directions',
                    a**3 > F(1, 4) and a**6 > F(1, 2)
                    and 108289**2 > 3*62500**2
                    and q**22 > 3**9 and q**8 > 3**3
                    and q**20 < 3**9 and q**2 < 3)

    if section in {'all', 'records'}:
        rows = [records.finite_case(case) for case in cases]
        maps = records.four_step_table()
        births = records.fresh_valuation_births()
        controls = records.native_controls()
        check.check('eleven original record bounds and complete shifted products are exact',
                    len(rows) == 11 and all(row['rounding_paid'] for row in rows))
        check.check('all sixteen overlaps keep fresh three-adic valuations and their full signed charge',
                    len(maps) == 16 and len(births['three_step_rows']) == 6
                    and len(births['unit_five_step_rows']) == 5)
        check.check('shifted-product controls retain native sign and multiplier',
                    controls['minus']['rho'] == '9/8'
                    and controls['five']['first_aligned_violation'] == 12)

    if section in {'all', 'chains', 'returns'}:
        rows = returns.fixed_cases()
        controls = returns.controls()
        check.check('eleven primitive decompositions and complete original chain-cut charges hold',
                    len(rows) == 11
                    and rows[4]['maximum_primitive_odd'] == 35
                    and rows[7]['maximum_primitive_odd'] == 233
                    and rows[7]['cover']['bad_links'] == 65)
        check.check('first-selected failure, reflected sign and native-five ceiling stay explicit',
                    controls['first_selected_failure']['marker_cost'] == '4/9'
                    and controls['minus_even_charge'] == '-4/9'
                    and controls['five_primitive_ceiling'] == '5/2')
        if section in {'all', 'returns'}:
            family = returns.high_interior_family()
            check.check('native primitive height family pays price one at every original prefix',
                        len(family) == 9 and family[-1]['h'] == 320
                        and family[5]['peak_over_endpoint'] == '8388608')

    if section in {'all', 'runs'}:
        rows = runs.run(cases, PAID.parents[3])
        check.check('run-payment failures keep their literal originals and all prefixes',
                    len(rows['local']) == 6 and len(rows['nested']) == 7
                    and [r['R'] for r in rows['primitive']]
                    == [6, 12, 18, 24, 48, 95, 189, 377]
                    and all(r['N'] == 1 for r in rows['primitive']))
        check.check('primitive run and finite consumer trials retain all eleven originals',
                    len(rows['finite']) == 11
                    and rows['stress'][0]['sigma'] == 16250)

    if section == 'all':
        check.check('selected original mu0 corrections and native phase controls are retained',
                    phase_controls())
        xs, _, _, _ = height.trace(27, 27)
        cores = [(x+1)//2**height.vp(x+1, 2) for x in xs]
        check.check('repeated odd cores belong to the same original27',
                    cores[1] == cores[26] == 21 and cores[2] == cores[27] == 63)
        xs, ls, _, sigma = height.trace(27, 60)
        first = next(u for u in range(5, sigma) if ls[u] < ls[4])
        check.check('cutting at binary precision need not leave a live suffix',
                    first == 58 and xs[4] == 47 and xs[58] == 46
                    and ls[58] == F(450283905890997363, 288230376151711744)
                    and ls[58]/ls[4] == F(16677181699666569, 18014398509481984))
        discovery = stopping.synchronous_discovery()
        check.check('the bounded synchronous collision screen keeps its finite scope',
                    discovery['live_prefixes'] == 49373 and not discovery['collisions'])
    return check.finish()
