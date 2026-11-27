"""Exact paid operations; all generated data belong to ignored output/."""

import json
import math

from arithmetic import HERE, check, fixture, prefix, norm, out, valuation, c


def sparse_power(q, exponent, phase_cap):
    """Positive greedy 2,q expansion, exact comparisons, bounded q phase."""
    powers = [q**b for b in range(phase_cap + 1)]
    remaining = q**exponent
    terms = []
    while remaining:
        best = (0, 0, 0)
        for b, power in enumerate(powers):
            if power > remaining:
                break
            r = remaining.bit_length() - power.bit_length()
            if power << r > remaining:
                r -= 1
            value = power << r
            if value > best[0]:
                best = (value, r, b)
        value, r, b = best
        check(0 < value <= remaining and b <= phase_cap, 'greedy exact term')
        terms.append((r, b))
        remaining -= value
    check(sum((q**b) << r for r, b in terms) == q**exponent, 'full sparse equality')
    return terms


def expanded_record(B0, exponent, other, terminal, phase_cap, q=3):
    old = [q**exponent * B0] + other + [-terminal]
    oldH, oldW, oldPhi, oldg = norm(old, q)
    pairs = sparse_power(q, exponent, phase_cap)
    copies = [(q**b * B0) << r for r, b in pairs]
    new = copies + other + [-terminal]
    newg = math.gcd(*new)
    check(out(newg, q) == out(oldg, q), 'outside common divisor unchanged')
    common_out = out(oldg, q)
    source_out = out(B0, q) // common_out
    newH = max(map(abs, new)) // newg
    newW = oldW * source_out ** (len(pairs) - 1)
    # Every normalized outside factor is paid; the endpoint remains largest
    # because the original source has been split into positive summands.
    check(newH == oldH * (oldg // newg), 'only smooth common content removed')
    # Do not multiply thousands of equal huge factors one by one. The closed
    # formula above is checked coordinatewise against the known old product.
    check(
        all(out(x // newg, q) == source_out for x in copies),
        'all source copies charged',
    )
    check(
        all(out(x // newg, q) == out(x // oldg, q) for x in other + [-terminal]),
        'all old outside factors retained',
    )
    proper_zero = None
    if any(x < 0 for x in other):
        check(len(new) <= 22, 'finite control subsum check budget')
        proper_zero = sum(
            sum(x for i, x in enumerate(new) if mask >> i & 1) == 0
            for mask in range(1, (1 << len(new)) - 1)
        )
    # Full coefficient support intervals, not all-one intervals. Count their
    # largest overlap to make the failure of literal packing explicit.
    events = []
    for r, b in pairs:
        events.extend([(r, 1), (r + (q**b * B0).bit_length(), -1)])
    overlap = current = 0
    for _, sign in sorted(events):
        current += sign
        overlap = max(overlap, current)
    ordered = sorted(pairs)
    descents = sum(b > bb for (_, b), (_, bb) in zip(ordered, ordered[1:]))
    minimum_phase = min(b for r, b in pairs)
    source_gamma = valuation(sum(copies), q) - min(valuation(x, q) for x in copies)
    check(
        source_gamma == exponent - minimum_phase,
        'full source-copy ternary cancellation retained',
    )
    return dict(
        exponent=exponent,
        phase_cap=phase_cap,
        terms=len(pairs),
        terms_per_exponent=round(len(pairs) / exponent, 6),
        original_phi=round(oldPhi, 6),
        expanded_phi=round(math.log2(newH) - math.log2(newW), 6),
        phi_difference=round(
            math.log2(oldg // newg) - (len(pairs) - 1) * math.log2(source_out), 6
        ),
        loses_to_original=newH * oldW < oldH * newW,
        released_gcd2=valuation(oldg, 2) - valuation(newg, 2),
        released_gcdq=valuation(oldg, q) - valuation(newg, q),
        maximum_coefficient_support_overlap=overlap,
        phase_descents_after_sorting_shifts=descents,
        minimum_source_phase=minimum_phase,
        source_group_gamma=source_gamma,
        proper_zero_subsums=proper_zero,
        exponent_pairs=pairs,
    )


def source_expansions():
    records = []
    for name, n in [('crt', 1), ('crt', 2), ('deep', 1), ('deep', 2), ('deep', 19)]:
        B0, Bn, N, O, ts = prefix(fixture(name), n)
        l, K = max(c.runs(Bn - 1), key=lambda x: x[1] - x[0])
        D = (1 << l) - 1 - ((Bn - 1) % (1 << l))
        terminal = (Bn + D) << N
        cap = math.isqrt(O)
        rec = dict(
            name=name, n=n, **expanded_record(B0, O, ts + [D << N], terminal, cap)
        )
        check(
            rec['loses_to_original'],
            'every retained positive fixture expansion loses finite Phi',
        )
        print(
            json.dumps({k: v for k, v in rec.items() if k != 'exponent_pairs'}),
            flush=True,
        )
        records.append(rec)
    # Controls use exactly the banks and complete-prefix rows in the
    # all-shift test, independently regenerating the signed chart.
    import arithmetic as chart

    for q, sign, start, period in [(3, -1, 5, [1, 1, 0]), (5, 1, 1, [1, 1, 0, 0, 0])]:
        word = period * 4
        ys = chart.chart_chain(word, q, sign, (q - 2) * start + sign)
        rows = chart.stretch_ledger(
            ys, word, [i * len(period) for i in range(4)], q, sign
        )
        B0 = rows[0]['B']
        N = O = 0
        ts = []
        for row in rows:
            increase = row['o'] + row['d']
            ts = [t * q**increase for t in ts] + [(row['A'] * q ** row['d']) << N]
            N += row['k']
            O += increase
        Bn = q ** rows[-1]['d'] * rows[-1]['m']
        l, K = max(c.runs(Bn - 1), key=lambda x: x[1] - x[0])
        D = (1 << l) - 1 - ((Bn - 1) % (1 << l))
        rec = dict(
            q=q,
            sign=sign,
            seed=start,
            **expanded_record(B0, O, ts + [D << N], (Bn + D) << N, math.isqrt(O), q),
        )
        if sign < 0:
            check(
                rec['proper_zero_subsums'] > 0,
                'negative source splitting retains its degeneracy exception',
            )
        print(
            json.dumps({k: v for k, v in rec.items() if k != 'exponent_pairs'}),
            flush=True,
        )
        records.append(rec)
    # Term-count calibration does not vary or replace a bank: it only expands
    # the integer multiplier of that bank.
    counts = []
    for exponent in [64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384]:
        pairs = sparse_power(3, exponent, math.isqrt(exponent))
        counts.append(
            dict(exponent=exponent, phase_cap=math.isqrt(exponent), terms=len(pairs))
        )
    print(json.dumps(dict(calibration=counts)), flush=True)
    (HERE / 'sparse_transport.json').write_text(
        json.dumps(dict(records=records, calibration=counts), indent=2) + '\n'
    )


def overlap_check(left, right):
    A = left['toll']
    B = right['toll']
    d = left['d']
    G = left['G']
    k = left['k']
    o = right['o']
    gap = d + o
    check(A >= 1 << (G - 1), 'last even letter gives lower coefficient bound')
    a = valuation(A, 3)
    b = valuation(B, 3)
    if b < gap + a:
        return None
    X = 3**gap * A
    Y = B << k
    merged = X + Y
    price_num = out(merged)
    price_den = out(A) * out(B)
    # This is the coefficient price before any outside-gcd improvement.
    check(
        3 * price_num <= 5 * 3**b * price_den,
        'merge costs next smooth coefficient budget plus log2(5/3)',
    )
    if d >= 2:
        check(
            price_num <= 3**b * price_den, 'depth-two merge needs no additive constant'
        )
    return dict(
        d=d,
        G=G,
        next_o=o,
        phase_gap=gap,
        left_v3=a,
        right_v3=b,
        normalized_drop=gap + a - b,
        merge_price=round(math.log2(price_num) - math.log2(price_den), 6),
        allowed_price=round(b * math.log2(3), 6),
        merged_v3=valuation(merged, 3),
        merged_out_bits=price_num.bit_length(),
    )


def normalize_tolls(rows, q=3):
    """Merge adjacent nondecreasing q-phases, keeping complete block sums.

    All tolls must have one sign. The original source is not merged or
    restarted. A block keeps its entire list of original toll indices.
    """
    N = O = 0
    starts = []
    for row in rows:
        starts.append((N, O + row['o']))
        N += row['k']
        O += row['o'] + row['d']
    terms = [(q ** (O - a) * row['toll']) << n for (n, a), row in zip(starts, rows)]
    signs = {1 if t > 0 else -1 for t in terms}
    check(len(signs) == 1, 'one sign for complete toll blocks')
    stack = []
    merge_log = []
    for i, t in enumerate(terms):
        stack.append(dict(lo=i, hi=i + 1, total=t, phase=valuation(t, q)))
        while len(stack) >= 2 and stack[-2]['phase'] <= stack[-1]['phase']:
            right = stack.pop()
            left = stack.pop()
            total = left['total'] + right['total']
            merged = dict(
                lo=left['lo'], hi=right['hi'], total=total, phase=valuation(total, q)
            )
            # Every normalized block phase is at least its FIRST raw phase.
            first_raw = O - starts[merged['lo']][1]
            check(merged['phase'] >= first_raw, 'first raw phase invariant')
            merge_log.append(
                dict(
                    lo=merged['lo'],
                    hi=merged['hi'],
                    left_phase=left['phase'],
                    right_phase=right['phase'],
                    new_phase=merged['phase'],
                )
            )
            stack.append(merged)
    check(
        all(a['phase'] > b['phase'] for a, b in zip(stack, stack[1:])),
        'strict final phase order',
    )
    blocks = []
    for block in stack:
        i, j = block['lo'], block['hi']
        qphase = block['phase']
        r = starts[i][0]
        check(valuation(block['total'], 2) == r, 'unique first dyadic valuation')
        coefficient = abs(block['total']) // ((q**qphase) << r)
        check(math.gcd(coefficient, 2 * q) == 1, 'fully normalized coefficient')
        raw_product = math.prod(abs(row['toll']) for row in rows[i:j])
        for row in rows[i:j]:
            check(
                abs(row['toll']) >= 1 << (row['G'] - 1), 'every complete row ends even'
            )
        # For q=3, depths >=2 give rho=8/9; for q=5 depth>=1
        # gives rho=4/5. A singleton needs no minimum-depth hypothesis.
        min_depth = min((row['d'] for row in rows[i : j - 1]), default=None)
        certified = j - i == 1 or (min_depth >= 2 if q == 3 else min_depth >= 1)
        bound = 9 if q == 3 else 5
        if certified:
            check(
                coefficient <= bound * raw_product,
                'same-budget cumulative coefficient bound',
            )
            if j - i > 1:
                rho_num = 2 ** (min_depth + 1)
                rho_den = q**min_depth
                base = ((q**qphase) << r) * raw_product
                for h in range(i, j):
                    check(
                        abs(terms[h]) * rho_den ** (h - i) <= base * rho_num ** (h - i),
                        'termwise geometric coefficient certificate',
                    )
        blocks.append(
            dict(
                lo=i,
                hi=j,
                dyadic_start=r,
                phase=qphase,
                first_raw_phase=O - starts[i][1],
                coefficient_bits=coefficient.bit_length(),
                coefficient_hex=hex(coefficient),
                raw_product_bits=raw_product.bit_length(),
                log_price=round(
                    math.log2(coefficient)
                    - sum(math.log2(abs(row['toll'])) for row in rows[i:j]),
                    6,
                ),
                minimum_removed_depth=min_depth,
                bound_certified=certified,
            )
        )
    return (
        terms,
        [b['total'] for b in stack],
        dict(
            original_rows=len(rows),
            final_blocks=len(stack),
            merges=merge_log,
            blocks=blocks,
        ),
    )


def global_normalizations():
    records = []
    for name, n in [('crt', 2), ('deep', 19)]:
        rows = fixture(name)[:n]
        B0, Bn, N, O, old_terms = prefix(rows, n)
        ts, bs, rec = normalize_tolls(rows)
        check(ts == old_terms, 'normalization uses original fixed-bank terms')
        old = norm([3**O * B0] + ts + [-(Bn << N)])
        new = norm([3**O * B0] + bs + [-(Bn << N)])
        rec.update(name=name, n=n, old_phi=round(old[2], 6), new_phi=round(new[2], 6))
        records.append(rec)
    for D, s in [(6, 0), (6, 1), (6, 2), (9, 0)]:
        g = 2 * 3 ** (D + s - 1)
        d = (2 * g + D) // 3
        rows = [
            dict(toll=1, d=D, G=1, k=D + 1, o=0),
            dict(toll=(1 << g) - 1, d=d, G=g, k=g + d, o=0),
        ]
        _, _, rec = normalize_tolls(rows)
        rec.update(name='phase_inversion', D=D, s=s)
        records.append(rec)
    # A tie avalanche: the second merge has a merged right operand, so a
    # naive use of the adjacent lemma would double-charge its smooth content.
    # These are free complete-row data, NOT an asserted orbit or pd chain.
    for a in range(2, 14):
        rows = [
            dict(toll=1, d=2, G=1, k=3, o=0),
            dict(toll=1, d=2, G=1, k=3, o=0),
            dict(toll=3**a, d=2, G=1, k=3, o=0),
        ]
        _, _, rec = normalize_tolls(rows)
        rec.update(name='free_three_row', a=a)
        records.append(rec)
    # Exhaust every triple of positive odd raw coefficients through 81.
    # The hypotheses exercised are exactly the algebraic ones of the lemma;
    # these 68921 triples are not claimed to be shortcut-word carries.
    exhaustive = 0
    exhaustive_nontrivial = 0
    maximum_merges = 0
    for a in range(1, 82, 2):
        for b in range(1, 82, 2):
            for cc in range(1, 82, 2):
                rows = [dict(toll=t, d=2, G=1, k=3, o=0) for t in [a, b, cc]]
                _, _, rec = normalize_tolls(rows)
                exhaustive += 1
                exhaustive_nontrivial += bool(rec['merges'])
                maximum_merges = max(maximum_merges, len(rec['merges']))
    # Check all actual pd subwindows with d>=2 between their rows, without
    # relying on a fixed family or on all windows being in the H1 regime.
    tested = 0
    nontrivial = 0
    for seed in range(1, 501):
        xs = c.tolls.complete_orbit(seed)
        anchors = c.tolls.pd_anchors(xs)
        if len(anchors) < 3:
            continue
        rows = c.chain_rows(xs, anchors)
        for start in range(len(rows)):
            for stop in range(start + 2, min(start + 8, len(rows)) + 1):
                if any(r['d'] < 2 for r in rows[start : stop - 1]):
                    break
                _, _, rec = normalize_tolls(rows[start:stop])
                tested += 1
                nontrivial += bool(rec['merges'])
    # Both source charts: signed tolls share their sign, and multiplier five
    # keeps its compulsory mod-3 state congruence.
    import arithmetic as chart

    for q, sign, start, period in [(3, -1, 5, [1, 1, 0]), (5, 1, 1, [1, 1, 0, 0, 0])]:
        word = period * 4
        ys = chart.chart_chain(word, q, sign, (q - 2) * start + sign)
        if q == 5:
            check(all(y % 3 == 1 for y in ys), 'five source-chart congruence')
        rr = chart.stretch_ledger(
            ys, word, [i * len(period) for i in range(4)], q, sign
        )
        rows = [
            dict(toll=r['A'], d=r['d'], G=r['k'] - r['d'], k=r['k'], o=r['o'])
            for r in rr
        ]
        _, _, rec = normalize_tolls(rows, q)
        rec.update(name='control', q=q, sign=sign, start=start)
        records.append(rec)
    from fractions import Fraction as F

    banks = [
        (F(1, 8), F(1, 8)),
        (F(27, 32), F(35, 32)),
        (F(81, 256), F(201, 256)),
        (F(243, 4096), F(2395, 4096)),
    ]
    weights = [629, -963, 295, 195]
    scales = [9, 1, 1, 1]
    U = sum(w * s * u for w, s, (u, v) in zip(weights, scales, banks))
    V = sum(w * s * v for w, s, (u, v) in zip(weights, scales, banks))
    check(
        (U, V) == (F(9, 4096), F(-63, 4096)) and U * 7 + V == 0,
        'seed seven unchanged affine exception',
    )
    check(
        exhaustive == 68921 and exhaustive_nontrivial == 12711 and maximum_merges == 2,
        'entire declared free-triple normalization domain',
    )
    check(tested == 2711 and nontrivial == 0, 'entire declared actual-window domain')
    exhaustive_result = dict(
        triples=exhaustive, nontrivial=exhaustive_nontrivial, max_merges=maximum_merges
    )
    print(
        json.dumps(
            dict(
                actual_windows=tested,
                actual_nontrivial=nontrivial,
                exhaustive=exhaustive_result,
                records=[
                    {k: v for k, v in r.items() if k not in ('blocks', 'merges')}
                    for r in records
                ],
            )
        ),
        flush=True,
    )
    (HERE / 'global_normalization.json').write_text(
        json.dumps(
            dict(
                actual_windows=tested,
                actual_nontrivial=nontrivial,
                exhaustive=exhaustive_result,
                seed_seven_delta=[str(U), str(V)],
                records=records,
            ),
            indent=2,
        )
        + '\n'
    )


def overlaps():
    actual = []
    checked = 0
    for seed in list(range(1, 2001)) + [6171, 837799, 63728127]:
        xs = c.tolls.complete_orbit(seed)
        anchors = c.tolls.pd_anchors(xs)
        if len(anchors) < 3:
            continue
        rows = c.chain_rows(xs, anchors)
        for left, right in zip(rows, rows[1:]):
            if any(3 * r['d'] - 2 * r['G'] <= 0 for r in (left, right)):
                continue
            checked += 1
            rec = overlap_check(left, right)
            if rec:
                actual.append(dict(seed=seed, **rec))
    family = []
    for D, s in [(6, 0), (6, 1), (6, 2), (9, 0)]:
        g = 2 * 3 ** (D + s - 1)
        d = (2 * g + D) // 3
        left = dict(toll=1, d=D, G=1, k=D + 1, o=0)
        right = dict(toll=(1 << g) - 1, d=d, G=g, k=g + d, o=0)
        family.append(dict(D=D, s=s, **overlap_check(left, right)))
    check(
        checked == 10167 and len(actual) == 786,
        'complete declared local-overlap domain',
    )
    print(
        json.dumps(
            dict(
                adjacent_rows=checked,
                paid_overlap_cases=len(actual),
                max_price=max((r['merge_price'] for r in actual), default=None),
                family=family,
            )
        ),
        flush=True,
    )
    (HERE / 'overlaps.json').write_text(
        json.dumps(dict(adjacent_rows=checked, actual=actual, family=family), indent=2)
        + '\n'
    )


def gamma_record(M, rows, groups):
    """Joint-clock Gamma on the ORIGINAL anchor-bank identity, all prices paid."""
    Ds = [r['depth'] + r['o'] for r in rows]
    D = sum(Ds)
    K = sum(r['k'] for r in rows)
    alphas = [sum(Ds[i + 1 :]) for i in range(len(rows))]
    betas = [sum(r['k'] for r in rows[:i]) for i in range(len(rows))]
    terms = [3**D * M] + [
        (3**a * r['toll']) << b for a, b, r in zip(alphas, betas, rows)
    ]
    endpoint = sum(terms)
    check(
        endpoint % (1 << K) == 0 and (endpoint >> K) & 1,
        'same fixed original anchor-bank endpoint',
    )
    check(
        sorted(h for group in groups for h in group) == list(range(len(terms))),
        'full positive partition',
    )
    ys = [sum(terms[h] for h in group) for group in groups]
    common = math.gcd(*ys)
    q2 = valuation(common, 2)
    gout = out(common)
    bank = next(group for group in groups if 0 in group)
    banklast = max(bank) - 1
    Gamma = 0
    U = []
    first_product = 1
    details = []
    for group, y in zip(groups, ys):
        last = max(group) - 1
        if group == [0]:
            contribution = 0
        else:
            contribution = valuation(y, 3) - alphas[last]
            Gamma += contribution
            if 0 not in group:
                first = min(group) - 1
                first_product *= rows[first]['toll']
                if first > banklast:
                    U.append(first)
        details.append(
            dict(
                indices=group,
                v2=valuation(y, 2),
                v3=valuation(y, 3),
                outside_bits=out(y).bit_length(),
                Gamma=contribution,
            )
        )
    raw2 = (1 << q2) * math.prod(out(y) for y in ys)
    lower = out(M) * 3 ** (D - sum(Ds[i] for i in U)) * first_product
    check(raw2 * 3**Gamma >= lower, 'declared-partition raw inequality with Gamma')
    primitive2 = (1 << q2) * math.prod(out(y // common) for y in ys)
    check(primitive2 * gout ** len(groups) == raw2, 'full outside common divisor price')
    us = [(y // common) // out(y // common) for y in ys]
    cs = [out(y // common) for y in ys]
    if (
        groups == [[0], list(range(1, len(terms)))]
        and valuation(rows[-1]['toll'], 3) < Ds[-1]
    ):
        bound_num = 3 ** (Ds[0] + valuation(M, 3)) * out(M)
        bound_den = rows[0]['toll']
        check(
            max(cs) * max(bound_num, bound_den) >= max(us) * bound_den,
            'exact multiplicative fixed-cut height bound',
        )
    return dict(
        K=K,
        D=D,
        source_bits=M.bit_length(),
        source_out_log=round(math.log2(out(M)), 6),
        Gamma=Gamma,
        sum_toll_v3=sum(valuation(r['toll'], 3) for r in rows),
        common_v2=q2,
        surviving_clock=K - q2,
        raw_price=round(math.log2(raw2), 6),
        primitive_price=round(math.log2(primitive2), 6),
        point_height=round(math.log2(max(us)), 6),
        coefficient_height=round(math.log2(max(cs)), 6),
        uncovered=U,
        groups=details,
    )


def shared_interface():
    records = []
    # The seed-45 family is regenerated as an actual seven-letter orbit.
    for t in [2, 4, 6, 20, 100]:
        M = 8 * 3 ** (t - 1) - 1
        x = (M << 1) - 1
        xs = [x]
        for bit in [1, 0, 0, 1, 0, 1, 0]:
            check(x & 1 == bit, 'entire seed-45 family parity prefix')
            x = (3 * x + 1) // 2 if bit else x // 2
            xs.append(x)
        rows = c.chain_rows(xs, [0, 3, 5])
        ts, bs, normalization = normalize_tolls(rows)
        check(
            len(bs) == 2 and not normalization['merges'],
            'toll order does not remove bank cancellation',
        )
        rec = gamma_record(M, rows, [[0, 1], [2]])
        check(
            rec['Gamma'] == t
            and rec['surviving_clock'] == 2
            and rec['coefficient_height'] == 0,
            'full source Gamma and surviving clock of counterfamily',
        )
        rec.update(name='seed45_family', t=t, seed_hex=hex((M << 1) - 1))
        records.append(rec)
    # Same-bank dictionary between the exit chart and the anchor chart.
    for name in ['crt', 'deep']:
        rows = fixture(name)
        n = len(rows)
        B0, Bn, N, O, ts = prefix(rows, n)
        d0 = rows[0]['depth']
        dj = rows[-1]['d']
        M = B0 // 3**d0
        Ds = [r['depth'] + r['o'] for r in rows]
        check(
            O + d0 == sum(Ds) + dj,
            'chart source exponents differ by common terminal depth only',
        )
        _, bs, normalized = normalize_tolls(rows)
        groups = [[0]] + [
            list(range(b['lo'] + 1, b['hi'] + 1)) for b in normalized['blocks']
        ]
        rec = gamma_record(M, rows, groups)
        rec.update(name=name, normalization_blocks=len(bs))
        # Every good terminal is a unique low phase among ALL preceding
        # original terms, including the source. It is a final singleton.
        good = []
        for j, row in enumerate(rows):
            E = row['G'] - row['o']
            d = row['depth']
            nu = valuation(row['toll'], 3)
            check(
                row['toll'] < 3 ** row['o'] * (1 << E),
                'complete even-count upper toll bound',
            )
            if 20 * E < 19 * d:
                check(
                    5 * (d + row['o'] - nu) > 2 * d, 'good-terminal strict phase margin'
                )
                _, _, pr = normalize_tolls(rows[: j + 1])
                check(
                    pr['blocks'][-1]['lo'] == j and pr['blocks'][-1]['hi'] == j + 1,
                    'good original terminal stays singleton',
                )
                good.append(j)
        rec['good_terminal_indices'] = good
        # For singleton original bank and all carries together, the clock
        # survives, but the fixed-cut coefficient lower bound is paid.
        if n - 1 in good:
            fixed = gamma_record(M, rows, [[0], list(range(1, n + 1))])
            rec['fixed_cut'] = fixed
            bank_last = gamma_record(M, rows, [[0, n]] + [[i] for i in range(1, n)])
            rec['bank_plus_last'] = bank_last
        records.append(rec)
    # Independently test the rederived paid potential on actual complete pd
    # links, checking the minimum chart value throughout each eligible gap.
    eligible = high = 0
    for seed in [7, 27, 6171, 837799, 63728127]:
        xs = c.tolls.complete_orbit(seed)
        anchors = c.tolls.pd_anchors(xs)
        if len(anchors) < 2:
            continue
        rows = c.chain_rows(xs, anchors)
        for row in rows:
            d = row['depth']
            dn = row['d']
            G = row['G']
            E = G - row['o']
            if 3 * dn <= 2 * G:
                continue
            if min(xs[t] + 1 for t in range(row['anchor'], row['c'] + 1)) < 512:
                continue
            eligible += 1
            if 20 * E >= 19 * d:
                high += 1
                M = row['B'] // 3**d
                check(
                    (row['m'] ** 600) << (55 * dn) <= (M**600) << (48 * d),
                    'integer paid-potential decrement',
                )
    check((eligible, high) == (150, 60), 'declared complete paid-potential test domain')
    result = dict(records=records, potential=dict(eligible=eligible, high_even=high))
    print(json.dumps(result), flush=True)
    (HERE / 'shared_interface.json').write_text(json.dumps(result, indent=2) + '\n')
