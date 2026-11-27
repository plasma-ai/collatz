"""Fresh exact checks of retained inputs, independent of discovery success logs."""

from contextlib import redirect_stdout
from io import StringIO
from math import gcd
from pathlib import Path
import json
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from lane_carries import A, L, evolve, require
import lane_carries
import compact_pencils
import content_split
import fixed_root_algebra
import pencil_coefficients
import profile_intervals
import source_diagnostics
import third_state_algebra
import uniform_shadows


def inputs():
    return json.loads((HERE.parent / 'assets/inputs.json').read_text())


def quiet(function, *args):
    with redirect_stdout(StringIO()):
        return function(*args)


def carry_and_fixed_algebra():
    first = quiet(lane_carries.main)
    require(first['all_nonempty_patterns'] == 432 and first['selected'] == 161,
            'complete retained first-carry finite patterns')
    record = quiet(third_state_algebra.main)
    expected = inputs()['three_state_constants']
    # JSON normalizes integer keys and tuple/list representation only.
    normalized = json.loads(json.dumps(record))
    for key, value in expected.items():
        require(normalized[key] == value, 'fresh exact carry/elimination certificate: ' + key)
    eps = A.balanced(17, 27)
    _, carries, baseline = evolve(161, [2] * 17, eps, True)
    require(carries[-1] == 161, 'closed first candidate')
    for u, v in ((0, 0), (0, 1), (1, 0), (1, 1)):
        forcing = [2] * 17
        forcing[1] += 2 * u
        forcing[15] += 2 * v
        end, uu, hh = evolve(161, forcing, eps, True)
        target = baseline[:]
        target[1] += 2 * u
        target[15] += 2 * v
        require(end == 161 and uu == carries and hh == target,
                'four first-carry transitions preserve the exact candidate')
    _, _, source = A.ALGEBRA.forced_source([1] * 17, eps)
    require(min(source) > 108, 'uniform literal height exceeds 54 after division by f<=2')
    forcings = []
    for u, v in ((0, 0), (0, 1), (1, 0), (1, 1)):
        forcing = [2 * a for a in baseline]
        forcing[1] += 4 * u
        forcing[15] += 4 * v
        forcings.append(forcing)
    _, _, upper = A.forced_source(forcings[-1], eps)
    require(not any(all(evolve(start, forcing, eps) == start for forcing in forcings)
                    for start in range(int(upper[0]) + 1)),
            'the constant next-boundary proposal has no nonnegative fixed carry')


def uniform_fives():
    record = quiet(uniform_shadows.main)
    for expected, actual in zip(inputs()['five_power_instances'], record['uniform_shadow_instances']):
        require(actual['t'] == expected['t'] and actual['q'] == expected['ell']
                and actual['marks'] == expected['marks'], 'retained five-power marks')
    require(all(row['constant_161'] for row in record['broad_carry_test']),
            'broader coprime-period first tests')
    finite = quiet(fixed_root_algebra.main)
    require(finite['no_three_free_correction_root'], 'fixed cubic factor misses the pencil')
    compact = quiet(compact_pencils.main)
    require(len(compact['rows']) == 10, 'complete compact prime test list')
    for row in compact['rows']:
        require(row['common_degree'] == (1 if row['prime'] == 5 else 0),
                'compact root classification')


def distinct_roots():
    eps = A.balanced(17, 27)
    _, carries, hb = evolve(161, [2] * 17, eps, True)
    correction = A.polynomial([2 - v for v in hb], eps)
    constant = abs(int(correction(3)) * int(correction(-3)))
    require(constant == 46017121026699025, 'fixed correction product')
    for row in inputs()['distinct_root_instances']:
        p, exponent, ell = row['prime'], row['exponent'], row['ell']
        modulus, iota = p ** exponent, row['iota']
        a, b = row['marks']
        k, total = 51 * ell, 81 * ell
        require((iota * iota + 1) % modulus == 0, 'fourth root')
        unit = pow(2, 27, modulus) * pow(pow(3, 17, modulus), -1, modulus) % modulus
        eta0 = uniform_shadows.constants(-3, ell, modulus, hb, eps)[0]
        eta1 = uniform_shadows.constants(3 * iota, ell, modulus, hb, eps)[1]
        require((pow(-unit, a, modulus) + pow(-unit, b, modulus) - eta0) % modulus == 0,
                'entry root at full prime power')
        ratio = unit * pow(iota, -1, modulus) % modulus
        require((pow(ratio, a, modulus) + pow(ratio, b, modulus) - eta1) % modulus == 0,
                'actual next-state root at full prime power')
        require((pow(2, total, modulus) - pow(3, k, modulus)) % modulus == 0,
                'denominator contains the whole prime power')
        next_power = modulus * p
        require((pow(2, total, next_power) - pow(3, k, next_power)) % next_power != 0,
                'exact denominator valuation')
        require((pow(unit, a, p) + pow(unit, b, p)) % p != 0,
                'nonzero two-mark true residual')
        require(ell * constant % modulus != 0, 'proposed period/correction bound misses a power')
        for x in (-3, 3 * iota):
            require((pow(x, k + 1, modulus) - 3 * pow(2, total, modulus)) % modulus == 0,
                    'upper anchor at the same root and power')
        require((3 * pow(-3, k - 1, modulus) - pow(2, total, modulus)) % modulus == 0,
                'lower entry anchor at the whole power')
        if exponent == 1:
            vv = [int(j in (a, b)) for j in range(ell)]
            word, ee, ff = L.lane(17, 27, 1, 15, [0, 0, 1], vv)
            h1, uu = A.stabilize([2 * v for v in ff], ee)
            require(uu == carries[:-1] * (3 * ell), 'full small-word least carry')
            require(L.evaluate(ff, ee, -3, p) == L.evaluate(h1, ee, 3 * iota, p) == 0,
                    'full small-word distinct roots')
            require(L.evaluate(ff, ee, 3, p) == 416 and len(word) == k,
                    'full true numerator is a unit')


