"""Exact paid operations; all generated data belong to ignored output/."""

import json
import math

from arithmetic import HERE, check, fixture, prefix, norm, out, valuation, c

from fractions import Fraction as F


def optimize(B0, H, clock, cap, old_vector, q=3):
    end = H << clock
    check(H & 1 and B0 & 1, 'odd source and terminal factors')
    oB, oH = out(B0, q), out(H, q)
    vB, vH = valuation(B0, q), valuation(H, q)
    gout = math.gcd(oB, oH)
    fixed_product = (oB // gout) * (oH // gout)
    oldH, oldW, oldD, _ = norm(old_vector, q)
    U = B0
    best = None
    count = 0
    for b in range(cap):
        check(vB + b != vH, 'all-shift reduction requires unequal q-valuations')
        floor = end.bit_length() - U.bit_length()
        if floor >= 0 and (U << floor) > end:
            floor -= 1
        candidates = {0, clock, max(0, floor), max(0, floor + 1)}
        for shift in candidates:
            moved = U << shift
            residual = end - moved
            if not residual:
                continue
            common2 = min(clock, shift)
            commonq = min(vH, b + vB)
            r2 = common2 if shift != clock else valuation(residual, 2)
            rout = (abs(residual) >> r2) // q**commonq
            gcd = ((q**commonq) * gout) << common2
            hh = max(end, moved) // gcd
            ww = fixed_product * (rout // gout)
            if best is None or hh * best['W'] > best['H'] * ww:
                direct = norm([moved, residual, -end], q)
                check(
                    (hh, ww) == direct[:2],
                    'fast full norm at every candidate improvement',
                )
                best = dict(
                    H=hh,
                    W=ww,
                    b=b,
                    shift=shift,
                    sign=1 if residual > 0 else -1,
                    v2_residual=r2,
                    gcd2=common2,
                    gcdq=commonq,
                    delta=math.log2(hh) - math.log2(ww),
                )
            count += 1
        U *= q
    best['beats_original'] = best['H'] * oldW > oldH * best['W']
    best['delta'] = round(best['delta'], 6)
    del best['H'], best['W']
    return dict(
        clock=clock,
        phase_cap_exclusive=cap,
        dyadic_shifts='all nonnegative integers',
        candidates=count,
        original_delta=round(oldD, 6),
        best=best,
    )


def ordinary():
    records = []
    for name, ns in [('crt', [1, 2]), ('deep', [1, 2, 19])]:
        rows = fixture(name)
        for n in ns:
            B0, Bn, N, O, ts = prefix(rows, n)
            l, K = max(c.runs(Bn - 1), key=lambda x: x[1] - x[0])
            D = (1 << l) - 1 - ((Bn - 1) % (1 << l))
            H = (Bn + D) >> K
            old = [3**O * B0] + ts + [D << N, -(H << (N + K))]
            result = dict(
                name=name, n=n, block=[l, K], **optimize(B0, H, N + K, O, old)
            )
            check(
                not result['best']['beats_original'],
                'optimized merged repair does not improve fixture Phi',
            )
            print(json.dumps(result), flush=True)
            records.append(result)
    return records


def controls():
    import arithmetic as chart

    records = []
    for q, sign, start, period in [(3, -1, 5, [1, 1, 0]), (5, 1, 1, [1, 1, 0, 0, 0])]:
        word = period * 4
        x = start
        xs = [x]
        for bit in word:
            check(x & 1 == bit, 'control actual input parity')
            x = (q * x + sign) // 2 if bit else x // 2
            xs.append(x)
        ys = [(q - 2) * x + sign for x in xs]
        check(ys == chart.chart_chain(word, q, sign, ys[0]), 'exact control chart')
        if q == 5:
            check(all(y % 3 == 1 for y in ys), 'multiplier-five state congruence')
        anchors = [len(period) * i for i in range(4)]
        rows = chart.stretch_ledger(ys, word, anchors, q, sign)
        B0 = rows[0]['B']
        N = O = 0
        ts = []
        for row in rows:
            # Multiply old identity by q^(o+d); add the signed stretch toll
            # at its own phase q^d and old dyadic location 2^N.
            increase = row['o'] + row['d']
            ts = [t * q**increase for t in ts] + [(row['A'] * q ** row['d']) << N]
            N += row['k']
            O += increase
        Bn = q ** rows[-1]['d'] * rows[-1]['m']
        check(
            Bn << N == q**O * B0 + sum(ts), 'control original prefix with signed toll'
        )
        l, K = max(c.runs(Bn - 1), key=lambda x: x[1] - x[0])
        D = (1 << l) - 1 - ((Bn - 1) % (1 << l))
        H = (Bn + D) >> K
        old = [q**O * B0] + ts + [D << N, -(H << (N + K))]
        proper_zero = []
        for mask in range(1, (1 << len(old)) - 1):
            if sum(x for i, x in enumerate(old) if (mask >> i) & 1) == 0:
                proper_zero.append(mask)
        result = dict(
            q=q,
            sign=sign,
            seed=start,
            N=N,
            O=O,
            source=B0,
            old_proper_zero_subsums=proper_zero,
            **optimize(B0, H, N + K, O, old, q),
        )
        print(json.dumps(result), flush=True)
        records.append(result)
    # Preserve the seed-seven exceptional affine form independently in Q.
    banks = [
        (F(1, 8), F(1, 8)),
        (F(27, 32), F(35, 32)),
        (F(81, 256), F(201, 256)),
        (F(243, 4096), F(2395, 4096)),
    ]
    weights = [629, -963, 295, 195]
    scales = [9, 1, 1, 1]
    check(
        sum(a * b for a, b in zip(weights, [1, 3, 7, 1])) == 0,
        'seed seven toll annihilator',
    )
    U = sum(w * s * a for w, s, (a, b) in zip(weights, scales, banks))
    V = sum(w * s * b for w, s, (a, b) in zip(weights, scales, banks))
    check(
        (U, V) == (F(9, 4096), F(-63, 4096)) and U * 7 + V == 0, 'Delta(u)=9(u-7)/4096'
    )
    records.append(dict(seed_seven_delta=[str(U), str(V)], at_seven=str(U * 7 + V)))
    return records
