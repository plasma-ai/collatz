"""Replay exact covector certificates against the complete integral fiber.

Reconstructs every contact and original-image equation. Retained rational
covectors certify lower bounds; retained integer lifts certify upper bounds.
No floating solver, chosen LLL output or cached success is a premise.
"""
from fractions import Fraction
from pathlib import Path
import json

from tools import Checker, evidence_parser
import boundary_constructor as c

HERE = Path(__file__).resolve().parent


def main():
    evidence_parser(__doc__).parse_args()
    check = Checker()
    data = json.loads((HERE.parent / 'assets/lift_certificates.json').read_text())
    b, t = c.b, c.t
    seed, D, s, N = 62, 5, 4, 29
    _, _, variables, columns = b.blocks(D, s, N + 2, 'actual', seed)
    columns = [v[:N] for v in columns]
    kernel = b.kernel(columns, N)
    images = [t.image_row(v, variables, D, s) for v in kernel]
    _, zeros = c.transformed_hnf(images, kernel)
    full_zero_kernel = [v for _, v in zeros]
    check.check('full zero-image fiber has rank ten', len(full_zero_kernel) == 10)
    expected = [([16, 17, -28, -26, 20, 17], 125940, 357915),
                ([-15, -11, -20, -16, -4, 52], 146025, 577873)]
    check.check('both retained image price intervals',
                [(r['polynomial'], r['lower_norm'], r['upper_norm'])
                 for r in data['cases']] == expected)
    summaries = []
    for record in data['cases']:
        check.check('certificate has the declared complete contact domain',
                    (record['seed'], record['D'], record['s'], record['N'])
                    == (seed, D, s, N))
        lift = list(map(int, record['lift']))
        cert = record['certificate']
        dual = list(map(Fraction, cert['dual']))
        check.check('full coefficient and dual dimensions',
                    len(lift) == len(dual) == len(variables))
        check.check('retained integral lift satisfies every contact equation',
                    all(sum(x * col[k] for x, col in zip(lift, columns)) == 0
                        for k in range(N)))
        check.check('retained integral lift has exactly the stated image',
                    t.image_row(lift, variables, D, s) == record['polynomial'])
        check.check('upper norm is the full coefficient norm',
                    sum(map(abs, lift)) == record['upper_norm'])
        products = [sum(x * y for x, y in zip(dual, z))
                    for z in full_zero_kernel]
        check.check('dual pairs integrally with the entire zero-image lattice',
                    all(x.denominator == 1 for x in products))
        value = sum(x * y for x, y in zip(dual, lift))
        remainder = value % 1
        distance = min(remainder, 1 - remainder)
        norm = max(map(abs, dual))
        bound = distance / norm
        lower = -((-bound.numerator) // bound.denominator)
        check.check('exact nonzero phase and complete rational lower bound',
                    distance > 0 and lower == record['lower_norm']
                    and lower <= record['upper_norm']
                    and all(Fraction(cert[k]) == v for k, v in
                            [('value', value), ('distance', distance),
                             ('infinity_norm', norm), ('bound', bound)]))
        summaries.append(dict(polynomial=record['polynomial'], lower=lower,
                              upper=record['upper_norm']))

    # A weaker real-relaxation certificate is also checked entirely exactly.
    real = data['real_dual']
    V = len(variables)
    image_columns = [t.image_row([int(i == j) for i in range(V)],
                                variables, D, s) for j in range(V)]
    equations = [[v[k] for v in columns] for k in range(N)]
    equations += [[v[k] for v in image_columns] for k in range(D + 1)]
    rhs = [0] * N + real['polynomial']
    dual = list(map(Fraction, real['dual']))
    check.check('real certificate domain and all equation coordinates',
                (real['seed'], real['D'], real['s'], real['N'])
                == (seed, D, s, N) and len(dual) == len(equations))
    check.check('every real dual coefficient is at most one in absolute value',
                all(abs(sum(y * row[j] for y, row in zip(dual, equations))) <= 1
                    for j in range(V)))
    bound = sum(x * y for x, y in zip(rhs, dual))
    check.check('real-relaxation lower certificate is exactly retained',
                bound == Fraction(real['exact_lower_bound'])
                and -((-bound.numerator) // bound.denominator) == 53
                and V == real['checked_variables'] == 45)
    output = HERE.parent / 'output'
    output.mkdir(exist_ok=True)
    (output / 'fiber_duals.json').write_text(json.dumps(
        dict(cases=summaries, real_lower_bound=str(bound)), indent=2) + '\n')
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
