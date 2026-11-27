"""Replay complete Schur, endpoint, full-conductor and projection domains."""

import json
from fractions import Fraction

from util import degree_transfer, endpoint_basis, full_conductor
from util import integral_split, rectangular, schur
from util.checks import require


def run(base, spec):
    sources = [tuple(row) for row in spec['extended_sources']]
    require('six exact originals and maps for the extended constructions', sources == [
        (27, 3, 1), (871, 3, 1), (5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)])
    require('complete declared extension domains',
            spec['schur_limits'] == [48, 20]
            and spec['full_conductor_limits'] == [40, 16]
            and spec['rectangular_orders'] == [[12, 20, 28], [8, 12]]
            and spec['endpoint_zero_limit'] == 120
            and spec['endpoint_basis_orders'] == [[22, 11], [38, 19], [54, 27], [54, 41]]
            and spec['endpoint_basis_control_orders'] == [[22, 7], [22, 11]])
    result = {}
    result['schur'] = [schur.run(n, a, b, spec['schur_limits'][int((a, b) != (3, 1))])
                       for n, a, b in sources]
    require('120 normal orders, 61 units and 114 complete block updates',
            sum(len(r['records']) for r in result['schur']) == 120
            and sum(r['summary']['units'] for r in result['schur']) == 61
            and sum(len(r['blocks']) for r in result['schur']) == 114)
    first = result['schur'][0]['blocks'][0]
    require('fixed-source negative Schur innovation', first['start'] == 1
            and first['end'] == 2 and Fraction(first['determinant']) == Fraction(-31, 1107)
            and Fraction(first['innovation']) == Fraction(-3, 1271))
    print('Signed block Schur identities and original primitive prices pass.', flush=True)

    witnesses = json.loads((base / 'assets/rectangular_witnesses.json').read_text())
    expected = []
    for source, a, b in sources:
        for n in spec['rectangular_orders'][int((a, b) != (3, 1))]:
            for lengths in [(n, n, n), (3*n//2, n//2, n), (n//2, 3*n//2, n),
                            (n, n//2, 3*n//2), (n//2, n, 3*n//2)]:
                expected.append((source, [a, b], 2*n-2, list(lengths)))
    actual = [(r['source'], r['map'], r['m'], r['lengths']) for r in witnesses]
    require('all 70 prescribed rectangular domains in order', actual == expected)
    result['rectangular'] = [rectangular.one(r['source'], *r['map'], r['m'],
                                            *r['lengths'], r['polynomials']) for r in witnesses]
    useful = [r for r in result['rectangular'] if not r.get('zero_image')]
    require('66 complete nonzero image generators', len(useful) == 66)
    result['integral_split'] = [integral_split.one(r) for r in useful]
    require('three zero normalized components and 40 strict guards',
            sum(r['normalized_value_quotient'] == '0' for r in result['integral_split']) == 3
            and sum(bool(r['guard'] and r['guard']['certified_nonzero'])
                    for r in result['integral_split']) == 40)
    result['endpoint_zero'] = integral_split.endpoint_rows()
    require('390 exact odd-ending endpoint-zero rows', len(result['endpoint_zero']) == 390)

    result['endpoint_basis'] = [endpoint_basis.one(1, 3, 1, 3, 2),
                                endpoint_basis.one(27, 3, 1, 4, 2)]
    for source, a, b in sources:
        orders = (spec['endpoint_basis_orders'] if (a, b) == (3, 1)
                  else spec['endpoint_basis_control_orders'])
        result['endpoint_basis'].extend(endpoint_basis.one(source, a, b, m, d)
                                        for m, d in orders)
    require('18 complete endpoint saturations and the fixed-source index-three fixture',
            len(result['endpoint_basis']) == 18
            and result['endpoint_basis'][1]['index'] == '3')
    print('Retained rectangular witnesses, integral splits and endpoint saturations pass.',
          flush=True)

    result['full_conductor'] = []
    for source, a, b in sources:
        limit = spec['full_conductor_limits'][int((a, b) != (3, 1))]
        states, _, _ = full_conductor.native(source, a, b, 2*limit)
        for d in range(1, limit+1):
            if full_conductor.unit_hankel(states, d):
                for normalized in (False, True):
                    result['full_conductor'].append(
                        full_conductor.quotient(source, a, b, d, normalized))
    rows = result['full_conductor']
    require('108 certified minima, 61 independent rectangles and 54 saturated comparisons',
            len(rows) == 108 and sum(r['brute_checked'] for r in rows) == 61
            and sum(r['saturation'] is not None for r in rows) == 54)
    lookup = {(r['source'], tuple(r['map']), r['d'], r['normalized']): r for r in rows}
    result['norm_comparisons'] = [
        degree_transfer.distortions(r, lookup[r['source'], tuple(r['map']), r['d'], True])
        for r in rows if not r['normalized']]
    fixture = degree_transfer.project(lookup[27, (3, 1), 2, False],
                                      [42, 0, -32], [279, -135, -3], [2403, 3472, -1776])
    require('full primitive pair and odd clearing of the saturated index-three projection',
            fixture['normalized_value'] == '0' and fixture['original_pair'] == ['-89', '2243']
            and fixture['value'] == '-160' and fixture['clearing'] == '21'
            and fixture['input_paid_price'] == '36188'
            and fixture['output_paid_price'] == '455108/21')
    result['degree_projections'] = [fixture]
    for r in useful:
        key = r['source'], tuple(r['map']), r['m']//2, False
        if key in lookup:
            result['degree_projections'].append(
                degree_transfer.project(lookup[key], *r['polynomials']))
    require('54 norm comparisons and 21 useful balanced projections',
            len(result['norm_comparisons']) == 54 and len(result['degree_projections']) == 21)
    comparison = next(r for r in result['norm_comparisons']
                      if r['source'] == 27 and r['d'] == 2)
    require('neither channel freely dominates at source 27 and degree 2',
            comparison['ordinary_over_normalized_sup'] == '5470033/648396'
            and comparison['normalized_over_ordinary_sup'] == '40775/186')
    print('Exact odd-coset minima, complete original-content refunds and paid projections pass.',
          flush=True)
    return result
