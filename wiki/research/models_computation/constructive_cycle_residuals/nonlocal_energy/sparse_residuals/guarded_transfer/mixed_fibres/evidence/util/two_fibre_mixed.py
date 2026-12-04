"""Literal residuals from two normalized affine images, with exact zero counts."""

from common import HERE, ROOT, WORD, require

import bisect
from collections import Counter
import json
import os
from pathlib import Path
import sys
import time
from mixed_family import channels, compose, gmpy2, mpz, nonzero_center
from compile_sparse import add, centered_inverse, chosen_rotations, window
from sanity import source as native_source


def observations(D, H, J, p=3):
    M = abs(H)
    base = 2 * p
    if D % M == 0:
        h = M
    else:
        h = nonzero_center(D, M)
    inverse = pow(int(M % base), -1, base)
    out = []
    for j in range(J + 1):
        z, v2 = gmpy2.remove(abs(h), 2)
        z, vp = gmpy2.remove(z, p)
        if h < 0:
            z = -z
        require('two_fibre_mixed: z and z % 2 and z % p', z and z % 2 and z % p)
        out.append((z, j, h, v2, vp))
        if D % M == 0:
            continue
        delta = -int(h % base) * inverse % base
        nxt, rem = divmod(h + delta * M, base)
        require('two_fibre_mixed: rem == 0', rem == 0)
        if 2 * nxt > M:
            nxt -= M
        require('two_fibre_mixed: nxt and abs(nxt) * 2 < M', nxt and abs(nxt) * 2 < M)
        h = nxt
    return out


