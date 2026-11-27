"""Reconstruct complete reset transport, degree boundaries and coefficient fibers.

Run with Python (also under -O) and python-flint. Every declared finite input
is rerun; --quick has the same domain. Six helpers run sequentially. Exact
retained integer lifts and rational duals are independently checked against
the full kernels. Floating arithmetic and cached output warrant nothing.
The complete finite scope and limitations are in the adjacent evidence index.
"""
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path
import importlib.util
import json
import subprocess
import sys
import time

from flint import fmpz_poly
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the full declared finite domain.', flush=True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    data, timings = {}, []
    flags = ['-O'] if sys.flags.optimize else []
    for name in ('reset_transport', 'growing_bands', 'boundary_constructor',
                 'value_sections', 'fiber_duals', 'fiber_phases'):
        started = time.monotonic()
        result = subprocess.run(
            [sys.executable, *flags, str(HERE / 'util' / (name + '.py'))],
            capture_output=True, text=True, check=False,
        )
        (output / (name + '.txt')).write_text(result.stdout + result.stderr)
        if not check.check(name, result.returncode == 0,
                           result.stdout[-800:] + result.stderr[-2400:]):
            return check.finish()
        data[name] = json.loads((output / (name + '.json')).read_text())
        elapsed = time.monotonic() - started
        timings.append(dict(leg=name, seconds=elapsed))
        print(name, 'passed in', round(elapsed, 2), 'seconds', flush=True)

    sources = [('ramp', None), ('half', None), ('actual', 62), ('actual', 27)]
    reset = data['reset_transport']
    check.check('all sixteen complete reset inputs',
                [(r['source'], r['seed'], r['d'], r['O']) for r in reset['resets']]
                == [(k, n, d, o) for k, n in sources
                    for d, o in [(2, 2), (3, 2), (3, 5), (4, 5)]])
    check.check('only the declared actual reset has deficient image rank',
                [(r['source'], r['seed'], r['d'], r['O']) for r in reset['resets']
                 if 'skipped' in r] == [('actual', 27, 2, 2)])
    sample = next(r for r in reset['resets'] if
                  (r['source'], r['seed'], r['d'], r['O']) == ('actual', 62, 4, 5))
    check.check('complete C63 mixed-phase transport example',
                sample['tail_exponents'] == [41, 3, 1, 1, 0]
                and sample['imported_exponents'] == [65, 21, 13, 7, 0]
                and sample['kappa'] == 4 and sample['T'] == 6
                and sample['imported_index_bits'] == 110
                and sample['full_index_bits'] == 58)
    check.check('all sixteen complete fixed-order degree changes',
                [(r['source'], r['seed'], r['d'], r['N'])
                 for r in reset['degree_changes']]
                == [(k, n, d, N) for k, n in sources
                    for d, N in [(3, 17), (4, 29), (6, 54), (6, 62)]])
    check.check('literal state quotients on all five signed-map controls',
                [(r['multiplier'], r['offset'], r['seed'], r['checked_ordinals'])
                 for r in reset['state_quotients']]
                == [(a, b, n, 96) for a, b, n in
                    [(3, 1, 62), (3, 1, 27), (3, 1, 7), (3, -1, 5), (5, 1, 1)]])

    growing = data['growing_bands']['rows']
    check.check('twelve complete growing bands',
                [(r['source'], r['seed'], r['d'], r['N']) for r in growing]
                == [(k, n, d, N) for k, n in sources
                    for d, N in [(6, 45), (7, 55), (8, 66)]])
    check.check('exact whole old-image binary conductors',
                [[r['old_whole_conductor'] for r in growing
                  if (r['source'], r['seed']) == (k, n) and r['d'] > 6]
                 for k, n in sources] == [[11, 13], [13, 15], [13, 13], [12, 13]])
    boundary = data['boundary_constructor']['cases']
    expected_boundaries = [('actual', 62, 4, 4, 29, 11, 39, 34),
                           ('actual', 62, 6, 6, 54, 38, 71, 71),
                           ('ramp', None, 6, 6, 54, 3, 67, 67),
                           ('half', None, 4, 4, 29, 1, 40, 39),
                           ('actual', 27, 6, 6, 62, 55, 81, 77)]
    check.check('complete boundary projection and value orders',
                [tuple(r[k] for k in ('source', 'seed', 'd', 's', 'N',
                                     'projection_binary_index', 'old_value_order',
                                     'new_value_order')) for r in boundary]
                == expected_boundaries
                and all(r['column_index_identity']
                        and r['projection_index_bits'] == r['projection_binary_index'] + 1
                        for r in boundary))

    sections = data['value_sections']['cases']
    expected_sections = [(63, 5, 4, 29, 34, 118, 7),
                         (63, 6, 6, 45, 59, 9220010, 1),
                         (63, 7, 7, 55, 72, 1198880428, 1),
                         (28, 7, 6, 62, 77, 11199624108149, 1),
                         (28, 6, 6, 45, 53, 18691434, 1),
                         (28, 7, 7, 55, 65, 2734283289, 1)]
    check.check('six exact whole-image nonzero-value minima',
                [tuple(r[k] for k in ('C', 'd', 's', 'N', 'nu', 'minimum_norm',
                                     'finite_multiplier_bound')) for r in sections]
                == expected_sections
                and all(r['pure_scalar'] and r['minimum_exact'] for r in sections))
    check.check('all seven balanced C63 value sections',
                [r['norm'] for r in sections[0]['candidates']]
                == [124, 136, 118, 126, 174, 218, 160]
                and sections[0]['minimum_polynomial'] == [-15, -11, -20, -16, -4, 52]
                and sections[0]['integral_lift']['multiplier'] == '1')
    phases = data['fiber_phases']
    check.check('whole coefficient-phase annihilator index and value orders',
                [(r['source'], r['seed'], r['N'], r['phase_quotient_index_bits'],
                  r['phase_quotient_binary_index'], r['value_orders']['new'],
                  r['value_orders']['phase_zero']) for r in phases['cases']]
                == [('actual', 62, 29, 338, 0, 34, 34),
                    ('half', None, 29, 296, 0, 39, 39),
                    ('actual', 62, 54, 1237, 0, 71, 71),
                    ('ramp', None, 54, 655, 3, 67, 68),
                    ('actual', 27, 62, 1332, 5, 77, 77)])
    check.check('ordinary controls preserve the whole value ideal under phase annihilation',
                all(r['phase_zero_value_ratio'] == '1' for r in phases['cases']
                    if r['source'] == 'actual'))
    check.check('all signed-map cycles retain their actual root and no new value class',
                [(r['source'], r['multiplier'], r['C'], r['image_rank'], r['new_value_class'])
                 for r in phases['controls']]
                == [('positive_three', 3, 2, 5, False), ('signed_three', 3, -4, 5, False),
                    ('positive_five', 5, 4, 5, False)])

    # Independently replay selected witnesses, without demanding a particular LLL basis.
    spec = importlib.util.spec_from_file_location('boundary_constructor',
                                                HERE / 'util/boundary_constructor.py')
    c = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(c)
    b, t, p = c.b, c.t, c.p
    witnesses = json.loads((HERE / 'assets/growing_witnesses.json').read_text())['cases']
    check.check('retained growing witnesses have the complete declared input set',
                [(r['source'], r['seed'], r['d'], r['N']) for r in witnesses]
                == [(r['source'], r['seed'], r['d'], r['N']) for r in growing])
    for witness, rebuilt in zip(witnesses, growing):
        k, seed, D = witness['source'], witness['seed'], witness['d']
        polys = []
        for row in witness['witnesses']:
            poly = list(map(int, row['polynomial']))
            content = int(row['content'])
            rho = seed + 1 if k == 'actual' else p.source_residue(row['residue_precision'], k)
            value = p.eval_poly(poly, rho)
            check.check('retained growing witness has full paid image membership',
                        content > 0 and b.member([content * x for x in poly], rebuilt['full_image'])
                        and gcd(*poly) == 1)
            check.check('retained growing witness has exact nonzero order and price',
                        value != 0 and p.v2(value) == row['order']
                        and sum(map(abs, poly)).bit_length() == row['norm_bits']
                        and Fraction(row['score']) == Fraction(row['order'] - row['norm_bits'], D)
                        and row['order'] + p.v2(content) >= witness['N'])
            polys.append(fmpz_poly(poly))
        if k != 'actual':
            common = reduce(lambda a, b: a.gcd(b), polys)
            for root in (-1, 1):
                while common.degree() > 0 and common(root) == 0:
                    common, remainder = divmod(common, fmpz_poly([-root, 1]))
                    check.check('only the declared inadmissible roots are removed', not remainder)
            check.check('retained whole family excludes every admissible integer common root',
                        common.degree() == 0)

    witnesses = json.loads((HERE / 'assets/boundary_witnesses.json').read_text())['cases']
    check.check('three retained new-value boundary lifts', len(witnesses) == 3)
    for record in witnesses:
        k, seed, d, s, N = (record[v] for v in ('source', 'seed', 'd', 's', 'N'))
        rebuilt = next(r for r in boundary if
                       (r['source'], r['seed'], r['d'], r['s'], r['N']) == (k, seed, d, s, N))
        _, _, variables, columns = b.blocks(d + 1, s, N + 2, k, seed)
        row = record['witness']
        lift = list(map(int, row['lift']))
        poly = t.image_row(lift, variables, d + 1, s)
        oldcount = sum(s + j + 1 for j in range(d + 1))
        rho = seed + 1 if k == 'actual' else p.source_residue(256, k)
        check.check('retained boundary lift satisfies the entire old head and new row',
                    len(lift) == len(variables)
                    and all(sum(x * col[l] for x, col in zip(lift, columns)) == 0
                            for l in range(N))
                    and lift[oldcount:] == list(map(int, row['top']))
                    and poly == list(map(int, row['image'])))
        check.check('retained boundary character is nonzero with fully paid coefficient norm',
                    p.eval_poly(poly, rho) % (1 << rebuilt['old_value_order']) != 0
                    and sum(map(abs, lift)) == int(row['lift_l1'])
                    and sum(map(abs, lift)).bit_length() == row['lift_bits'])

    (output / 'summary.json').write_text(json.dumps(
        dict(timings=timings, passed=check.passed), indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
