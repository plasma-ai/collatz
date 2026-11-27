"""Complete triangular contact images, wider bands, and actual-root controls.

Author-recorded finite evidence: full integer images and their odd saturations are
computed, with source orders certified from literal source residues. No
cofinal bound or infinite ordinary realization is inferred.
"""
from fractions import Fraction
from math import comb, gcd
from pathlib import Path
import importlib.util
import json
import sys
import time

from flint import fmpz_mat, fmpz_poly

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / 'output'
UTIL = HERE / 'point_contact.py'
spec = importlib.util.spec_from_file_location('point_source', UTIL)
p = importlib.util.module_from_spec(spec)
spec.loader.exec_module(p)
CHECKS = 0


def need(ok, message):
    global CHECKS
    CHECKS += 1
    if not CHECKER.check(message, bool(ok)):
        raise ArithmeticError(message)


def rows(mat):
    return [[int(mat[i, j]) for j in range(mat.ncols())]
            for i in range(mat.nrows())
            if any(mat[i, j] for j in range(mat.ncols()))]


def source(kind, cap, seed):
    fs = p.ramp(cap) if kind == 'ramp' else p.half_ramp(cap) if kind == 'half' else p.actual(seed, cap)
    gs, total = [], 1
    for c in fs:
        total += c
        need(total > 0 and total & (total - 1) == 0,
             'each horizontal coefficient is one complete power of two')
        gs.append(total)
    return fs, gs


def image_row(v, variables, degree, extra=0):
    ans = [0] * (degree + 1)
    for coefficient, (j, i) in zip(v, variables):
        a = coefficient * 2**i * 3**(extra+j-i)
        for k in range(j+1):
            ans[k] += a * comb(j, k) * (-1)**k
    return ans


def priced_basis(matrix, N, kind, seed):
    h = fmpz_mat(matrix).hnf()
    basis = rows(h)
    if not basis:
        return {'rank': 0}
    reduced, transform = fmpz_mat(basis).lll(transform=True)
    need(transform * fmpz_mat(basis) == reduced and abs(int(transform.det())) == 1,
         'complete original image reduction is unimodular')
    outputs = []
    for raw in rows(reduced):
        polynomial, content = p.primitive(raw)
        precision = max(256, N + sum(map(abs, polynomial)).bit_length() + 32)
        actual_value = p.eval_poly(polynomial, seed + 1) if kind == 'actual' else None
        if actual_value == 0:
            order = None
        else:
            while True:
                rho = p.source_residue(precision, kind) if kind != 'actual' else seed + 1
                value = p.eval_poly(polynomial, rho) % (1 << precision)
                if value:
                    break
                precision *= 2
                need(precision <= 16384, 'finite exact order determined within stated cap')
            order = p.v2(value)
            need(order + p.v2(content) >= N, 'odd-saturated image retains complete contact')
        height = sum(map(abs, polynomial)).bit_length()
        degree = len(polynomial)-1
        score = None if order is None else Fraction(order-height, max(1, degree))
        outputs.append({'polynomial': list(map(str, polynomial)), 'content': str(content),
                        'order': order, 'norm_bits': height,
                        'residue_precision': precision,
                        'degree': degree, 'score': str(score) if score is not None else None,
                        'actual_value': str(actual_value) if actual_value is not None else None})
    ordered = sorted([o for o in outputs if o['score'] is not None],
                     key=lambda o: Fraction(o['score']), reverse=True)
    common = None
    threshold = None
    admissible_threshold = None
    admissible_family = []
    selected = []
    for out in ordered:
        poly = fmpz_poly(list(map(int, out['polynomial'])))
        common = poly if common is None else common.gcd(poly)
        selected.append(out)
        remainder = common
        for root in (-1, 1):
            divisor = fmpz_poly([-root, 1])
            while remainder.degree() > 0 and remainder(root) == 0:
                quotient, residual = divmod(remainder, divisor)
                need(not residual and quotient*divisor == remainder,
                     'only explicitly inadmissible integer roots stripped')
                remainder = quotient
        if admissible_threshold is None and remainder.degree() == 0:
            admissible_threshold = out['score']
            admissible_family = selected[:]
        if common.degree() == 0:
            threshold = out['score']
            break
    return {'rank': len(basis), 'root_free_gain': threshold,
            'admissible_root_free_gain': admissible_threshold,
            'admissible_family': admissible_family,
            'best_nonroot_actual_gain': ordered[0]['score'] if ordered and kind == 'actual' else None,
            'selected_family': selected if threshold is not None else [], 'outputs': outputs}