def fibres(rows, D):
    hist = Counter((row[0] for row in rows))
    zeros = sum((n * (n - 1) // 2 for n in hist.values()))
    ordered = sorted((row[0] for row in rows))
    start = near = 0
    for end, z in enumerate(ordered):
        while z - ordered[start] >= 2 * D:
            start += 1
        near += end - start
    witness = None
    seen = []
    first = {}
    for row in rows:
        z = row[0]
        if z in first:
            continue
        pos = bisect.bisect_left(seen, z)
        neighbours = []
        if pos:
            neighbours.append(seen[pos - 1])
        if pos < len(seen):
            neighbours.append(seen[pos])
        for other in neighbours:
            if 0 < abs(z - other) < 2 * D:
                witness = (first[other], row)
                break
        if witness:
            break
        seen.insert(pos, z)
        first[z] = row
    require(
        'two_fibre_mixed: (near > zeros) == (witness is not None)',
        (near > zeros) == (witness is not None),
    )
    return (
        dict(
            observations=len(rows),
            distinct=len(hist),
            exact_zero_pairs=zeros,
            inclusive_near_pairs=near,
            strict_nonzero_pairs=near - zeros,
        ),
        witness,
    )


def actual_channel(w, label, eps):
    A, P, n = compose(w)
    D = (mpz(1) << A) - P
    ix = int(label[1:])
    for e in w[:ix]:
        t = 3 * n + D
        require('two_fibre_mixed: t % (1 << e) == 0', t % (1 << e) == 0)
        n = t >> e
    if label[0] == 'q':
        k = 1
        while w[(ix + k - 1) % len(w)] == 1:
            k += 1
        require('two_fibre_mixed: (n + D) % (1 << k) == 0', (n + D) % (1 << k) == 0)
        n = n + D >> k
    match = [row for row in channels(n, D) if row[0] == eps]
    require(
        'two_fibre_mixed: len(match) == 1 and match[0][1] is not None',
        len(match) == 1 and match[0][1] is not None,
    )
    _, H, b, s = match[0]
    return (D, n, H, b, s)


def compile_normalized(w, label, eps, t, scale, v2, v3):
    K = len(w)
    anchor = int(label[1:])
    k = 0
    if label[0] == 'q':
        k = 1
        while w[(anchor + k - 1) % K] == 1:
            k += 1
    AA, PP, rr = compose(w)
    D = (mpz(1) << AA) - PP
    C = (mpz(1) << k) * (scale - eps * t) + (t if k else 0)
    b = v2 + k
    j = v3
    A = mpz(3) ** j
    B = mpz(1) << b
    previous = (anchor - j) % K
    E, S = window(w, previous, j)
    R = mpz(1) << E
    ell = L = 0
    while L < b:
        L += w[(anchor + ell) % K]
        ell += 1
    following = (anchor + ell) % K
    LL, T = window(w, anchor, ell)
    require('two_fibre_mixed: LL == L', LL == L)
    G = mpz(3) ** ell
    H = mpz(1) << L
    alpha = centered_inverse(t, R * B, A)
    eta = centered_inverse(t, G * A, B)
    beta, rem = divmod(t - alpha * R * B - eta * G * A, A * B)
    require('two_fibre_mixed: rem == 0', rem == 0)
    gamma = eta * (H // B)
    const, rem = divmod(C + alpha * B * S - eta * A * T, A * B)
    require('two_fibre_mixed: rem == 0', rem == 0)
    unit = w.index(1)
    v = {}
    for ix, value in (
        (previous, alpha),
        (anchor, beta),
        (following, gamma),
        (unit, -3 * const),
        ((unit + 1) % K, 2 * const),
    ):
        add(v, ix, value)
    DD, nums = chosen_rotations(w, set(v) | {anchor})
    require('two_fibre_mixed: DD == D', DD == D)
    z = sum((c * nums[ix] for ix, c in v.items()), mpz(0))
    raw = t * nums[anchor] + C * D
    require(
        'two_fibre_mixed: raw % (A * B) == 0 and z == raw // (A * B)',
        raw % (A * B) == 0 and z == raw // (A * B),
    )
    require(
        'two_fibre_mixed: z % 2 and z % 3 and sum(v.values()) % 2',
        z % 2 and z % 3 and sum(v.values()) % 2,
    )
    ceil = lambda a, b: (a + b - 1) // b
    mass_bound = ceil(abs(t) + 5 * abs(C), A * B) + ceil(
        A + R + G + H + 5 * (abs(S) + abs(T)), 2
    )
    height_bound = ceil(abs(t) + 3 * abs(C), A * B) + ceil(
        A + R + G + H + 3 * (abs(S) + abs(T)), 2
    )
    require(
        'two_fibre_mixed: sum(map(abs, v.values())) <= mass_bound and max(map(abs, v.values())) <= height_bound',
        sum(map(abs, v.values())) <= mass_bound
        and max(map(abs, v.values())) <= height_bound,
    )
    return (
        v,
        z,
        dict(
            forward_length=ell,
            forward_weight=L,
            backward_length=j,
            backward_weight=E,
            mass_bound=str(mass_bound),
            height_bound=str(height_bound),
        ),
    )


def source_test(name, w, label, eps, J=2048):
    started = time.time()
    D, N, H, b, s = actual_channel(w, label, eps)
    rows = observations(D, H, J)
    counts, witness = fibres(rows, D)
    summary = dict(
        name=name,
        K=len(w),
        A=sum(w),
        label=label,
        shift=eps,
        J=J,
        exact_affine_zero_parameters=int(D % H == 0),
        **counts,
    )
    if witness:
        scale = (mpz(1) << b) * mpz(3) ** s
        certs = []
        full = []
        for z, j, h, extra2, extra3 in witness:
            t, rem = divmod(mpz(6) ** j * h - D, H)
            require('two_fibre_mixed: rem == 0', rem == 0)
            raw = t * N + (scale - eps * t) * D
            require(
                'two_fibre_mixed: raw == scale * mpz(6) ** j * h and raw != 0',
                raw == scale * mpz(6) ** j * h and raw != 0,
            )
            v, z2, geometry = compile_normalized(
                w, label, eps, t, scale, b + j + extra2, s + j + extra3
            )
            require('two_fibre_mixed: z2 == z', z2 == z)
            certs.append((v, z))
            full.append(
                dict(
                    depth=j,
                    t=str(t),
                    scale=str(scale),
                    normalized_numerator=str(z),
                    raw_v2=b + j + extra2,
                    raw_v3=s + j + extra3,
                    **geometry,
                )
            )
        v = dict(certs[0][0])
        for ix, c in certs[1][0].items():
            add(v, ix, -c)
        if certs[0][1] < certs[1][1]:
            v = {ix: -c for ix, c in v.items()}
        DD, nums = chosen_rotations(w, set(v))
        require('two_fibre_mixed: DD == D', DD == D)
        residual = sum((c * nums[ix] for ix, c in v.items()), mpz(0))
        require(
            'two_fibre_mixed: residual == abs(certs[0][1] - certs[1][1]) and 0 < residual < 2 * D',
            residual == abs(certs[0][1] - certs[1][1]) and 0 < residual < 2 * D,
        )
        require(
            'two_fibre_mixed: sum(v.values()) % 2 == 0 and len(v) <= 7',
            sum(v.values()) % 2 == 0 and len(v) <= 7,
        )
        mass = sum(map(abs, v.values()))
        height = max(map(abs, v.values()))
        summary.update(
            depths=[row['depth'] for row in full],
            support=len(v),
            mass_bits=mass.bit_length(),
            height_bits=height.bit_length(),
            literal_ratio=float(residual / D),
            secs=time.time() - started,
        )
        cert = dict(
            **summary,
            original_D=str(D),
            literal_numerator=str(residual),
            mass=str(mass),
            height=str(height),
            lifts=full,
            coefficients={str(ix): str(c) for ix, c in sorted(v.items())},
        )
        (HERE / f'two_fibre_{name}_certificate.json').write_text(
            json.dumps(cert, indent=1)
        )
    else:
        summary['secs'] = time.time() - started
    (HERE / f'two_fibre_{name}.json').write_text(json.dumps(summary, indent=1))
    print(summary, flush=True)


def controls():
    result = []
    for label, w, p, c in [
        ('3minus5', [1, 2], 3, -1),
        ('3minus17', [1, 1, 1, 2, 1, 1, 4], 3, -1),
        ('5plus13', [1, 1, 5], 5, 1),
        ('5plus17', [1, 3, 3], 5, 1),
        ('terminal', [2], 3, 1),
    ]:
        for repeats in (1, 2, 3, 5, 8, 20):
            D, Ns = native_source(w * repeats, p, c)
            tested = zero_shifts = affine_zeros = zero_pairs = 0
            for N in Ns:
                for eps in (1, -1):
                    B = abs(N - eps * D)
                    if not B:
                        zero_shifts += 1
                        continue
                    v, b = gmpy2.remove(B, 2)
                    H, s = gmpy2.remove(v, p)
                    require('two_fibre_mixed: H % D == 0', H % D == 0)
                    obs = observations(D, H, 32, p=p)
                    record, witness = fibres(obs, D)
                    require(
                        "two_fibre_mixed: record['strict_nonzero_pairs'] == 0 and witness is None",
                        record['strict_nonzero_pairs'] == 0 and witness is None,
                    )
                    require(
                        'two_fibre_mixed: all((abs(row[0]) >= D and row[0] % D == 0 for row in obs))',
                        all((abs(row[0]) >= D and row[0] % D == 0 for row in obs)),
                    )
                    affine_zeros += int(D % H == 0)
                    zero_pairs += record['exact_zero_pairs']
                    tested += 1
            result.append(
                dict(
                    label=label,
                    repetitions=repeats,
                    tested=tested,
                    zero_shifts=zero_shifts,
                    exact_affine_zero_parameters=affine_zeros,
                    exact_zero_pairs=zero_pairs,
                )
            )
    (HERE / 'mixed_controls.json').write_text(json.dumps(result, indent=1))
    print('native_mixed_sources', len(result), flush=True)


def main():
    print('pid', os.getpid(), flush=True)
    controls()
    points = []
    for N in (297, 871):
        for eps, H, b, s in channels(mpz(N), mpz(5)):
            record, witness = fibres(observations(mpz(5), H, 128), mpz(5))
            row = dict(N=N, D=5, eps=eps, H=int(H), **record)
            if witness:
                row['witness'] = [
                    dict(z=int(z), depth=j, h=int(h)) for z, j, h, _, _ in witness
                ]
            points.append(row)
    (HERE / 'mixed_point_pairs.json').write_text(json.dumps(points, indent=1))
    print('point_pairs', points, flush=True)
    root = ROOT
    old = (
        root
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
    )
    for name, w, lab, eps in [
        ('cal122', [1, 2, 2], 'x0', 1),
        ('cal113', [1, 1, 3], 'x0', -1),
        ('source15601', json.loads(old.read_text()), 'q164', -1),
        ('source190537', json.loads(WORD.read_text()), 'q2', 1),
    ]:
        source_test(name, w, lab, eps)


if __name__ == '__main__':
    main()
