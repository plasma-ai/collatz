"""Check full value fibers, binary cosets and exact odd-dual certificates.

The default and --quick domains are identical. Eight deterministic finite
calculations run sequentially using Python integers, Fraction and python-flint.
Exact CVP searches exhaust a rational sphere or fail on their declared limits.
Retained witnesses are checked against rebuilt complete kernels; saved PASS
counts and floating logarithms are not evidence. See the adjacent index for
the full domain, command, measured runtime and mathematical limitations.
"""
from fractions import Fraction
from pathlib import Path
import importlib.util
import json
import subprocess
import sys
import time

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick keeps the full declared finite domain.', flush=True)
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    check = Checker()
    data, timings = {}, []
    flags = ['-O'] if sys.flags.optimize else []
    names = ('full_value', 'dyadic_sections', 'value_controls',
             'boundary_window', 'binary_cosets', 'prefix_classes',
             'odd_dual', 'coset_controls')
    for name in names:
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

    inputs = [(62, 5, 4, 29), (27, 5, 4, 29), (62, 7, 6, 54)]
    fields = ('seed', 'd', 's', 'N')
    values = data['full_value']['cases']
    check.check('all three complete value-fiber inputs and five positive multiples',
                [tuple(r[k] for k in fields) for r in values] == inputs
                and all([r['multiple'] for r in row['cases']] == [1, 2, 3, 4, 8]
                        for row in values))
    check.check('complete value ideals and actual-root ranks',
                [(r['delta'], r['kernel_rank'], r['root_rank']) for r in values]
                == [(str(1 << 34), 16, 15), (str(1 << 34), 16, 15),
                    (str(1 << 71), 30, 29)])
    dyadic = data['dyadic_sections']
    for label, exponents in [('coefficient_sections', [0, 8, 16, 32, 64, 128]),
                             ('image_sections', [0, 16, 32, 64, 128, 256])]:
        check.check(label + ' keeps every source and dyadic level',
                    [tuple(r[k] for k in fields) for r in dyadic[label]] == inputs
                    and all([r['exponent'] for r in row['cases']] == exponents
                            for row in dyadic[label]))
    controls = data['value_controls']
    check.check('all cycle value ideals vanish in complete degree-five images',
                [(r['control'], r['delta'], r['image_rank']) for r in controls['cycles']]
                == [(name, 0, 5) for name in
                    ('positive_three', 'signed_three', 'positive_five')])
    check.check('finite-realizer precision failures have their exact two inputs',
                [r['precision'] for r in controls['formal']] == [64, 96]
                and all([r['exponent'] for r in row['cases']]
                        == [0, 16, 32, 64, 128, 256, 512]
                        for row in controls['formal']))
    boundary = data['boundary_window']['cases']
    check.check('all four whole old/new binary boundary windows',
                [tuple(r[k] for k in fields) + (r['binary_window'],)
                 for r in boundary]
                == [(62, 5, 4, 29, 5), (27, 5, 4, 29, 0),
                    (62, 7, 6, 54, 0), (27, 7, 6, 62, 4)])

    cosets = data['binary_cosets']['cases']
    expected = [[91476, 365904, 1463616, 3785893, 942302],
                [33622338172368130033, 121936300138475663466,
                 476630777509914615571, 1896782888475755828764]]
    check.check('both complete binary windows have the exact stated minima',
                [tuple(r[k] for k in fields) for r in cosets]
                == [(62, 5, 4, 29), (27, 7, 6, 62)]
                and [[r['h'] for r in row['layers']] for row in cosets]
                == [list(range(5)), list(range(4))]
                and [[r['squared'] for r in row['layers']] for row in cosets]
                == expected)
    # LLL need not choose a particular sign or basis. The original value
    # multiples are independently retained in the named witness below.
    prefix = data['prefix_classes']
    check.check('both actual kernels have all three compatible-center shifts',
                [tuple(r[k] for k in fields) for r in prefix['actual']]
                == [(62, 5, 4, 29), (27, 7, 6, 62)]
                and all([r['bits'] for r in row['shifts']] == [128, 256, 512]
                        for row in prefix['actual']))
    check.check('eight formal fractional contacts retain zero degree drop',
                [(r['kind'], r['d'], r['s'], r['N'], r['width'])
                 for r in prefix['formal']]
                == [(kind, d, d-1, 3*d*(d+1)//4, 0)
                    for kind in ('ramp', 'half') for d in (3, 4, 5, 6)])
    dual = data['odd_dual']['cases']
    check.check('four complete odd-dual calculations cover the declared metrics',
                [(r['kind'],) + tuple(r[k] for k in fields) for r in dual]
                == [('actual', 62, 5, 4, 29), ('actual', 27, 7, 6, 62),
                    ('ramp', 1, 4, 3, 15), ('half', 1, 4, 3, 15)])
    check.check('formal first-layer exact Euclidean minima',
                [r['primal']['squared'] for r in dual[2:]] == [146, 232])
    budget = data['coset_controls']['budget']
    check.check('fixed allowance and primitive-price counterexamples are retained',
                budget['allowance'] == 400
                and budget['first_squared'] == 91476
                and Fraction(budget['final_lower_squared']) > 400**2)

    # Witness replay is independent of any chosen discovery basis. Membership
    # in the complete actual-root lattice is reconstructed by full HNF.
    spec = importlib.util.spec_from_file_location('full_value', HERE / 'util/full_value.py')
    x = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(x)
    witnesses = json.loads((HERE / 'assets/value_witnesses.json').read_text())
    check.check('retained value witnesses cover precisely the four stated intervals',
                [(tuple(r['input']), r['multiple'], r['lower'], r['upper'])
                 for r in witnesses]
                == [(('actual', 62, 5, 4, 29), 1, 435, 1024),
                    (('actual', 62, 5, 4, 29), 3, 1305, 3072),
                    (('actual', 27, 5, 4, 29), 1, 313, 1819),
                    (('actual', 62, 7, 6, 54), 1, 5424805, 21700413)])
    cache = {}
    for row in witnesses:
        key = tuple(row['input'])
        if key not in cache:
            cache[key] = x.setup(*key)
        full = cache[key]
        lift = row['lift']
        q = row['multiple']
        image = x.t.image_row(lift, full['variables'], full['d'], full['s'])
        check.check('retained lift has every integral coefficient and contact row',
                    len(lift) == len(full['variables'])
                    and all(isinstance(v, int) for v in lift)
                    and all(x.dot(lift, r) == 0 for r in zip(*full['columns']))
                    and image == row['image']
                    and x.p.eval_poly(image, full['C']) == q*full['delta']
                    and full['delta'] == int(row['delta'])
                    and x.norm(lift) == row['upper'])
        dual_row = [Fraction(v) for v in row['dual']]
        check.check('retained modular covector is integral on the whole actual-root lattice',
                    len(dual_row) == len(lift)
                    and all(x.dot(dual_row, v).denominator == 1 for v in full['L']))
        pairing = x.dot(dual_row, lift)
        remainder = pairing - pairing.numerator//pairing.denominator
        modular_lower = min(remainder, 1-remainder)/max(map(abs, dual_row))
        perpendicular = [q*v for v in full['perp']]
        real_lower = x.dot(perpendicular, perpendicular)/max(map(abs, perpendicular))
        check.check('entire value fiber has the claimed certified l1 interval',
                    x.ceilfrac(max(real_lower, modular_lower)) >= row['lower']
                    and row['lower'] <= row['upper'])
        if key == ('actual', 62, 7, 6, 54):
            check.check('real covector excludes every nonzero value from radius5424804',
                        real_lower > 5424804)
    binary = json.loads((HERE / 'assets/binary_witnesses.json').read_text())
    full = cache[('actual', 62, 5, 4, 29)]
    poly = x.t.image_row(binary['last_witness'], full['variables'], 5, 4)
    check.check('named odd-multiple-seven witness has its complete image and price',
                poly == [-2870, -5015, 3968, 13294, 8974, 1793]
                and x.p.eval_poly(poly, 63) == 7*(1 << 38)
                and x.norm(binary['last_witness']) == 5112
                and x.dot(binary['last_witness'], binary['last_witness']) == 942302)
    (output / 'summary.json').write_text(json.dumps(
        dict(timings=timings, passed=check.passed), indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