def trial(d, numerator, denominator, kind='ramp', seed=None, extra=0):
    start = time.monotonic()
    variables = [(j, i) for j in range(d+1) for i in range(extra+j+1)]
    V = len(variables)
    N = numerator * V // denominator if numerator else V-d-2
    fs, gs = source(kind, N+1, seed)
    powers = [[1]+[0]*N]
    for j in range(d):
        powers.append(p.mul(powers[-1], gs, N+1))
    columns = [[powers[j][k-i] if k >= i else 0 for k in range(N)]
               for j, i in variables]
    row_contents = []
    for k in range(N):
        divisor = gcd(*(column[k] for column in columns))
        row_contents.append(divisor)
        if divisor:
            for column in columns:
                column[k] //= divisor
    mat = fmpz_mat(columns)
    h, t = mat.hnf(transform=True)
    need(t*mat == h, 'whole contact HNF transformation')
    ker = [[int(t[r, c]) for c in range(V)] for r in range(V)
           if not any(h[r, c] for c in range(N))]
    need(len(ker) == V-mat.rank(), 'all rational contact directions retained')
    primitive = rows(fmpz_mat(ker).transpose().hnf())
    need(primitive == [[int(i==j) for j in range(len(ker))] for i in range(len(ker))],
         'full integer contact kernel saturated')
    raw = [image_row(v, variables, d, extra) for v in ker]
    for vector in ker:
        need(all(sum(v*column[k] for v, column in zip(vector, columns)) == 0
                 for k in range(N)), 'complete integral source rows')
    image = rows(fmpz_mat(raw).hnf())
    result = {'D': d, 's': extra, 'N': N, 'V': V, 'source': kind, 'seed': seed,
              'kernel_rank': len(ker), 'row_content_bits': sum(x.bit_length()-1 for x in row_contents if x),
              'raw_image': priced_basis(image, N, kind, seed)}
    if len(image) == d+1:
        determinant = abs(int(fmpz_mat(image).det()))
        binary_exponent = p.v2(determinant)
        saturated = rows(fmpz_mat(image + [[(1 << binary_exponent)*int(i==j) for j in range(d+1)]
                                        for i in range(d+1)]).hnf())
        need(abs(int(fmpz_mat(saturated).det())) == 1 << binary_exponent,
             'all odd image content removed and no binary index lost')
        result['image_index_bits'] = determinant.bit_length()
        result['binary_index_exponent'] = binary_exponent
        result['odd_image'] = priced_basis(saturated, N, kind, seed)
    result['seconds'] = round(time.monotonic()-start, 3)
    return result


def main():
    args = evidence_parser(__doc__).parse_args()
    if args.quick:
        print('--quick retains the complete finite domain.', flush=True)
    OUTPUT.mkdir(exist_ok=True)
    results = []
    cases = [(d, a, b, kind, None) for kind in ('ramp', 'half')
             for d in (6, 8, 12) for a, b in ((1, 2), (2, 3), (0, 1))]
    cases += [(d, 1, 2, 'actual', seed) for seed in (1, 7, 8, 62) for d in (6, 10)]
    for args in cases:
        item = trial(*args)
        results.append(item)
        print(json.dumps({k: item[k] for k in ('D', 'N', 'V', 'source', 'seed', 'seconds')} | {
            'rank': item['raw_image']['rank'],
            'raw_gain': item['raw_image']['root_free_gain'],
            'odd_gain': item.get('odd_image', {}).get('root_free_gain'),
            'binary_index': item.get('binary_index_exponent'),
            'actual_gain': item.get('odd_image', {}).get('best_nonroot_actual_gain')}, sort_keys=True), flush=True)
    output = OUTPUT / 'triangular_image.json'
    output.write_text(json.dumps({'checks': CHECKS, 'cases': results}, indent=2)+'\n')
    print(json.dumps({'checks': CHECKS, 'cases': len(results), 'output': str(output)}))

    return CHECKER.finish()


if __name__ == '__main__':
    raise SystemExit(main())
