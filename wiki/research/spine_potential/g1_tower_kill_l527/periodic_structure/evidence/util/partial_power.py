"""Repunit factor split at the full q-adic valuation, not a whole d-block.

Every clock in the stated finite input domain is tested. Second factors
may be lifted above 2^e; all arithmetic admissions get the full decoder.
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

from checks import check
from clock_intervals import cap, clock_interval, repunit, valuation

HERE = Path(__file__).resolve().parent.parent / 'output'


def main():
    out = dict(
        domain=dict(
            depths=list(range(1, 13)),
            floors=[1, 2],
            exponents=list(range(1, 129)),
            exclusion='Q <= A, no repunit sign, negative Q-1 <= A, or du <= k',
        ),
        counts={},
        successes=[],
        near_passes=[],
    )
    for name, q, s in [('native', 3, 1), ('neg3', 3, -1), ('five', 5, 1)]:
        stats = Counter()
        for d in range(1, 13):
            Q = q**d
            for h in (1, 2):
                A = 2**h
                if Q <= A:
                    continue
                for e in range(1, 129):
                    H0 = 1 << e
                    H = H0 * H0
                    if H0 % q not in (1, q - 1):
                        stats['no_repunit_sign'] += 1
                        continue
                    s1 = -1 if H0 % q == 1 else 1
                    s2 = s * s1
                    k = valuation(H0 + s1, q)
                    z1 = (H0 + s1) // q**k
                    check(z1 > 0 and z1 % 2 and z1 % q, 'z1 > 0 and z1 % 2 and z1 % q')
                    interval = clock_interval(Q, A, e, s, 0)
                    if interval is None:
                        stats['degenerate_window_excluded'] += 1
                        continue
                    stats['repunit_inputs'] += 1
                    stats['split_not_at_d_multiple'] += int(k % d != 0)
                    lo, hi = interval
                    lo = max(lo, k // d + 1)
                    if lo > hi:
                        stats['empty_interval'] += 1
                        continue
                    stats['nonempty_intervals'] += 1
                    initial_M = q ** (d * lo - k)
                    initial_v = (s * H0 - s2) * pow(2 * H, -1, initial_M) % initial_M
                    F0 = 2 * initial_v * H - s * H0 + s2
                    b0 = min(hi, (valuation(F0, q) + k) // d)
                    check(b0 >= lo, 'b0 >= lo')
                    nearest = hi if s == 1 else lo
                    single = cap(Q, A, e, s, s1, s2, nearest) < initial_M
                    stats['global_cap_below_initial_modulus'] += int(single)
                    admitted = []
                    previous = 0
                    for u in range(lo, hi + 1):
                        stats['clock_cases'] += 1
                        M = q ** (d * u - k)
                        v = (s * H0 - s2) * pow(2 * H, -1, M) % M
                        check(v >= previous and v > 0, 'v >= previous and v > 0')
                        previous = v
                        check(
                            (v == initial_v) == (u <= b0),
                            '(v == initial_v) == (u <= b0)',
                        )
                        F = 2 * v * H - s * H0 + s2
                        check(F > 0 and F % M == 0, 'F > 0 and F % M == 0')
                        z2 = F // M
                        z = z1 * z2
                        X, Y = (A**u * H, Q**u)
                        check(
                            Y * z == s + H * (2 * v * (H0 + s1) - s),
                            'Y * z == s + H * (2 * v * (H0 + s1) - s)',
                        )
                        check(
                            repunit.v2(Y * z - s) == 2 * e,
                            'repunit.v2(Y * z - s) == 2 * e',
                        )
                        V = cap(Q, A, e, s, s1, s2, u)
                        small = v <= V
                        bank = (2 * v * (H0 + s1) - s) % (Q - A) == 0
                        check(
                            small
                            == (
                                z * abs(X * X - Y * Y)
                                <= (H - 1) * Q ** (u - 1) * (Q + A * H)
                            ),
                            'small == (z * abs(X * X - Y * Y) <= (H - 1) * Q ** (u - 1) * (Q + A * H))',
                        )
                        stats['size_pass'] += int(small)
                        stats['bank_pass'] += int(bank)
                        stats['factor_is_least'] += int(z2 < H0)
                        if single and small:
                            check(v == initial_v, 'v == initial_v')
                        if not small:
                            continue
                        data = dict(
                            q=q,
                            d=d,
                            h=h,
                            e=e,
                            s=s,
                            s1=s1,
                            k=k,
                            u=u,
                            v=v,
                            z1=z1,
                            z2=z2,
                            least_factor=z2 < H0,
                            bank=bank,
                            off_nearest=u != nearest,
                        )
                        if not bank:
                            out['near_passes'].append(data)
                            continue
                        stats['arithmetic_pass'] += 1
                        stats['arithmetic_partial_split'] += int(k % d != 0)
                        stats['arithmetic_lifted_factor'] += int(z2 >= H0)
                        stats['arithmetic_off_nearest'] += int(u != nearest)
                        verdict, cycle = repunit.decode(Q, s, h, u, 2 * e, z)
                        stats['decoder_' + verdict] += 1
                        data['verdict'] = verdict
                        n = (2 * v * (H0 + s1) - s) // (Q - A)
                        data['partner_start'] = n
                        check(n > 0 and n % 2 and n % q, 'n > 0 and n % 2 and n % q')
                        data['initial_floor_condition'] = (
                            1 + valuation(v, 2)
                        ) % h == 0 and (1 + valuation(v, 2)) // h <= u
                        if cycle:
                            check(
                                data['initial_floor_condition'],
                                "data['initial_floor_condition']",
                            )
                            data['cycle'] = cycle
                        out['successes'].append(data)
                        admitted.append((u, n, verdict, v))
                    if single and admitted:
                        check(
                            len({n for _, n, _, _ in admitted}) == 1,
                            'len({n for _, n, _, _ in admitted}) == 1',
                        )
                        check(
                            all((v == initial_v for _, _, _, v in admitted)),
                            'all((v == initial_v for _, _, _, v in admitted))',
                        )
                        check(
                            [u for u, _, _, _ in admitted]
                            == list(range(admitted[0][0], admitted[-1][0] + 1)),
                            '[u for u, _, _, _ in admitted] == list(range(admitted[0][0], admitted[-1][0] + 1))',
                        )
                        x, excess = (admitted[0][1], 0)
                        candidates = {u: verdict for u, _, verdict, _ in admitted}
                        for j in range(1, admitted[-1][0] + 1):
                            value = Q * x + s
                            check(value > 0, 'value > 0')
                            letter = repunit.v2(value)
                            if letter < h or excess + letter - h > 2 * e:
                                check(
                                    all(

                                            candidates[u] != 'cycle'
                                            for u in candidates
                                            if u >= j

                                    ),
                                    "all((candidates[u] != 'cycle' for u in candidates if u >= j))",
                                )
                                break
                            excess += letter - h
                            x = value >> letter
                            if j in candidates:
                                z2 = F0 // q ** (d * j - k)
                                m = (A**j * z1 * z2 - s) // (Q - A)
                                check(
                                    (excess == 2 * e and x == m)
                                    == (candidates[j] == 'cycle'),
                                    "(excess == 2 * e and x == m) == (candidates[j] == 'cycle')",
                                )
        out['counts'][name] = dict(stats)
        print(name, dict(stats), flush=True)
    (HERE / 'partial_power.json').write_text(json.dumps(out, indent=2) + '\n')
    print(
        'success records',
        len(out['successes']),
        'size-only records',
        len(out['near_passes']),
        flush=True,
    )


if __name__ == '__main__':
    main()
