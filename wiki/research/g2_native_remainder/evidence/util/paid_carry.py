"""Exact fixed-seven-step count/carry transducer; tests potential premises.

The cylinder source is only a finite positive ordinary witness.
"""

from __future__ import annotations

import heapq
from fractions import Fraction as Q

from .obligations import require


def power3(k):
    return Q(3**k) if k >= 0 else Q(1, 3 ** (-k))


def scan(depth):
    powers = [3**i for i in range(7 * depth + 1)]
    lam = Q(243, 128)
    cap = Q(208, 115)
    price_checks = 0
    states = [(1, 92, 176, 0, 8, 0, Q(0), 0), (1, 40, 77, 1, 3, 0, Q(0), 1)]
    events = dict(
        negative_count=None,
        negative_carry=None,
        large_carry=None,
        zero_lift_rising_debt=None,
    )
    extreme = {}
    count = 0
    while states:
        N, r, end, code, out, ones, B, last = states.pop()
        if N == depth:
            continue
        inv = pow(powers[5 * N], -1, 128)
        for s, residue, dep in ((0, 92, 172), (1, 40, 136)):
            h = (residue - end) * inv % 128
            nr = r + (h << 7 * N)
            anchor = end + powers[5 * N] * h
            ne = (243 * anchor + dep) // 128
            no = out + 13 * h * powers[ones]
            word, odd, E = ('', 0, 0)
            for j in range(7):
                bit = int(no % 2 == 0)
                word += str(bit)
                if bit:
                    no = 3 * no // 2
                    odd += 1
                    E *= 3
                else:
                    no = (no + 1) // 2
                    E += 2**j
            oo = ones + odd
            K = 5 * N - oo
            pK = power3(K)
            R = 2 * anchor - ne
            nB = pK * no - R
            D = 172 - 36 * (2 * last - s)
            require(
                nB == (243 * B + pK * E - D) / 128, 'nB == (243 * B + pK * E - D) / 128'
            )
            require(
                R.denominator == 1 if isinstance(R, Q) else True,
                'R.denominator == 1 if isinstance(R, Q) else True',
            )
            nc = code | s << N
            q = next((j for j in range(1, N + 1) if nc >> j & 1 != nc & 1), None)
            if q is not None:
                require(
                    128**q <= 115 * nr + 172 - 36 * (nc & 1),
                    '128 ** q <= 115 * nr + 172 - 36 * (nc & 1)',
                )
                jstar = q if nc & 1 else q + 1
                if N >= jstar:
                    Bj = Q(4) if nc & 1 else Q(85 if nc >> jstar & 1 else 22)
                    lower = cap + (Bj - cap) * lam ** (N - jstar)
                    require(nB >= lower and nB >= 2, 'nB >= lower and nB >= 2')
                    R0 = (13 * nr - (172 - 36 * (nc & 1))) // 128
                    cstar = (Bj - cap) * lam ** (-jstar)
                    require(
                        0 < nB / pK <= no <= (1 + (R0 + cap) / cstar) * (nB / pK),
                        '0 < nB / pK <= no <= (1 + (R0 + cap) / cstar) * (nB / pK)',
                    )
                    price_checks += 1
            row = dict(
                N=N + 1,
                bits=''.join((str(nc >> j & 1) for j in range(N + 1))),
                original=nr,
                R0=(13 * nr - (172 - 36 * (nc & 1))) // 128,
                i=N,
                source=anchor,
                remainder=R,
                output=no,
                output_word=word,
                output_ones=oo,
                K=K,
                B=str(nB),
                normalized_carry=str(nB / pK),
                lift=h,
                previous_K=5 * (N - 1) - ones,
                previous_B=str(B),
            )
            count += 1
            tests = dict(
                negative_count=K < 0,
                negative_carry=nB < 0,
                large_carry=nB / pK > 2,
                zero_lift_rising_debt=h == 0 and K > 5 * (N - 1) - ones,
            )
            for name, test in tests.items():
                if test and (events[name] is None or row['N'] < events[name]['N']):
                    events[name] = row
            for name, value in (
                ('max_K', K),
                ('max_B', nB),
                ('max_normalized_carry', nB / pK),
                ('min_normalized_carry', -nB / pK),
            ):
                if name not in extreme or value > extreme[name][0]:
                    extreme[name] = (value, row)
            states.append((N + 1, nr, ne, nc, no, oo, nB, s))
    return dict(
        depth=depth,
        tested=count,
        price_checks=price_checks,
        events=events,
        extremes={k: dict(value=str(v), witness=r) for k, (v, r) in extreme.items()},
    )


