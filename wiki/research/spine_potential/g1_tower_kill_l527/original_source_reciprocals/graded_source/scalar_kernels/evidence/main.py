"""Regenerate complete source transport, scalar kernels and literal matching.

Checks the finite domains declared in the adjacent evidence index: exact
integer transport and content, full HNF kernels, the current-value determinant
identity, assignment dual certificates, one-reset inertia congruences, and
primitive reset-grid collapse, complete interval cores, growing arrowheads,
coupled-cycle content, adjacent-image selection, literal universal-point
contact, adjustable triangular images, complete capped borders, mixed jets,
exact-value sections and actual-root recombination. Python and python-flint are the
dependencies. Integer and rational arithmetic carry every obligation;
floating logarithms are diagnostic only. All inputs are formulaic except
the explicit profile and reset-core witnesses in assets/.

Run from the repository root with:
uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/original_source_reciprocals/graded_source/scalar_kernels/evidence/main.py

Allow several minutes. --quick retains the complete finite domain. Outputs
are regenerated in ignored output/. No infinite ordinary H1 realization or
cofinal height estimate follows from this finite check.
"""

import json
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import subprocess
import sys
import time

from tools import Checker, evidence_parser
from flint import fmpz_mat, fmpz_poly

HERE = Path(__file__).resolve().parent


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains every stated finite input.', flush=True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    checker = Checker()
    flags = ['-O'] if sys.flags.optimize else []
    timings = []
    data = {}
    for name in ('source_transport', 'current_value', 'reset_grids',
                 'reset_cores', 'reset_stars', 'reset_cycles', 'coupled_values',
                 'image_selection', 'point_contact', 'triangular_image',
                 'triangular_band', 'triangular_guards', 'complete_borders'):
        started = time.monotonic()
        result = subprocess.run(
            [sys.executable, *flags, str(HERE / 'util' / (name + '.py'))],
            capture_output=True, text=True, check=False,
        )
        (output / (name + '.txt')).write_text(result.stdout + result.stderr)
        if not checker.check(name, result.returncode == 0,
                             result.stdout[-800:] + result.stderr[-2400:]):
            return checker.finish()
        data[name] = json.loads((output / (name + '.json')).read_text())
        elapsed = time.monotonic() - started
        timings.append(dict(leg=name, seconds=elapsed))
        print(name, 'passed in', round(elapsed, 2), 'seconds', flush=True)

    transport = data['source_transport']
    for key, size in (
        ('transport', 120), ('smith', 20), ('binomial', 9), ('images', 18),
        ('universal', 75), ('jets_and_root_lifts', 48), ('adjacent', 12),
        ('quotients', 9),
    ):
        checker.check('complete transport domain: ' + key,
                      len(transport[key]) == size)
    checker.check('same-source kernel domains',
                  {(r['C'], r['n'], r['N']) for r in transport['quotients']}
                  == {(c, n, 2*n-2) for c in (3, 8, 28) for n in (5, 8, 12)})
    checker.check('all zero-image kernel ranks agree with their lifted kernels',
                  all(r['zero_image_rank'] == r['lower_rank']
                      for r in transport['quotients']))
    checker.check('all actual-root kernel ranks agree with the full quotient',
                  all(r['actual_root_rank'] == r['H_contact_rank']
                      for r in transport['quotients']))

    current = data['current_value']
    checker.check('complete actual-bank determinant grid', len(current['actual']) == 66)
    checker.check('one-reset inertia grid',
                  [r['s'] for r in current['one_reset']] == list(range(1, 25)))
    checker.check('complete nonzero consecutive borders', len(current['profiles']) == 282)
    checker.check('sparse convolution gap tests',
                  [r['a'] for r in current['convolution_fills']] == [4, 8, 16, 32])
    for multiplier, sign, seed, source in ((3, -1, 10, 9), (5, 1, 8, 25)):
        matches = [r for r in current['actual']
                   if (r['p'], r['eta'], r['start'], r['n'])
                   == (multiplier, sign, seed, 3)]
        if checker.check('unique signed or quinary cycle control', len(matches) == 1):
            row = matches[0]
            b, a = map(int, row['coeff'])
            g = int(row['content'])
            checker.check('cycle retains its original source root',
                          row['root'] and g > 0 and abs(a // g) == 1
                          and a * source + b == 0)

    witnesses = json.loads((HERE / 'assets/profile_witnesses.json').read_text())
    checker.check('both explicit profile witnesses', len(witnesses['witnesses']) == 2)
    for want in witnesses['witnesses']:
        matches = [r for r in current['profiles']
                   if (r['family'], r['n']) == (want['family'], want['n'])]
        if not checker.check('unique named full-content profile', len(matches) == 1):
            continue
        got = matches[0]
        checker.check('exact primitive witness, matching and evaluated precision',
                      all(got[key] == value for key, value in want.items()))
        norm = abs(int(got['a'])) + abs(int(got['b']))
        if want['family'] == 'binary_ramp':
            checker.check('binary-ramp witness has exact negative paid gain',
                          not got['evaluated_is_lower_bound']
                          and norm > 1 << got['evaluated_precision'])
        else:
            checker.check('three-ramp witness has a finite gain above 35 bits',
                          got['initial_unit'] and not got['evaluated_is_lower_bound']
                          and norm * (1 << 35) < 1 << got['literal_precision'])

    grids = data['reset_grids']
    checker.check('all triangular collapse grids', len(grids['one_reset']) == 54)
    prefixes = [r for r in grids['two_block'] if r['L'] is None]
    blocks = [r for r in grids['two_block'] if r['L'] is not None]
    checker.check('complete-prefix repair grid and nonzero count',
                  len(prefixes) == 27 and sum(not r['zero'] for r in prefixes) == 27)
    checker.check('two-column-block repair grid and nonzero count',
                  len(blocks) == 270 and sum(not r['zero'] for r in blocks) == 18)
    nonzero = [r for r in grids['two_block'] if not r['zero']]
    checker.check('every nonzero repair has an exact negative primitive margin',
                  len(nonzero) == 45 and all(
                      not r['valuation_capped']
                      and abs(int(r['a'])) + abs(int(r['b'])) > 1 << r['exact_valuation']
                      for r in nonzero))

    cores = data['reset_cores']['rows']
    checker.check('complete two-prefix and pinned families',
                  {(r['base'], r['pinned']) for r in cores}
                  == {(b, False) for b in range(4, 31)}
                  | {(b, True) for b in range(6, 31)})
    stars = data['reset_stars']['rows']
    checker.check('complete growing and aligned arrowhead domain', len(stars) == 18)
    checker.check('literal star residues match the proved late valuation',
                  all(r['exact_v'] == r['binary_denominator'] + r['n'] + 8
                      for r in stars if r['b'] == r['n'] and r['n'] >= 45))
    cycles = data['reset_cycles']['rows']
    checker.check('three complete crossing families',
                  len(cycles) == 30
                  and {r['family'] for r in cycles} == {'unit', 'binary', 'mixed'})
    checker.check('fully coupled tests keep every cofactor',
                  all(len(r['cofactor_support']) == r['n']
                      and not r['forced']['removed']
                      for r in cycles if r['mode'] == 2))
    coupled = data['coupled_values']['rows']
    checker.check('complete all-order-formula coupled domain',
                  [r['b'] for r in coupled]
                  == list(range(2, 41)) + [50, 60, 69, 70, 80, 100])
    checker.check('entire coupled cofactor content is one or five',
                  all(r['cofactor_odd_content'] in (1, 5) for r in coupled))

    pins = json.loads((HERE / 'assets/reset_core_witnesses.json').read_text())
    for label, rows, identity in (
        ('prefix_cores', cores, ('base', 'pinned')),
        ('stars', stars, ('n', 'b')),
        ('positive_narrow', cycles, ('family', 'n', 'b', 'mode')),
        ('coupled_values', coupled, ('b',)),
        ('original_root_capture', data['coupled_values']['root_capture_controls'],
         ('p', 'eta', 'start')),
    ):
        for want in pins[label]:
            matches = [r for r in rows
                       if all(r[key] == want[key] for key in identity)]
            if checker.check('unique complete witness: ' + label, len(matches) == 1):
                checker.check('exact retained arithmetic: ' + label,
                              all(matches[0][key] == value for key, value in want.items()))
    selection = data['image_selection']
    checker.check('complete adjacent-image and modular domains',
                  selection['exact_gcd_cases'] == 101
                  and selection['modular_crosschecks'] == 1212
                  and len(selection['actual_source_controls']) == 16
                  and len(selection['triple_indices']) == 99
                  and {(r['start'], r['width']) for r in selection['lattices']}
                  == {(b, w) for b in (2, 8, 17, 30, 50, 70) for w in (1, 2, 4, 8)})
    for row in selection['lattices']:
        if row['width'] == 2:
            checker.check('two independent finite positive-margin pencils',
                          all((1 << v['exact_v']) > sum(abs(int(x)) for x in v['coefficients'])
                              for v in row['vectors']))
    for prime, power, first in ((7, 2, 1556), (7, 3, 6120), (19, 2, 46389)):
        row = next(r for r in selection['prime_power_lifts']
                   if (r['p'], r['power']) == (prime, power))
        checker.check('first full-prefix prime-power hit', row['first_hits'][0] == first)
    for prime, power in ((7, 4), (19, 3), (19, 4)):
        row = next(r for r in selection['prime_power_lifts']
                   if (r['p'], r['power']) == (prime, power))
        checker.check('finite empty prime-power search',
                      row['first_hits'] == [] and row['search_end'] == 100000)
    checker.check('odd index is not bounded by fifteen in the tested triples',
                  any(r['b'] == 94 and int(r['odd_index']) == 6561
                      for r in selection['triple_indices']))

    point_rows = data['point_contact']['rows']
    point_domain = {
        ('ramp', d, s, m, sum(s + j + 1 for j in range(d + 1)) - 2, None)
        for d, s in ((1, 3), (2, 2), (3, 2), (4, 2)) for m in (d, d + 2)
    }
    point_domain |= {('ramp', d, 0, d, (d + 1) * (d + 2) // 2 - 2, None)
                     for d in (2, 3, 4, 5, 6, 7, 8, 10)}
    point_domain |= {('ramp', d, 0, d, (d + 1) * (d + 2) // 2 - 2 - slack, None)
                     for d in (6, 8, 10) for slack in (d, 2 * d)}
    point_domain |= {('half', d, 0, d, (d + 1) * (d + 2) // 2 - 2 - slack, None)
                     for d in (4, 6, 8, 10) for slack in (0, d)}
    point_domain |= {(profile, d, 0, d, d * (d + 1) // 2 - 1, None)
                     for profile in ('ramp', 'half') for d in (12, 16)}
    point_domain |= {('actual', 3, 2, 3, 16, seed) for seed in (1, 7, 8, 62)}
    checker.check('complete universal-point contact domain',
                  len(point_rows) == len(point_domain) == 38
                  and {(r['source'], r['d'], r['s'], r['m'], r['N'], r['seed'])
                       for r in point_rows} == point_domain)
    for source, degree, common, lower in (
        ('ramp', 7, 47, 51), ('ramp', 8, 58, 80), ('ramp', 10, 84, 171),
        ('half', 6, 36, 37), ('half', 8, 62, 119), ('half', 10, 92, 276),
    ):
        nominal = (degree + 1) * (degree + 2) // 2 - 2
        row = next(r for r in point_rows
                   if (r['source'], r['d'], r['s'], r['N']) == (source, degree, 0, nominal))
        whole = row['odd_saturated_image']
        checker.check('complete odd-saturated first-minimum failure at common precision',
                      whole['rank'] == 2 and whole['common_source_order'] == common
                      and int(whole['first_minimum_square']) >= 1 << (2 * lower)
                      and whole['no_positive_common_order_margin'])

    selected = json.loads((HERE / 'assets/selected_image_witnesses.json').read_text())
    # Independently evaluate the retained output polynomials against a complete
    # literal residue. This does not depend on an LLL implementation selecting
    # the same basis, nor on a cached success field in a generated report.
    def literal_residue(bits, profile):
        modulus = 1 << bits
        q = 2 * pow(3, -1, modulus) % modulus
        result, previous, j = 0, 0, 0
        while True:
            ordinal = j * (j + 3) // 2
            if profile == 'ramp':
                coefficient, order = 1 << j, j
            else:
                after = 1 + ordinal // 2
                coefficient, order = (1 << after) - (1 << previous), previous
                previous = after
            if ordinal + order >= bits:
                break
            result -= coefficient * pow(q, ordinal, modulus)
            j += 1
        return result % modulus

    def value(coefficients, source, modulus):
        result = 0
        for coefficient in reversed(coefficients):
            result = (source * result + coefficient) % modulus
        return result

    pair = selected['coupled_pair']
    checker.check('retained adjacent-pair coordinates and precision',
                  (pair['start'], pair['width'], pair['E'], int(pair['odd_index']))
                  == (70, 2, 3316, 15))
    coefficients = [list(map(int, row)) for row in pair['polynomials']]
    checker.check('retained affine witnesses are independent',
                  len(coefficients) == 2
                  and coefficients[0][0] * coefficients[1][1]
                  != coefficients[1][0] * coefficients[0][1])
    bits = pair['E'] + 32
    source = literal_residue(bits, 'ramp')
    for a, b in coefficients:
        residue = (a * source + b) % (1 << bits)
        checker.check('retained affine witness has complete primitive finite gain',
                      gcd(a, b) == 1 and (abs(a) + abs(b)).bit_length() == 1659
                      and residue != 0 and residue % (1 << pair['E']) == 0)

    wanted = {('ramp', 6): (2, 1), ('ramp', 8): (5, 2),
              ('ramp', 10): (17, 5), ('ramp', 12): (7, 2), ('ramp', 16): (57, 16),
              ('half', 6): (13, 6), ('half', 8): (21, 8),
              ('half', 10): (27, 10), ('half', 12): (29, 12), ('half', 16): (23, 16)}
    checker.check('complete retained finite guard family domain',
                  len(selected['point_families']) == len(wanted)
                  and {(r['source'], r['d']) for r in selected['point_families']} == set(wanted))
    for family in selected['point_families']:
        degree, profile = family['d'], family['source']
        threshold = Fraction(*family['lower_exponent'])
        checker.check('declared finite guard input and bound',
                      family['N'] == degree * (degree + 1) // 2 - 1
                      and threshold == Fraction(*wanted[profile, degree]))
        row = next(r for r in point_rows
                   if (r['source'], r['d'], r['s'], r['N'])
                   == (profile, degree, 0, family['N']))
        checker.check('finite repaired full image and zero-image ranks',
                      len(row['image_hnf']) == degree + 1
                      and row['kernel_dimension'] == degree + 2)
        common = None
        for coefficients in family['polynomials']:
            coefficients = list(map(int, coefficients))
            norm_bits = sum(map(abs, coefficients)).bit_length()
            bits = max(256, family['N'] + norm_bits + 32)
            residue = value(coefficients, literal_residue(bits, profile), 1 << bits)
            checker.check('retained finite guard value is determined', residue != 0)
            if not residue:
                continue
            order = (residue & -residue).bit_length() - 1
            checker.check('retained primitive polynomial pays its actual degree',
                          gcd(*coefficients) == 1 and 0 < len(coefficients) - 1 <= degree
                          and Fraction(order - norm_bits, len(coefficients) - 1) >= threshold)
            polynomial = fmpz_poly(coefficients)
            common = polynomial if common is None else common.gcd(polynomial)
        checker.check('retained complete family has no common source root',
                      common is not None and common.degree() == 0)

    triangular = data['triangular_image']['cases']
    expected = {(profile, d, 0, a * ((d+1)*(d+2)//2) // b if a
                 else (d+1)*(d+2)//2-d-2, None)
                for profile in ('ramp', 'half') for d in (6, 8, 12)
                for a, b in ((1, 2), (2, 3), (0, 1))}
    expected |= {('actual', d, 0, (d+1)*(d+2)//4, seed)
                 for seed in (1, 7, 8, 62) for d in (6, 10)}
    checker.check('complete fractional and backed-off triangular domain',
                  len(triangular) == len(expected) == 26
                  and {(r['source'], r['D'], r['s'], r['N'], r['seed'])
                       for r in triangular} == expected)
    bands = data['triangular_band']['cases']
    expected_bands = {(profile, d, s)
                      for profile in ('ramp', 'half')
                      for d, s in ((6, 3), (8, 4), (8, 8), (12, 6), (12, 12), (16, 8))
                      if profile != 'half' or (d, s) not in ((12, 12), (16, 8))}
    checker.check('complete declared wider-band domain',
                  len(bands) == len(expected_bands) == 10
                  and {(r['source'], r['D'], r['s']) for r in bands} == expected_bands
                  and all(r['N'] == r['V']-r['D']-2 for r in bands))
    guards = data['triangular_guards']['cases']
    checker.check('complete fixed-integer wider-band controls',
                  len(guards) == 4 and {r['seed'] for r in guards} == {1, 7, 8, 62}
                  and all((r['D'], r['s'], r['N']) == (6, 6, 62) for r in guards))
    for row in guards:
        image = row['raw_image']
        if row['seed'] != 62:
            checker.check('fixed-source complete root image',
                          image['rank'] == 6
                          and all(r['actual_value'] == '0' for r in image['outputs']))
        else:
            checker.check('fixed source sixty-three retains its exact gain ceiling',
                          image['rank'] == 7
                          and image['best_nonroot_actual_gain'] == '35/6'
                          and sum(r['actual_value'] == '0' for r in image['outputs']) == 6)

    witnesses = json.loads((HERE / 'assets/triangular_witnesses.json').read_text())
    thresholds = {
        ('ramp', 8, 0): '5', ('ramp', 12, 0): '29/4',
        ('ramp', 8, 4): '39/4', ('ramp', 8, 8): '57/4',
        ('ramp', 12, 6): '57/4', ('ramp', 12, 12): '247/12',
        ('ramp', 16, 8): '73/4', ('half', 8, 0): '43/8',
        ('half', 12, 0): '31/4', ('half', 8, 4): '83/8',
        ('half', 8, 8): '33/2', ('half', 12, 6): '49/3',
    }
    checker.check('twelve retained admissible-root-free families',
                  len(witnesses['families']) == 12
                  and {(r['source'], r['D'], r['s']) for r in witnesses['families']}
                  == set(thresholds))
    for family in witnesses['families']:
        profile, degree, extra = family['source'], family['D'], family['s']
        threshold = Fraction(thresholds[profile, degree, extra])
        checker.check('selected complete-family parameter and threshold',
                      Fraction(family['lower_exponent']) == threshold
                      and family['V'] == (degree+1)*(extra+1)+degree*(degree+1)//2
                      and family['N'] == family['V']-degree-2)
        bits = family['residue_precision']
        source = literal_residue(bits, profile)
        common = None
        for coefficients in family['polynomials']:
            coefficients = list(map(int, coefficients))
            norm_bits = sum(map(abs, coefficients)).bit_length()
            residue = value(coefficients, source, 1 << bits)
            checker.check('retained complete-family value resolved', residue != 0)
            if not residue:
                continue
            order = (residue & -residue).bit_length()-1
            checker.check('retained complete-family primitive price',
                          gcd(*coefficients) == 1
                          and 0 < len(coefficients)-1 <= degree
                          and Fraction(order-norm_bits, len(coefficients)-1) >= threshold)
            poly = fmpz_poly(coefficients)
            common = poly if common is None else common.gcd(poly)
        if common is not None:
            for root in (-1, 1):
                divisor = fmpz_poly([-root, 1])
                while common.degree() > 0 and common(root) == 0:
                    quotient, remainder = divmod(common, divisor)
                    checker.check('only known inadmissible factors removed', not remainder)
                    common = quotient
        checker.check('family excludes every common admissible integer root',
                      common is not None and common.degree() == 0)

    borders = data['complete_borders']
    orders = (12, 20, 27, 35, 44, 54, 62, 65)
    border_domain = {(kind, seed, n, n1)
                     for kind, seed in (('ramp', None), ('half', None), ('actual', 62), ('actual', 27))
                     for n, n1 in zip(orders, orders[1:])}
    checker.check('complete capped-border domain',
                  len(borders['cases']) == len(border_domain) == 28
                  and {(r['source'], r['seed'], r['N'], r['N1']) for r in borders['cases']}
                  == border_domain)
    for key, count in (('count', 944), ('integral_but_capped_fail', 559), ('capped_compatible', 5)):
        checker.check('exact complete capped-border outcomes: ' + key,
                      sum(r['fiber_checks'][key] for r in borders['cases']) == count)
    checker.check('rank loss is retained at the last fixed cap',
                  all(r['rank_new'] == 5 and 'jets_after' not in r
                      for r in borders['cases'] if r['N1'] == 65))
    checker.check('all sharp inverse controls retained',
                  borders['controls'] == {'multipliers': [3, 5], 'lengths': [1, 2, 4, 8, 16, 32]})
    checker.check('all three complete cycle images retain their root kernel',
                  len(borders['cycle_controls']) == 3
                  and {(r['a'], r['C'], r['image_rank']) for r in borders['cycle_controls']}
                  == {(3, 2, 4), (3, -4, 4), (5, 4, 4)})
    for seed, split in ((62, (18, 15, 3)), (27, (22, 13, 9))):
        row = next(r for r in borders['cases']
                   if (r['source'], r['seed'], r['N'], r['N1']) == ('actual', seed, 54, 62))
        checker.check('complete value and root index split',
                      tuple(row[k] for k in ('image_index_bits', 'value_index_bits', 'root_index_bits')) == split)
    constructed = [r for r in borders['cases'] if 'constructed_value_one' in r]
    checker.check('twelve exact-value constructions', len(constructed) == 12)
    for row in constructed:
        record, C = row['constructed_value_one'], row['seed']+1
        coefficients = list(map(int, record['polynomial']))
        norm = sum(map(abs, coefficients))
        integer_value = sum(c*C**k for k, c in enumerate(coefficients))
        checker.check('independent exact-value and original-norm evaluation',
                      integer_value == 1 << record['E'] and norm == int(record['norm'])
                      and Fraction(record['lower_bound']) <= norm <= Fraction(record['upper_bound']))

    # Replay the stated mixed-jet witness, without relying on a newly selected
    # LLL vector. The complete old/new images are reconstructed from their full
    # normalized Hasse bases, including every mixed relation.
    witness = witnesses['mixed_jet_witness']
    row = next(r for r in borders['cases']
               if (r['source'], r['N'], r['N1']) == ('ramp', 44, 54))
    poly = list(map(int, witness['polynomial']))
    jets = row['jets_after']
    checker.check('mixed witness complete index and individual valuations',
                  jets['exponents'] == witness['exponents']
                  and jets['index_bits'] == witness['index_bits']
                  and jets['missing_index_bits'] == witness['mixed_index_bits'])

    def full_image(jet_record):
        exponents, rho = jet_record['exponents'], int(jet_record['rho'])
        return [[sum(2**exponents[r]*int(eta[r])*comb(r, k)*(-rho)**(r-k)
                     for r in range(k, len(eta))) for k in range(len(eta))]
                for eta in jet_record['mixed_jet_hnf']]

    def in_lattice(vector, basis):
        # Integral HNF equality tests the full generated subgroup, not rank.
        def rows(matrix):
            return [[int(matrix[i, j]) for j in range(matrix.ncols())]
                    for i in range(matrix.nrows())
                    if any(matrix[i, j] for j in range(matrix.ncols()))]
        return rows(fmpz_mat(basis).hnf()) == rows(fmpz_mat(basis + [vector]).hnf())

    checker.check('explicit witness lies in old image and outside complete new image',
                  in_lattice(poly, full_image(row['jets_before']))
                  and not in_lattice(poly, full_image(jets)))
    rho = literal_residue(jets['rho_modulus_bits'], 'ramp')
    hasse = [sum(comb(k, r)*poly[k]*rho**(k-r) for k in range(r, len(poly)))
             for r in range(len(poly))]
    checker.check('explicit witness satisfies every separate new jet divisibility',
                  all(x % (1 << e) == 0 for x, e in zip(hasse, jets['exponents'])))
    eta = [x // (1 << e) for x, e in zip(hasse, jets['exponents'])]
    checker.check('explicit witness fails a retained binary mixed relation',
                  (eta[1]-eta[0]) % 2 == 1)
    residue = value(poly, literal_residue(256, 'ramp'), 1 << 256)
    checker.check('explicit witness has exact complete source order and norm',
                  residue != 0 and (residue & -residue).bit_length()-1 == witness['order']
                  and sum(map(abs, poly)) == witness['norm'])

    (output / 'summary.json').write_text(json.dumps(dict(
        timings=timings,
        arithmetic_checks={key: value['checks'] for key, value in data.items()},
    ), indent=2) + '\n')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
