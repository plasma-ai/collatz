"""Finite exhaustive candidates for two negative-center return operations.

No exponent cut-off: bounds come from ternary resonance and exact binary
domains. Same-center pairs are treated by their common periodic rational.
"""

from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
from util.operations import history, operation, serial, val, verify_operation

HERE = Path(__file__).resolve().parent


def powered(loop, exponent):
    return dict(loop, L=loop['L'] * exponent, r=loop['r'] * exponent)


def candidates(h, one, two):
    d1, d2 = (-one['v3k'], -two['v3k'])
    if not (d1 > 0 and d2 > 0 and (one['kappa'] != two['kappa'])):
        raise AssertionError(
            "failed: d1 > 0 and d2 > 0 and (one['kappa'] != two['kappa'])"
        )
    r1, r2, L1, L2 = (one['r'], two['r'], one['L'], two['L'])
    V1, t1, t2 = (one['V'], one['t'], two['t'])
    if not V1 < 10**9:
        raise AssertionError('failed: V1 < 10 ** 9')
    R1 = (V1 - t1) // L1
    W = val(two['kappa'] - one['kappa'], 2)
    if d2 > d1 and (d2 - d1) % r1 == 0:
        j = (d2 - d1) // r1
        z = operation(h, powered(one, j), 'insert')
        if z + two['kappa']:
            numerator = val(z + two['kappa'], 3) + d2
            if numerator > 0 and numerator % r2 == 0:
                yield ('insert', j, 'insert', numerator // r2)
    binary_bound = (W - V1) // L1
    k_bound = (W - t2) // L2
    pole_bound = (r2 * k_bound + d2 - d1) // r1
    J = max(0, binary_bound, pole_bound)
    for j in range(1, J + 1):
        numerator = d1 + r1 * j - d2
        if numerator > 0 and numerator % r2 == 0:
            yield ('insert', j, 'delete', numerator // r2)
    for j in range(1, R1 + 1):
        z = operation(h, powered(one, j), 'delete')
        numerator = d1 - d2
        if numerator > 0 and numerator % r2 == 0:
            yield ('delete', j, 'delete', numerator // r2)
        if z + two['kappa']:
            numerator = val(z + two['kappa'], 3) + d2
            if numerator > 0 and numerator % r2 == 0:
                yield ('delete', j, 'insert', numerator // r2)


def check(h, one, two, d1, j, d2, k, verify=False):
    first, second = (powered(one, j), powered(two, k))
    first_bits = one['t'] + (first['L'] if d1 == 'delete' else 0)
    if not val(h + one['kappa'], 2) >= first_bits:
        raise AssertionError("failed: val(h + one['kappa'], 2) >= first_bits")
    z = operation(h, first, d1)
    second_bits = two['t'] + (second['L'] if d2 == 'delete' else 0)
    valid = val(z + two['kappa'], 2) >= second_bits
    zz = operation(z, second, d2)
    if valid:
        if not zz.denominator % 2:
            raise AssertionError('failed: zz.denominator % 2')
        if verify:
            verify_operation(F(h), z, first, d1)
            verify_operation(z, zz, second, d2)
    return dict(
        d1=d1,
        j=j,
        d2=d2,
        k=k,
        z=z,
        zz=zz,
        valid=valid,
        second_required=second_bits,
        second_supplied=val(z + two['kappa'], 2),
    )


def main():
    output = {
        'controls': [],
        'integer_witnesses': [],
        'rational_examples': [],
        'candidate_examples': [],
    }
    for n in [27, 703, 5535, 17023, 23547, 357917631]:
        h, rows, loops = history(n)
        counts = Counter()
        for i, one in enumerate(loops):
            for j, two in enumerate(loops):
                if i == j:
                    continue
                if not (one['v3k'] < 0 and two['v3k'] < 0):
                    raise AssertionError("failed: one['v3k'] < 0 and two['v3k'] < 0")
                counts['ordered_pairs'] += 1
                if one['kappa'] == two['kappa']:
                    if not one['L'] * two['r'] == two['L'] * one['r']:
                        raise AssertionError(
                            "failed: one['L'] * two['r'] == two['L'] * one['r']"
                        )
                    counts['same_center_identity_only'] += 1
                    continue
                cand = list(candidates(F(h), one, two))
                candidate_set = set(cand)
                for d1 in ['insert', 'delete']:
                    max_j = (
                        4
                        if d1 == 'insert'
                        else min(4, (one['V'] - one['t']) // one['L'])
                    )
                    for jj in range(1, max_j + 1):
                        for d2 in ['insert', 'delete']:
                            for kk in range(1, 5):
                                trial = check(F(h), one, two, d1, jj, d2, kk)
                                if trial['valid'] and trial['zz'].denominator == 1:
                                    if not (d1, jj, d2, kk) in candidate_set:
                                        raise AssertionError(
                                            'failed: (d1, jj, d2, kk) in candidate_set'
                                        )
                for d1, jj, d2, kk in cand:
                    counts['candidates'] += 1
                    out = check(F(h), one, two, d1, jj, d2, kk)
                    counts[
                        'valid_candidates' if out['valid'] else 'invalid_candidates'
                    ] += 1
                    if len(output['candidate_examples']) < 3:
                        output['candidate_examples'].append(
                            dict(n=n, one=one, two=two, **out)
                        )
                    if out['valid'] and out['zz'].denominator == 1:
                        counts['valid_integer'] += 1
                        counts[
                            'valid_identity' if out['zz'] == h else 'valid_nonidentity'
                        ] += 1
                        if 0 <= out['zz'] < h:
                            counts['valid_integer_descent'] += 1
                        check(F(h), one, two, d1, jj, d2, kk, verify=True)
                        if len(output['integer_witnesses']) < 20:
                            output['integer_witnesses'].append(
                                dict(n=n, one=one, two=two, **out)
                            )
                    elif out['valid'] and 0 < out['zz'] < h:
                        counts['valid_rational_descent'] += 1
                        if len(output['rational_examples']) < 4:
                            check(F(h), one, two, d1, jj, d2, kk, verify=True)
                            output['rational_examples'].append(
                                dict(n=n, one=one, two=two, **out)
                            )
        row = dict(n=n, loops=len(loops), counts=dict(counts))
        output['controls'].append(row)
        print(json.dumps(row), flush=True)
    return output


if __name__ == '__main__':
    main()
