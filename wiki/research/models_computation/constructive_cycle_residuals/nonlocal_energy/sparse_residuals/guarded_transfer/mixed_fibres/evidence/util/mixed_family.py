"""Two-prime affine family, with its exact zero fibre removed."""

from common import HERE, ROOT, WORD, require

import heapq
import json
import math
import os
from pathlib import Path
import random
import re
import sys
import time
from binary_channel import complete_orbit
from compile_sparse import compile_word
from screen_fast import compose
from chan import channels, gmpy2, mpz


def nonzero_center(n, M):
    h = n % M
    if not h:
        return M
    return h - M if 2 * h > M else h


def group_orbit(D, H, primes=(2, 3)):
    """All nonzero least representatives of D times the prime-generated group."""
    M = abs(H)
    if M == 1:
        return [1]
    seen = {D % M}
    queue = [D % M]
    cursor = 0
    while cursor < len(queue):
        h = queue[cursor]
        cursor += 1
        for p in primes:
            n = h * p % M
            if n not in seen:
                seen.add(n)
                queue.append(n)
    return [nonzero_center(h, M) for h in queue]


def brute6(D, H, J):
    M = abs(H)
    if M == 1:
        return list(range(J + 1)) if 1 < D else []
    inv = pow(6, -1, M)
    h = D % M
    out = []
    for j in range(J + 1):
        if abs(nonzero_center(h, M)) < D:
            out.append(j)
        h = h * inv % M
    return out