def beam(depth, width):
    """Try to cross K=0 with a large positive carry. Non-exhaustive."""
    powers = [3**i for i in range(7 * depth + 1)]
    states = [(92, 176, 0, 8, 0, Q(0), 0), (40, 77, 1, 3, 0, Q(0), 1)]
    found = []
    tested = 0
    for N in range(1, depth):
        new = []
        inv = pow(powers[5 * N], -1, 128)
        for r, end, code, out, ones, B, last in states:
            for s, residue, dep in ((0, 92, 172), (1, 40, 136)):
                h = (residue - end) * inv % 128
                nr = r + (h << 7 * N)
                anchor = end + powers[5 * N] * h
                ne = (243 * anchor + dep) // 128
                no = out + 13 * h * powers[ones]
                word, odd, E = ('', 0, 0)
                for j in range(7):
                    bit = int(no % 2 == 0)
                    word += str(bit)
                    if bit:
                        no = 3 * no // 2
                        odd += 1
                        E *= 3
                    else:
                        no = (no + 1) // 2
                        E += 2**j
                oo = ones + odd
                K = 5 * N - oo
                pK = power3(K)
                R = 2 * anchor - ne
                nB = pK * no - R
                D = 172 - 36 * (2 * last - s)
                require(
                    nB == (243 * B + pK * E - D) / 128,
                    'nB == (243 * B + pK * E - D) / 128',
                )
                require(nB >= 0, 'nB >= 0')
                if B >= 2:
                    require(
                        115 * nB - 208 >= Q(243, 128) * (115 * B - 208),
                        '115 * nB - 208 >= Q(243, 128) * (115 * B - 208)',
                    )
                nc = code | s << N
                st = (nr, ne, nc, no, oo, nB, s)
                tested += 1
                new.append((-K, nB, st))
                if K < 0:
                    row = dict(
                        N=N + 1,
                        bits=''.join((str(nc >> j & 1) for j in range(N + 1))),
                        original=nr,
                        R0=(13 * nr - (172 - 36 * (nc & 1))) // 128,
                        i=N,
                        source=anchor,
                        remainder=R,
                        output=no,
                        output_word=word,
                        output_ones=oo,
                        K=K,
                        B=str(nB),
                    )
                    found.append(row)
        print(
            'depth',
            N + 1,
            'min_K',
            -max((row[0] for row in new)),
            'negative',
            len(found),
            flush=True,
        )
        states = [st for _, _, st in heapq.nlargest(width, new)]
        if found:
            break
    min_K = min((5 * N - st[4] for st in states))
    minimum_states = [
        dict(
            K=5 * N - st[4],
            B=str(st[5]),
            bits=''.join((str(st[2] >> j & 1) for j in range(N + 1))),
        )
        for st in states
        if 5 * N - st[4] == min_K
    ]
    return dict(
        tested=tested,
        found=found[:10],
        minimum_states=minimum_states[:20],
        scope='non-exhaustive beam',
    )


def controls():
    z, seen, orbit = (4, set(), [])
    while z not in seen:
        seen.add(z)
        orbit.append(z)
        z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
    require(
        7 not in seen and orbit == [4, 6, 9, 5, 3, 2],
        '7 not in seen and orbit == [4, 6, 9, 5, 3, 2]',
    )
    z, ones = (4, 0)
    KK = [0]
    for t in range(7 * 200):
        ones += int(z % 2 == 0)
        z = 3 * z // 2 if z % 2 == 0 else (z - 1) // 2
        if (t + 1) % 7 == 0:
            KK.append(5 * ((t + 1) // 7) - ones)
    for i in range(100):
        for k in range(100):
            require(
                -Q(2, 3) <= KK[i + k] - KK[i] <= Q(k, 3) + Q(2, 3),
                '-Q(2, 3) <= KK[i + k] - KK[i] <= Q(k, 3) + Q(2, 3)',
            )
    require(Q(243, 128) ** 3 > 3, 'Q(243, 128) ** 3 > 3')
    return dict(
        carry_source_4_orbit=orbit,
        negative_control_K=KK[:16],
        negative_control_cone=dict(gamma='1/3', b='2/3', c='2/3'),
    )
