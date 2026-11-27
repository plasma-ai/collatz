# evidence: full
"""Exact weighted kernels, dual certificates, coset recursion and paid windows.

The default reconstructs all retained finite windows.  --quick omits the
larger unweighted windows and the degree-239 weighted window.  Neither
mode proves an asymptotic last-minimum estimate.
"""

import json
import math
from fractions import Fraction

from flint import fmpz_mat
from tools import Checker, evidence_parser
from util import batched, dual, kernel, recursion, rref, weighted, windows


def show(kind, row):
    print(json.dumps({'test': kind, **row}, sort_keys=True), flush=True)


def paid_margin_sign(s, degree, bits, precision):
    """Compare the complete sufficient norm bound using integers only."""
    ds, gs = windows.tape(s + 1)
    depth_sum = clock = offset = 0
    for j in range(s):
        offset = 3 ** ds[j] * offset + (2 ** gs[j] - 1) * 2**clock
        depth_sum += ds[j]
        clock += gs[j] + ds[j + 1]
    prefix_numerator = 2**clock + 3 ** ds[s] * (3**depth_sum + offset)
    difference = (
        2 ** (precision + clock) - 3 ** (degree + 1) * 2**bits * prefix_numerator
    )
    return (difference > 0) - (difference < 0)


def main():
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for module in (batched, dual, kernel, recursion, rref, weighted, windows):
        module.CHECKER = checker
    t18, t19 = Fraction(9, 5), Fraction(19, 10)

    for degree in (24, 48, 96):
        order = 9 * degree // 5 + 1
        cs = kernel.coeffs(order + 5)
        full = fmpz_mat(kernel.kernel(cs, degree, order)).lll()
        batch = fmpz_mat(batched.batched_kernel(cs, degree, order)).lll()
        cleared = fmpz_mat(rref.fast_kernel(cs, degree, order)).lll()
        exact_det = int((full * full.transpose()).det())
        checker.check(
            'batched and one-shot Gram determinants agree',
            exact_det == int((batch * batch.transpose()).det()),
        )
        row = {'D': degree, 'L': order}
        for name, matrix in [('primitive', full), ('cleared_rational', cleared)]:
            rows = matrix.tolist()
            checker.check(
                'every retained row satisfies the coefficient equations',
                all(
                    sum(int(v[degree + 1 + j]) * cs[k - j] for j in range(degree + 1))
                    == 0
                    for v in rows
                    for k in range(degree + 1, order)
                ),
            )
            row[name] = {
                'bits': max(abs(int(v)).bit_length() for a in rows for v in a),
                'logdet': math.log2(int((matrix * matrix.transpose()).det())) / 2,
            }
        show('primitive_kernel_comparison', row)

    for degree in (48, 96):
        for control in (False, True):
            row = dual.run(degree, control)
            if control:
                checker.check(
                    'shortest control dual is the projected value functional',
                    row['shortest_is_projected_value_functional'],
                )
                checker.check(
                    'projected functional has the stated exact scale',
                    row['scale_to_projected_functional'] in ('1', '-1'),
                )
            show('dual', row)
            shifted = recursion.run(degree, control)
            checker.check(
                'each new q0 row spans with the shifted predecessor',
                all(stage.get('spans', False) for stage in shifted['stages']),
            )
            show('shifted_recursion', shifted)

    weighted_cases = [(14, 64, 1, 4, t19), (30, 48, 1, 2, t18), (30, 96, 1, 2, t18)]
    if not args.quick:
        weighted_cases.append((30, 239, 1, 2, t19))
    for case in weighted_cases:
        row = weighted.run(*case)
        checker.check(
            'normalized family has evaluation rank two', row['evaluation_rank'] == 2
        )
        if case[1] == 239:
            checker.check(
                'weighted precision floor pays the complete prefix',
                paid_margin_sign(
                    row['s'], row['D'], row['mapped_bits'], row['precision_floor']
                )
                == 1,
            )
        show('weighted_kernel', row)

    cases = [(14, 64, t19)]
    if not args.quick:
        cases += [
            (30, 128, t18),
            (30, 160, t18),
            (30, 192, t18),
            (30, 224, t18),
            (30, 239, t19),
        ]
    for case in cases:
        row = windows.run(*case, batched=True)
        checker.check('paid-window family has evaluation rank two', row['delta'] == 2)
        checker.check(
            'window reaches no farther than its first regime transition',
            row['window_inside_regime'],
        )
        if case[0] == 14 or case[1] == 239:
            checker.check(
                'specified finite window pays its complete prefix',
                paid_margin_sign(row['s'], row['D'], row['bits'], row['e']) == 1,
            )
        else:
            checker.check(
                'shorter windows fail this sufficient margin',
                paid_margin_sign(row['s'], row['D'], row['bits'], row['e']) == -1,
            )
        show('paid_window', row)
    if args.quick:
        print('QUICK: omitted unweighted s=30 windows and weighted D=239.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