def same_root_and_global():
    row = inputs()['same_root_instance']
    ell, p, root = row['ell'], row['prime'], row['root']
    vv = [int(j in row['marks']) for j in range(ell)]
    word, eps, ff = L.lane(17, 27, 1, 15, [0, 0, 1], vv)
    h1, _ = A.stabilize([2 * v for v in ff], eps)
    h2, _ = A.stabilize([2 * v for v in h1], eps)
    require(L.evaluate(ff, eps, root, p) == L.evaluate(h1, eps, root, p) == 0,
            'two actual states share the extraneous root')
    require(L.evaluate(h2, eps, root, p) != 0, 'next actual state breaks that root')
    require(L.evaluate(ff, eps, 3, p) == 66, 'true content misses 71')
    k, total = len(word), sum(word)
    require((pow(root, k + 1, p) - 3 * pow(2, total, p)) % p == 0
            and (pow(2, total, p) - pow(3, k, p)) % p == 0, 'anchor and denominator')
    original = inputs()['global_word']
    word, eps, ff = A.normalize(original)
    require(word == original and A.primitive(word), 'global witness is primitive and normalized')
    dd, ns = A.numerators(word)
    require((dd, ns[0], min(ns), gcd(dd, ns[0])) == (5077565, 1460071501, 336034931, 1),
            'global witness exact source and true content')
    require(min(ns) > 66 * dd, 'global witness height')
    require(L.evaluate(ff, eps, -3, 5) == 0, 'entry also vanishes')
    hh, _ = A.stabilize(ff, eps)
    residues = []
    for _ in range(5):
        residues.append(L.evaluate(hh, eps, -3, 5))
        hh, _ = A.stabilize([2 * v for v in hh], eps)
    require(residues == [0, 0, 0, 0, 1], 'four-state shadow and its exact first failure')
    require((pow(-3, 18, 5) - 3 * pow(2, 27, 5)) % 5 == 0, 'global upper anchor')
    full = pencil_coefficients.inspect(original)
    require(full['C2'] == 1 and full['pencil_core'] == 5 and full['coupled'] == 1,
            'global counterexample does not refute the intersected supplier')


def finite_pencils():
    result = quiet(pencil_coefficients.main, 13)
    require(result['counts']['sources'] == 12625, 'full primitive finite domain')
    require(result['counts']['full_strict'] == 12625, 'finite full strictness')
    require(result['counts']['strict_refinements'] == 5, 'five strict refinements')
    require(all(r['new_capped_surplus'] == 1 for r in result['exceptions']),
            'finite D-part content')
    require(len(result['controls']) == 9, 'all signed and changed-forcing controls')
    require([r['pencil_core'] for r in result['held_witnesses']] == [833521, 25],
            'neutral-zero and ramified-rotation witnesses')


def finite_diagnostics():
    result = quiet(source_diagnostics.main, 13)
    expected = {'words': 12625, 'prefix_eligible': 11415, 'prefix_detector': 11415,
                'prefix_large': 1677, 'balanced_constructed': 12330,
                'odd_spacing_exclusion': 5514, 'profile_excluded': 616}
    for key, value in expected.items():
        require(result['stats'][key] == value, 'finite diagnostic count: ' + key)
    exact = quiet(profile_intervals.main)
    require(exact['exact_profile_exclusions'] == 616 and len(exact['physical_controls']) == 9,
            'rational interval replay and physical controls')


def coefficient_content_split():
    result = content_split.main()
    require(result['two_state_sources'] == 218 and result['three_state_sources'] == 4,
            'complete retained coefficient-split tests')
