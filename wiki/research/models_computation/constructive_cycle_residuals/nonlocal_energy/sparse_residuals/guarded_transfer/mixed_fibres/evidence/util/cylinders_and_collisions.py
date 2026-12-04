"""Extract fixed source-window inequalities and classify their exact zeros."""

from common import HERE, ROOT, WORD, require

import itertools
import json
import os
from collections import Counter
from mixed_family import gmpy2, mpz
from two_fibre_mixed import actual_channel, observations, fibres
from sanity import source


def collision_types(D, H, b, s, eps, J, p=3):
    rows = observations(D, H, J, p=p)
    counts, _ = fibres(rows, D)
    signature = Counter()
    images = {}
    scale = (mpz(1) << b) * mpz(p) ** s
    for z, j, h, v2, vp in rows:
        t, rem = divmod(mpz(2 * p) ** j * h - D, H)
        require('cylinders_and_collisions: rem == 0', rem == 0)
        M = (mpz(1) << b + j + v2) * mpz(p) ** (s + j + vp)
        c = scale - eps * t
        g = gmpy2.gcd(gmpy2.gcd(t, c), M)
        key = (t // g, c // g, M // g)
        if key in images:
            require('cylinders_and_collisions: images[key] == z', images[key] == z)
        images[key] = z
        signature[key] += 1
    identical = sum((n * (n - 1) // 2 for n in signature.values()))
    return dict(
        **counts,
        identical_affine_pairs=identical,
        distinct_affine_zero_pairs=counts['exact_zero_pairs'] - identical,
    )


def cylinder(name):
    cert = json.loads((HERE / f'two_fibre_{name}_certificate.json').read_text())
    lifts = cert['lifts']
    b = max((row['raw_v2'] for row in lifts))
    s = max((row['raw_v3'] for row in lifts))
    C = (mpz(1) << b) * mpz(3) ** s
    aa = bb = mpz(0)
    for sign, row in zip((1, -1), lifts):
        t = mpz(row['t'])
        S = mpz(row['scale'])
        M = (mpz(1) << row['raw_v2']) * mpz(3) ** row['raw_v3']
        aa += sign * t * (C // M)
        bb += sign * (S - cert['shift'] * t) * (C // M)
    D = mpz(cert['original_D'])
    if mpz(lifts[0]['normalized_numerator']) < mpz(lifts[1]['normalized_numerator']):
        aa = -aa
        bb = -bb
    g = gmpy2.gcd(gmpy2.gcd(aa, bb), C)
    aa //= g
    bb //= g
    C //= g
    from pathlib import Path

    root = ROOT
    path = (
        root
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
        if name == 'source15601'
        else WORD
    )
    w = json.loads(path.read_text())
    DD, N, H, b0, s0 = actual_channel(w, cert['label'], cert['shift'])
    require('cylinders_and_collisions: DD == D', DD == D)
    require(
        "cylinders_and_collisions: aa * N + bb * D == C * mpz(cert['literal_numerator']) and 0 < aa * N + bb * D < 2 * C * D",
        aa * N + bb * D == C * mpz(cert['literal_numerator'])
        and 0 < aa * N + bb * D < 2 * C * D,
    )
    require(
        "cylinders_and_collisions: aa > 0 and aa * cert['shift'] + bb != 0",
        aa > 0 and aa * cert['shift'] + bb != 0,
    )
    record = dict(
        name=name,
        label=cert['label'],
        alpha=str(aa),
        beta=str(bb),
        denominator=str(C),
        lower_endpoint_numerator=str(-bb),
        upper_endpoint_numerator=str(2 * C - bb),
        endpoint_denominator=str(aa),
        actual_coordinate=float(N / D),
        lower_approx=float(-bb / aa),
        upper_approx=float((2 * C - bb) / aa),
        maximum_forward_length=max((row['forward_length'] for row in lifts)),
        maximum_backward_length=max((row['backward_length'] for row in lifts)),
        collisions=collision_types(D, H, b0, s0, cert['shift'], 2048),
    )
    (HERE / f'cylinder_{name}.json').write_text(json.dumps(record, indent=1))
    print(
        {
            key: val
            for key, val in record.items()
            if key
            not in (
                'alpha',
                'beta',
                'denominator',
                'lower_endpoint_numerator',
                'upper_endpoint_numerator',
                'endpoint_denominator',
            )
        },
        flush=True,
    )


def small_sources():
    counts = dict(eligible=0, single=0, pair_only=0, failed=0)
    for K in range(2, 10):
        for w0 in itertools.product((1, 2, 3), repeat=K):
            if 1 not in w0 or 4 * sum(w0) >= 7 * K:
                continue
            if any((w0 > w0[i:] + w0[:i] for i in range(1, K))):
                continue
            if any((K % d == 0 and w0 == w0[:d] * (K // d) for d in range(1, K))):
                continue
            if 1 << sum(w0) <= 3**K:
                continue
            D, ns = source(list(w0), 3, 1)
            if any((N <= D for N in ns[:K])):
                continue
            counts['eligible'] += 1
            single = pair = False
            for N in ns:
                for eps in (1, -1):
                    B = N - eps * D
                    if not B:
                        continue
                    v, b = gmpy2.remove(abs(B), 2)
                    H, s = gmpy2.remove(v, 3)
                    if B < 0:
                        H = -H
                    rows = observations(D, H, K)
                    if any((abs(row[0]) < D for row in rows)):
                        single = True
                        break
                    record, witness = fibres(rows, D)
                    if witness:
                        pair = True
                        break
                if single or pair:
                    break
            if single:
                counts['single'] += 1
            elif pair:
                counts['pair_only'] += 1
            else:
                counts['failed'] += 1
    require("cylinders_and_collisions: counts['failed'] == 0", counts['failed'] == 0)
    (HERE / 'small_source_mixed.json').write_text(json.dumps(counts, indent=1))
    print('small_sources', counts, flush=True)


def control_collisions():
    out = []
    for label, w, p, c in [
        ('3minus5', [1, 2], 3, -1),
        ('3minus17', [1, 1, 1, 2, 1, 1, 4], 3, -1),
        ('5plus13', [1, 1, 5], 5, 1),
        ('5plus17', [1, 3, 3], 5, 1),
        ('terminal', [2], 3, 1),
    ]:
        D, ns = source(w, p, c)
        totals = dict(
            exact_zero_pairs=0,
            identical_affine_pairs=0,
            distinct_affine_zero_pairs=0,
            strict_nonzero_pairs=0,
        )
        for N in ns:
            for eps in (1, -1):
                B = N - eps * D
                if not B:
                    continue
                q, b = gmpy2.remove(abs(B), 2)
                H, s = gmpy2.remove(q, p)
                if B < 0:
                    H = -H
                counts = collision_types(D, H, b, s, eps, 64, p=p)
                for key in totals:
                    totals[key] += counts[key]
        require(
            "cylinders_and_collisions: totals['strict_nonzero_pairs'] == 0 and totals['distinct_affine_zero_pairs'] > 0",
            totals['strict_nonzero_pairs'] == 0
            and totals['distinct_affine_zero_pairs'] > 0,
        )
        out.append(dict(label=label, **totals))
    (HERE / 'control_collision_types.json').write_text(json.dumps(out, indent=1))
    print('control_collision_types', out, flush=True)


def main():
    print('pid', os.getpid(), flush=True)
    for name in ('source15601', 'source190537'):
        cylinder(name)
    small_sources()
    control_collisions()


if __name__ == '__main__':
    main()
