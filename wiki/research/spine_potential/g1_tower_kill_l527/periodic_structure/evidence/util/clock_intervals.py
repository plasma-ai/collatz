"""Exact first test of all clocks for a prescribed repunit factor.

This tests a construction interface, not a census of arbitrary orbits.
The clock interval is complete for each listed input. No decimal decision
is retained: numerical proposals are corrected by integer comparisons.
"""
from __future__ import annotations

import json
from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path

from checks import check

import repunit_factors as repunit

HERE = Path(__file__).resolve().parent.parent / 'output'


def valuation(n, p):
    check(n, 'n')
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def clock_interval(Q, A, e, s, u1):
    H = 1 << 2 * e
    if s == -1 and Q - 1 <= A:
        return None
    with localcontext() as ctx:
        ctx.prec = 60
        target = Decimal(2 * e) * Decimal(2).ln()
        if s == 1:
            lo = int(target / (Decimal(Q + 1) / A).ln())
            hi = int(target / (Decimal(Q) / A).ln())
        else:
            lo = int(target / (Decimal(Q) / A).ln())
            hi = int(target / (Decimal(Q - 1) / A).ln())
    if s == 1:
        lower = lambda u: (Q + 1) ** u >= A**u * H
        upper = lambda u: Q**u < A**u * H
    else:
        lower = lambda u: Q**u > A**u * H
        upper = lambda u: (Q - 1) ** u <= A**u * H
    while lo > 0 and lower(lo - 1):
        lo -= 1
    while not lower(lo):
        lo += 1
    while hi >= 0 and (not upper(hi)):
        hi -= 1
    while upper(hi + 1):
        hi += 1
    return (max(lo, 2 * u1 + 1), hi)


def cap(Q, A, e, s, s1, s2, u):
    H0 = 1 << e
    H = H0 * H0
    X, Y = (A**u * H, Q**u)
    delta = abs(X * X - Y * Y)
    numerator = (H0 - s1) * (Q + A * H) * Y * Y + Q * (s * H0 - s2) * delta
    return Fraction(numerator, 2 * Q * H * delta)


def arithmetic(Q, A, e, s, s1, s2, u1, u, v):
    H0 = 1 << e
    H = H0 * H0
    Y1, Y2 = (Q**u1, Q ** (u - u1))
    z1 = (H0 + s1) // Y1
    F = 2 * v * H - s * H0 + s2
    check(F > 0 and F % Y2 == 0, 'F > 0 and F % Y2 == 0')
    z2 = F // Y2
    least = z2 < H0
    small = v <= cap(Q, A, e, s, s1, s2, u)
    bank = (2 * v * (H0 + s1) - s) % (Q - A) == 0
    X, Y = (A**u * H, Q**u)
    Znum = (H - 1) * Q ** (u - 1) * (Q + A * H)
    Zden = abs(X * X - Y * Y)
    check(small == (z1 * z2 * Zden <= Znum), 'small == (z1 * z2 * Zden <= Znum)')
    if least:
        check(z2 == s2 * pow(Y2, -1, H0) % H0, 'z2 == s2 * pow(Y2, -1, H0) % H0')
        check(
            repunit.v2(Y * z1 * z2 - s) == 2 * e, 'repunit.v2(Y * z1 * z2 - s) == 2 * e'
        )
    return (least, small, bank, z1 * z2)


