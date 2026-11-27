"""First test of commutators of actual paired-return operations.

Checks the exact domain cylinder, not just the resulting rational formula.
All sources are finite convergent controls.
"""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
from util.operations import history, operation, serial, val, verify_operation

HERE = Path(__file__).resolve().parent


def commutator(h, one, two, verify=False):
    sequence = [(one, 'insert'), (two, 'insert'), (one, 'delete'), (two, 'delete')]
    A, B, K, z = (F(1), F(0), 0, F(h))
    valid, failures = (True, [])
    for index, (loop, direction) in enumerate(sequence):
        required = loop['t'] + (loop['L'] if direction == 'delete' else 0)
        K = max(K, required - val(A, 2))
        allowed = val(z - h, 2) >= required
        if not allowed:
            valid = False
            failures.append(
                dict(index=index, required=required, supplied=val(z - h, 2))
            )
        zz = operation(z, loop, direction)
        if verify and valid:
            verify_operation(z, zz, loop, direction)
        beta = F(3 ** loop['r'], 2 ** loop['L'])
        slope = beta if direction == 'delete' else 1 / beta
        A, B = (slope * A, slope * B + (slope - 1) * loop['kappa'])
        z = zz
    beta1, beta2 = (F(3 ** one['r'], 2 ** one['L']), F(3 ** two['r'], 2 ** two['L']))
    delta = (beta1 - 1) * (beta2 - 1) * (one['kappa'] - two['kappa'])
    if not (A == 1 and B == delta and (z == h + delta)):
        raise AssertionError('failed: A == 1 and B == delta and (z == h + delta)')
    if valid and delta:
        if not 0 <= val(delta, 2) < K:
            raise AssertionError('failed: 0 <= val(delta, 2) < K')
        if not K == max(one['t'], two['t']):
            raise AssertionError("failed: K == max(one['t'], two['t'])")
        if not two['t'] <= val(delta, 2) < one['t']:
            raise AssertionError("failed: two['t'] <= val(delta, 2) < one['t']")
        if not delta.denominator % 2:
            raise AssertionError('failed: delta.denominator % 2')
        if not val(delta, 3) == val(one['kappa'] - two['kappa'], 3):
            raise AssertionError(
                "failed: val(delta, 3) == val(one['kappa'] - two['kappa'], 3)"
            )
    return dict(
        valid=valid,
        delta=delta,
        output=z,
        K=K,
        delta_v2=val(delta, 2),
        delta_v3=val(delta, 3),
        failures=failures,
    )


def main():
    result = {
        'controls': [],
        'examples': [],
        'integer_descent': [],
        'center_cancellations': [],
    }
    for n in [27, 703, 5535, 17023, 23547, 357917631]:
        h, rows, loops = history(n)
        counts = Counter()
        for i, one in enumerate(loops):
            for j, two in enumerate(loops):
                if i == j:
                    continue
                counts['ordered_pairs'] += 1
                if one['kappa'] == two['kappa']:
                    counts['same_center'] += 1
                    continue
                out = commutator(h, one, two)
                counts['valid' if out['valid'] else 'invalid'] += 1
                if out['valid']:
                    commutator(h, one, two, verify=True)
                    if len(result['examples']) < 5:
                        result['examples'].append(dict(n=n, one=one, two=two, **out))
                    if out['delta'].denominator == 1:
                        counts['valid_integer'] += 1
                        if 0 <= out['output'] < h:
                            counts['valid_integer_descent'] += 1
                            result['integer_descent'].append(
                                dict(n=n, one=one, two=two, **out)
                            )
                if val(one['kappa'] - two['kappa'], 3) >= 0:
                    counts['ternary_integral_center_difference'] += 1
                    if len(result['center_cancellations']) < 5:
                        result['center_cancellations'].append(
                            dict(n=n, one=one, two=two, **out)
                        )
        row = dict(n=n, loops=len(loops), counts=dict(counts))
        result['controls'].append(row)
        print(json.dumps(row), flush=True)
    return result


if __name__ == '__main__':
    main()