def visits6(D, H, J, first_only=False):
    D = mpz(D)
    M = abs(mpz(H))
    if D % M == 0:
        if M < D:
            return [0] if first_only else list(range(J + 1))
        return []
    if M < 2 * D:
        if first_only:
            return [0]
        return brute6(int(D), int(H), J)
    P = mpz(6) ** J
    if M >= (P + 1) * D:
        return []
    z = -D * gmpy2.invert(M, P) % P
    L = max(0, (M.bit_length() - D.bit_length() - 3) * 3868 // 10000)
    power = mpz(6) ** L
    while M >= 24 * power * D:
        L += 1
        power *= 6
    while L and M < 4 * power * D:
        L -= 1
        power //= 6
    if L == 0:
        ranges = [range(1, J + 1)]
    else:
        digits = gmpy2.digits(z, 6).zfill(J)
        ranges = [
            range(J - m.end() + L, J - m.start() + 1)
            for m in re.finditer('0{%d,}|5{%d,}' % (L, L), digits)
        ]
    out = []
    for inds in ranges:
        for j in inds:
            Q = mpz(6) ** j
            t = z % Q
            if 2 * t >= Q:
                t -= Q
            if 0 < abs(D + M * t) < Q * D:
                out.append(j)
                if first_only:
                    return out
    return sorted(out)


def test():
    rng = random.Random(9665006)
    count = 0
    for J in (1, 2, 3, 10, 31, 100):
        for _ in range(160):
            D = 6 * rng.randrange(1, 1000) + rng.choice((1, 5))
            H = 6 * rng.randrange(1, 10000) + rng.choice((1, 5))
            require(
                'mixed_family: visits6(D, H, J) == brute6(D, H, J)',
                visits6(D, H, J) == brute6(D, H, J),
            )
            count += 1
    for D, H in [(35, 5), (35, 7), (35, 35), (5, 1), (1, 1), (5, 35)]:
        require(
            'mixed_family: visits6(D, H, 30) == brute6(D, H, 30)',
            visits6(D, H, 30) == brute6(D, H, 30),
        )
        count += 1
    point = []
    for N in (151, 871):
        row = dict(N=N, D=5, channels=[])
        for eps, H, b, s in channels(mpz(N), mpz(5)):
            orbit = group_orbit(5, int(H))
            row['channels'].append(
                dict(eps=eps, H=int(H), size=len(orbit), minimum=min(map(abs, orbit)))
            )
            if N == 871:
                require(
                    'mixed_family: min(map(abs, orbit)) == 5', min(map(abs, orbit)) == 5
                )
        point.append(row)
    for H in (73, 433):
        require(
            'mixed_family: all((H % d for d in range(2, math.isqrt(H) + 1)))',
            all((H % d for d in range(2, math.isqrt(H) + 1))),
        )
        require(
            'mixed_family: all((pow(a, (H - 1) // 2, H) == 1 for a in (-1, 2, 3)))',
            all((pow(a, (H - 1) // 2, H) == 1 for a in (-1, 2, 3))),
        )
        require(
            'mixed_family: pow(5, (H - 1) // 2, H) == H - 1',
            pow(5, (H - 1) // 2, H) == H - 1,
        )
    record = dict(direct=count, point_tests=point)
    (HERE / 'mixed_validation.json').write_text(json.dumps(record, indent=1))
    print('mixed_validation', record, flush=True)


def point_escape(limit=100001):
    old_cache = {}
    mixed_cache = {}

    def old(H):
        H = abs(int(H))
        if H not in old_cache:
            old_cache[H] = [
                min(map(abs, complete_orbit(5, H, 3, 2))),
                min(map(abs, complete_orbit(5, H, 2, 3))),
            ]
        return old_cache[H]

    checked = 0
    trapped = 0
    for N in range(7, limit, 2):
        if N % 5 == 0:
            continue
        cs = list(channels(mpz(N), mpz(5)))
        checked += 1
        if any((min(old(H)) < 5 for _, H, _, _ in cs)):
            continue
        trapped += 1
        for eps, H, b, s in cs:
            hh = abs(int(H))
            if hh not in mixed_cache:
                mixed_cache[hh] = min(map(abs, group_orbit(5, hh)))
            if mixed_cache[hh] < 5:
                row = dict(
                    N=N,
                    D=5,
                    checked=checked,
                    four_channel_traps=trapped,
                    successful_shift=eps,
                    H=int(H),
                    mixed_minimum=mixed_cache[hh],
                    old=[dict(eps=e, H=int(h), minima=old(h)) for e, h, _, _ in cs],
                )
                (HERE / 'mixed_point_escape.json').write_text(json.dumps(row, indent=1))
                print('mixed_point_escape', row, flush=True)
                return
    row = dict(no_escape_below=limit, checked=checked, four_channel_traps=trapped)
    (HERE / 'mixed_point_escape.json').write_text(json.dumps(row, indent=1))
    print('mixed_point_escape', row, flush=True)


def select_channels(w, limit=128):
    A, P, first = compose(w)
    D = (mpz(1) << A) - P
    n = first
    heap = []
    held = set()
    serial = 0
    for i, e in enumerate(w):
        entries = [('x%d' % i, n)]
        if w[i - 1] > 1:
            k = 1
            while w[(i + k - 1) % len(w)] == 1:
                k += 1
            require('mixed_family: (n + D) % (1 << k) == 0', (n + D) % (1 << k) == 0)
            entries.append(('q%d' % i, n + D >> k))
        for lab, N in entries:
            for eps, H, b, s in channels(N, D):
                if H is None:
                    continue
                key = abs(H)
                if key in held or (len(heap) == limit and key >= -heap[0][0]):
                    continue
                row = (lab, N, eps, H, b, s)
                serial += 1
                if len(heap) == limit:
                    removed = heapq.heapreplace(heap, (-key, serial, row))
                    held.remove(-removed[0])
                else:
                    heapq.heappush(heap, (-key, serial, row))
                held.add(key)
        nxt = 3 * n + D
        require('mixed_family: nxt % (1 << e) == 0', nxt % (1 << e) == 0)
        n = nxt >> e
    require('mixed_family: n == first', n == first)
    return (D, [item[2] for item in sorted(heap, key=lambda item: -item[0])])


def source_test(name, w):
    started = time.time()
    D, pool = select_channels(w)
    K = len(w)
    for count, (lab, N, eps, H, b, s) in enumerate(pool, 1):
        depths = visits6(D, H, K, first_only=True)
        if not depths:
            continue
        j = visits6(D, H, K)[0] if depths[0] else 0
        M = abs(H)
        h = (
            nonzero_center(D * pow(gmpy2.invert(mpz(6), M), j, M), M)
            if M > 1
            else mpz(1)
        )
        require('mixed_family: 0 < abs(h) < D', 0 < abs(h) < D)
        t, rem = divmod(mpz(6) ** j * h - D, H)
        require('mixed_family: rem == 0', rem == 0)
        scale = (mpz(1) << b) * mpz(3) ** s
        raw = t * N + (scale - eps * t) * D
        require(
            'mixed_family: raw == scale * (D + H * t) and raw != 0',
            raw == scale * (D + H * t) and raw != 0,
        )
        norm, v2 = gmpy2.remove(abs(raw), 2)
        norm, v3 = gmpy2.remove(norm, 3)
        require('mixed_family: 0 < norm < D', 0 < norm < D)
        row = dict(
            label=lab,
            shift=eps,
            t=str(t),
            scale=str(scale),
            depth=j,
            raw_v2=v2,
            raw_v3=v3,
            source_K=K,
            source_A=sum(w),
            J=K,
            normalized_ratio=float(norm / D),
            tested=count,
            exact_zero_parameters=1 if D % H == 0 else 0,
            raw_mass_bound_bits=(5 * scale + 6 * abs(t)).bit_length(),
            secs=time.time() - started,
        )
        (HERE / f'mixed_{name}.json').write_text(json.dumps(row, indent=1))
        cert = compile_word(w, row)
        (HERE / f'compiled_mixed_{name}.json').write_text(json.dumps(cert, indent=1))
        print(
            name, {k: v for k, v in row.items() if k not in ('t', 'scale')}, flush=True
        )
        print(
            'compiled',
            {
                k: v
                for k, v in cert.items()
                if k
                in (
                    'K',
                    'source_channel',
                    'depth',
                    'forward_length',
                    'forward_weight',
                    'backward_length',
                    'backward_weight',
                    'mass_bits',
                    'height_bits',
                    'support',
                    'literal_ratio',
                )
            },
            flush=True,
        )
        return
    row = dict(
        no_visit_selected=True, tested=len(pool), K=K, J=K, secs=time.time() - started
    )
    (HERE / f'mixed_{name}.json').write_text(json.dumps(row, indent=1))
    print(name, row, flush=True)


def main():
    print('pid', os.getpid(), flush=True)
    test()
    point_escape()
    root = ROOT
    old = (
        root
        / 'wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/sparse_residuals/guarded_transfer/evidence/assets/near_critical_word.json'
    )
    for name, w in [
        ('cal122', [1, 2, 2]),
        ('cal113', [1, 1, 3]),
        ('source15601', json.loads(old.read_text())),
        ('source190537', json.loads(WORD.read_text())),
    ]:
        source_test(name, w)


if __name__ == '__main__':
    main()