def test_case(q, d, h, u1, e, s, s1, stats, records):
    Q, A = (q**d, 2**h)
    s2 = s * s1
    H0 = 1 << e
    H = H0 * H0
    Y1 = Q**u1
    check((H0 + s1) % Y1 == 0, '(H0 + s1) % Y1 == 0')
    interval = clock_interval(Q, A, e, s, u1)
    if interval is None:
        stats['degenerate_window_excluded'] += 1
        return
    lo, hi = interval
    stats['repunit_inputs'] += 1
    if lo > hi:
        stats['empty_clock_interval'] += 1
        return
    stats['nonempty_clock_intervals'] += 1
    stats['multi_clock_intervals'] += int(lo < hi)
    nearest = hi if s == 1 else lo
    modulus = Q ** (lo - u1)
    initial_v = (s * H0 - s2) * pow(2 * H, -1, modulus) % modulus
    vmax = cap(Q, A, e, s, s1, s2, nearest)
    unique_segment = vmax < modulus
    stats['global_cap_below_initial_modulus'] += int(unique_segment)
    initial_F = 2 * initial_v * H - s * H0 + s2
    last_same = min(hi, u1 + valuation(initial_F, q) // d)
    check(last_same >= lo, 'last_same >= lo')
    arith_clocks = []
    decoded = []
    vs = []
    for u in range(lo, hi + 1):
        stats['clock_cases'] += 1
        Y2 = Q ** (u - u1)
        v = (s * H0 - s2) * pow(2 * H, -1, Y2) % Y2
        if vs:
            check(v >= vs[-1], 'v >= vs[-1]')
        vs.append(v)
        check(
            (v == initial_v) == (u <= last_same), '(v == initial_v) == (u <= last_same)'
        )
        least, small, bank, z = arithmetic(Q, A, e, s, s1, s2, u1, u, v)
        stats['exact_bit_and_least_factors'] += int(least)
        stats['size_without_least'] += int(small)
        stats['bank_without_other_filters'] += int(bank)
        if unique_segment and small:
            check(v == initial_v, 'v == initial_v')
        if least or small:
            stats['retained_near_pass'] += 1
            records.append(
                dict(
                    q=q,
                    d=d,
                    h=h,
                    u1=u1,
                    e=e,
                    s=s,
                    s1=s1,
                    u=u,
                    v=v,
                    least=least,
                    small=small,
                    bank=bank,
                    nearest=u == nearest,
                    kind='near_pass',
                )
            )
        if not (least and small and bank):
            continue
        stats['arithmetic_pass'] += 1
        stats['arithmetic_off_nearest'] += int(u != nearest)
        arith_clocks.append(u)
        verdict, cycle = repunit.decode(Q, s, h, u, 2 * e, z)
        stats['decoder_' + verdict] += 1
        n = (2 * v * (H0 + s1) - s) // (Q - A)
        check(n > 0 and n % 2 and n % q, 'n > 0 and n % 2 and n % q')
        check(
            valuation((Q - A) * n + s, 2) == 1 + valuation(v, 2),
            'valuation((Q - A) * n + s, 2) == 1 + valuation(v, 2)',
        )
        item = dict(
            q=q,
            d=d,
            h=h,
            u1=u1,
            e=e,
            s=s,
            s1=s1,
            kind='arithmetic_pass',
            u=u,
            v=v,
            bank=n,
            verdict=verdict,
            nearest=u == nearest,
        )
        if cycle:
            item['cycle'] = cycle
        records.append(item)
        decoded.append((u, n, verdict))
    if unique_segment:
        if s == 1:
            last = arithmetic(Q, A, e, s, s1, s2, u1, last_same, initial_v)
            check(
                bool(arith_clocks) == all(last[:3]),
                'bool(arith_clocks) == all(last[:3])',
            )
        if arith_clocks:
            check(
                arith_clocks == list(range(min(arith_clocks), max(arith_clocks) + 1)),
                'arith_clocks == list(range(min(arith_clocks), max(arith_clocks) + 1))',
            )
            check(
                len({n for _, n, _ in decoded}) == 1,
                'len({n for _, n, _ in decoded}) == 1',
            )
            n = decoded[0][1]
            x, excess = (n, 0)
            verdicts = {u: verdict for u, _, verdict in decoded}
            u_max = max(arith_clocks)
            for j in range(1, u_max + 1):
                value = Q * x + s
                check(value > 0, 'value > 0')
                k = repunit.v2(value)
                if k < h or excess + k - h > 2 * e:
                    check(
                        all(verdicts[u] != 'cycle' for u in arith_clocks if u >= j),
                        "all((verdicts[u] != 'cycle' for u in arith_clocks if u >= j))",
                    )
                    break
                excess += k - h
                x = value >> k
                if j in verdicts:
                    z2 = initial_F // Q ** (j - u1)
                    z1 = (H0 + s1) // Y1
                    m = (A**j * z1 * z2 - s) // (Q - A)
                    check(
                        (excess == 2 * e and x == m) == (verdicts[j] == 'cycle'),
                        "(excess == 2 * e and x == m) == (verdicts[j] == 'cycle')",
                    )


def main():
    output = dict(
        domain=dict(
            depths=list(range(1, 7)),
            floors=[1, 2],
            u1=[1, 2, 3],
            odd_multipliers=list(range(1, 16, 2)),
            e_min=2,
            e_max=512,
            exclusion='negative clocks with Q-1 <= A',
        ),
        counts={},
        arithmetic_records=[],
    )
    for name, q, s in [('native', 3, 1), ('neg3', 3, -1), ('five', 5, 1)]:
        stats = Counter()
        records = []
        for d in range(1, 7):
            Q = q**d
            for h in (1, 2):
                if 2**h >= Q:
                    continue
                for u1 in (1, 2, 3):
                    for s1 in (-1, 1):
                        base = (q - 1) * q ** (d * u1 - 1) // (2 if s1 == 1 else 1)
                        for r in range(1, 16, 2):
                            e = base * r
                            if 2 <= e <= 512:
                                test_case(q, d, h, u1, e, s, s1, stats, records)
        output['counts'][name] = dict(stats)
        output['arithmetic_records'].extend(records)
        print(name, dict(stats), flush=True)
    controls = [
        (3, 1, 1, 1, 1, 1),
        (3, -1, 1, 2, 1, 1),
        (9, -1, 1, 1, 2, 3),
        (5, 1, 1, 3, 4, 5),
    ]
    output['decoder_controls'] = []
    for Q, s, h, u, E, z in controls:
        verdict, cycle = repunit.decode(Q, s, h, u, E, z)
        check(verdict == 'cycle', "verdict == 'cycle'")
        output['decoder_controls'].append(
            dict(Q=Q, s=s, h=h, u=u, E=E, z=z, cycle=cycle)
        )
    check(2**22 > 4608 * 29**2, '2 ** 22 > 4608 * 29 ** 2')
    check(3 * 1081 * 4**14 < 2**40, '3 * 1081 * 4 ** 14 < 2 ** 40')
    check(2**256 > 2**40 * 256**15, '2 ** 256 > 2 ** 40 * 256 ** 15')
    check(2 * 256**15 > 257**15, '2 * 256 ** 15 > 257 ** 15')
    output['exact_tail_anchors'] = 4
    (HERE / 'clock_intervals.json').write_text(json.dumps(output, indent=2) + '\n')
    print('retained records', len(output['arithmetic_records']), flush=True)


if __name__ == '__main__':
    main()
