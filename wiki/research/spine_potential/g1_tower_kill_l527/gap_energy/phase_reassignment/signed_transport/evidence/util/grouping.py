"""Exact finite grouping and signed-reassignment probes.

No infinite-orbit claim. LLL is discovery only; every returned vector is
replayed by integer arithmetic. Outputs are disposable, never prerequisites.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import itertools
import json
import math
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parents[1] / 'output'
EVID = Path(__file__).resolve().parents[3] / 'evidence'
sys.path.insert(0, str(EVID))
from arithmetic import check, fixture, prefix, norm, out, valuation, c
from operations import normalize_tolls


def smooth_greedy(value, q, cap):
    powers = [q**b for b in range(cap + 1)]
    terms = []
    rem = value
    while rem:
        best = (0, 0, 0)
        for b, power in enumerate(powers):
            if power > rem:
                break
            r = rem.bit_length() - power.bit_length()
            if power << r > rem:
                r -= 1
            term = power << r
            if term > best[0]:
                best = (term, r, b)
        term, r, b = best
        check(0 < term <= rem, 'greedy positive integer decrement')
        terms.append((r, b))
        rem -= term
    check(sum((q**b) << r for r, b in terms) == value, 'whole smooth expansion')
    return terms


def write(name, records):
    (HERE / f'grouping_{name}.json').write_text(json.dumps(records, indent=2) + '\n')
    print(json.dumps(records), flush=True)


def row_vector(name, n=None):
    rows = fixture(name)
    if n is not None:
        rows = rows[:n]
    B0, Bn, N, O, ts = prefix(rows, len(rows))
    source = 3**O * B0
    _, bs, rec = normalize_tolls(rows)
    check(bs == ts, 'declared deep/CRT fixtures already normalized')
    xs = [source] + ts
    z = Bn << N
    check(
        all(valuation(a, 3) > valuation(b, 3) for a, b in zip(xs, xs[1:])),
        'full strict phase order',
    )
    return rows, xs, z, N


def ratio(xs, q=3):
    H, W, _, g = norm(xs, q)
    return F(H, W)


def log_ratio(value):
    return math.log2(value.numerator) - math.log2(value.denominator)


def group_formula(xs, cs, q=3):
    terms = [x * a for x, a in zip(xs, cs) if a]
    y = sum(terms)
    check(y != 0 and terms, 'nonzero signed subgroup')
    h = math.gcd(*terms)
    v2min = min(valuation(x, 2) for x in terms)
    vqmin = min(valuation(x, q) for x in terms)
    M = max(map(abs, terms))
    gain = F(max(M, abs(y)), abs(y))
    excess2 = valuation(y, 2) - v2min
    excessq = valuation(y, q) - vqmin
    expected = (
        gain
        * (2**excess2)
        * (q**excessq)
        * F(out(h, q) ** len(terms), math.prod(out(x, q) for x in terms))
    )
    check(expected == ratio(terms + [-y], q), 'general subgroup Phi formula')
    return dict(
        lambda_bits=math.log2(M) - math.log2(abs(y)),
        excess2=excess2,
        excessq=excessq,
        outside_cost=sum(math.log2(out(x, q)) for x in terms),
        phi=log_ratio(expected),
    )


def positive_partition(xs, groups, N):
    z = sum(xs)
    ys = [sum(xs[i] for i in group) for group in groups]
    check(all(y > 0 for y in ys), 'positive partition')
    source_group = next(group for group in groups if 0 in group)
    J = next(i for i in range(1, len(xs)) if i not in source_group)
    bJ = valuation(xs[J], 2)
    R = len(groups)
    g0 = math.gcd(*xs)
    gr = math.gcd(*ys)
    D = [out(y) for y in ys]
    C = [out(x) for x in xs]
    exact = F(2 ** (N - bJ) * out(gr) ** R, math.prod(D))
    check(exact == ratio(ys + [-z]), 'partition exact Phi')
    factor = F((2**bJ) * math.prod(D) * out(g0) ** len(xs), math.prod(C) * out(gr) ** R)
    check(ratio(xs + [-z]) == exact * factor, 'full chain rule including both gcds')
    gaps = sorted(
        [valuation(xs[i + 1], 2) - valuation(xs[i], 2) for i in range(J, len(xs) - 1)],
        reverse=True,
    )
    maxgap = sum(gaps[: max(0, R - 2)])
    last = valuation(xs[-1], 2)
    check(exact <= (2 ** (N - last + maxgap)) * out(gr) ** R, 'sharpened R-2-gap bound')
    return dict(
        phi=log_ratio(exact),
        common_out_bits=math.log2(out(gr)),
        clock_lost=bJ,
        excess=[
            math.log2(d) - sum(math.log2(C[i]) for i in group)
            for d, group in zip(D, groups)
        ],
        full_phi=log_ratio(ratio(xs + [-z])),
        chain_gap_bits=log_ratio(factor),
        last_gap=N - last,
    )


def audit():
    # Actual globally pd counterexample to the unqualified no-lowering claim.
    orbit = c.tolls.complete_orbit(25)
    anchors = c.tolls.pd_anchors(orbit)
    rows = c.chain_rows(orbit, anchors)[:1]
    B0, Bn, N, O, ts = prefix(rows, 1)
    check((B0, Bn, N, O, ts) == (39, 45, 3, 2, [9]), 'seed 25 exact complete row')
    check((3**O * B0 + 1) % 8 == 0, 'terminal phase two lowers to zero modulo eight')
    exceptions = []
    for p in range(1, 80):
        for G in range(1, 8):
            for b in range(p):
                if (3**p - 3**b) % (1 << (p + G)) == 0:
                    exceptions.append([p, G, b])
    check(exceptions == [[2, 1, 0]], 'full finite no-lowering exception scan')
    # Endpoint cancellation has no additional outside-gcd factor.
    ex = [15, 5, -20]
    g = math.gcd(*ex)
    actual = ratio(ex)
    corrected = F(
        2 ** (valuation(20, 2) - valuation(g, 2))
        * 3 ** (valuation(20, 3) - valuation(g, 3)),
        math.prod(out(x // g) for x in ex[:-1]),
    )
    check(
        actual == corrected == 4, 'endpoint cancellation with no extra outside factor'
    )
    # Actual ordered pd prefix whose grouping creates a new outside gcd.
    orbit33 = c.tolls.complete_orbit(33)
    rows33 = c.chain_rows(orbit33, c.tolls.pd_anchors(orbit33))[:4]
    B33, end33, N33, O33, t33 = prefix(rows33, 4)
    x33 = [3**O33 * B33] + t33
    check(x33 == [37179, 729, 972, 2592, 1536] and N33 == 11, 'seed 33 ordered row')
    gcd_example = positive_partition(x33, [[0, 3, 4], [1, 2]], N33)
    check(
        out(math.gcd(*x33)) == 1 and out(math.gcd(41307, 1701)) == 7,
        'grouping really changes the outside gcd',
    )
    # Same-norm signed formula, including smooth coefficients and ties.
    samples = [
        ([9, 2], [1, 1]),
        ([9, 2], [1, -1]),
        ([27, 9], [1, 1]),
        ([27, 9], [1, -1]),
        ([27, 9], [1, 6]),
        ([9, 3], [2, -1]),
    ]
    formula = [dict(xs=xs, cs=cs, **group_formula(xs, cs)) for xs, cs in samples]
    check(formula[0]['lambda_bits'] < 0, 'lambda needs its positive part')
    check(formula[2]['excess2'] > 0, 'source/toll dyadic tie matters')
    check(formula[4]['excessq'] > 0, 'smooth coefficients can create ternary collision')
    count = 0
    for terms in itertools.product(range(1, 12), repeat=3):
        for cs in itertools.product([-3, -2, -1, 0, 1, 2, 3], repeat=3):
            if (
                sum(x * a for x, a in zip(terms, cs)) == 0
                or sum(a != 0 for a in cs) < 2
            ):
                continue
            group_formula(terms, cs)
            count += 1
    write(
        'audit',
        dict(
            phase_lowering_exceptions=exceptions,
            seed25=dict(source=B0, endpoint=Bn, N=N, O=O, lowered_endpoint=44),
            endpoint_ratio=str(actual),
            gcd_chain_example=gcd_example,
            signed_examples=formula,
            signed_formula_checks=count,
        ),
    )


def two_scale():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        m = len(xs) - 1
        partitions = []
        partitions += [
            [[0], list(range(1, m + 1))],
            [[0, m]] + [[i] for i in range(1, m)],
        ]
        partitions += [[list(range(k)), list(range(k, m + 1))] for k in range(1, m + 1)]
        partitions += [
            [[i for i in range(m + 1) if i % r == h] for h in range(r)]
            for r in range(2, min(m + 1, 5))
        ]
        seen = set()
        for groups in partitions:
            key = tuple(tuple(g) for g in groups)
            if key in seen:
                continue
            seen.add(key)
            rec = positive_partition(xs, groups, N)
            sub = []
            for group in groups:
                if len(group) > 1:
                    sub.append(
                        dict(
                            indices=group,
                            **group_formula([xs[i] for i in group], [1] * len(group)),
                        )
                    )
            records.append(dict(name=name, groups=groups, **rec, subgroups=sub))
    write('two_scale', records)


def lattice():
    from flint import fmpz_mat

    records = []
    for name, n in [('crt', 2), ('deep', 19)]:
        rows, xs, z, N = row_vector(name, n)
        # A coefficient-box separation certificate, using the *whole* vector.
        B = 1 << (64 if name == 'crt' else 256)
        worst = F(0)
        for i in range(len(xs) - 1):
            check(xs[i] > xs[i + 1], 'declared vector strictly decreases in magnitude')
            rho = F(B * sum(xs[i + 1 :]), xs[i])
            worst = max(worst, rho)
        check(
            worst < 1, 'uniform small-box sign determined by first nonzero coefficient'
        )
        # For every integral vector with max |c|<=B, nonzero: |sum c*x|>=M*(1-worst).
        # Strong dyadic enclosure so the reported smallness is certified, not rounded.
        k = 1
        while worst * (1 << (k + 1)) < 1:
            k += 1
        outputs = []
        for include_source in [False, True]:
            vv = xs if include_source else xs[1:]
            div = math.gcd(*vv)
            vv = [v // div for v in vv]
            L = max(v.bit_length() for v in vv)
            for precision in [64, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768]:
                S = 1 << max(0, L - precision)
                mat = fmpz_mat(
                    [
                        [S * int(i == j) for j in range(len(vv))] + [v]
                        for i, v in enumerate(vv)
                    ]
                )
                begin = time.monotonic()
                red = mat.lll()
                candidates = []
                zeros = 0
                for row in red.tolist():
                    check(
                        all(int(a) % S == 0 for a in row[:-1]),
                        'LLL keeps coefficient scale',
                    )
                    cs = [int(a) // S for a in row[:-1]]
                    residual = sum(a * v for a, v in zip(cs, vv))
                    check(residual == int(row[-1]), 'exact LLL vector replay')
                    if not residual:
                        zeros += 1
                        continue
                    if sum(a != 0 for a in cs) < 2:
                        continue
                    fullcs = cs if include_source else [0] + cs
                    y = sum(a * x for a, x in zip(fullcs, xs))
                    if y == z:
                        continue
                    subgroup = group_formula(xs, fullcs)
                    H, W, phi, g = norm([y, z - y, -z])
                    check(
                        F(H, W) < ratio(xs + [-z]),
                        'every declared nontrivial LLL compression loses the full fixture norm',
                    )
                    candidates.append(
                        dict(
                            coefficients_hex=[hex(a) for a in fullcs],
                            lambda_bits=subgroup['lambda_bits'],
                            max_coefficient_bits=max(
                                abs(a).bit_length() for a in fullcs
                            ),
                            coefficient_out_bits=sum(
                                math.log2(out(a)) for a in fullcs if a
                            ),
                            excess2=subgroup['excess2'],
                            excess3=subgroup['excessq'],
                            sub_phi=subgroup['phi'],
                            compressed_phi=phi,
                            common_out_bits=math.log2(out(g)),
                            same_norm_gain=phi - log_ratio(ratio(xs + [-z])),
                        )
                    )
                outputs.append(
                    dict(
                        include_source=include_source,
                        precision=precision,
                        zero_rows=zeros,
                        seconds=round(time.monotonic() - begin, 3),
                        candidates=candidates,
                    )
                )
                print(
                    json.dumps(
                        dict(
                            name=name,
                            source=include_source,
                            precision=precision,
                            zero_rows=zeros,
                            candidates=len(candidates),
                            best_lambda=max(
                                (r['lambda_bits'] for r in candidates), default=None
                            ),
                        )
                    ),
                    flush=True,
                )
        records.append(
            dict(
                name=name,
                N=N,
                box_exponent=64 if name == 'crt' else 256,
                tail_fraction_hex=[hex(worst.numerator), hex(worst.denominator)],
                tail_fraction_less_than_two_to_minus=k,
                search=outputs,
            )
        )
    (HERE / 'grouping_lattice.json').write_text(json.dumps(records, indent=2) + '\n')


def single_toll():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        oldH, oldW, oldphi, oldg = norm(xs + [-z])
        for i in sorted({1, len(xs) // 2, len(xs) - 1}):
            b, p = valuation(xs[i], 2), valuation(xs[i], 3)
            C = out(xs[i])
            best = None
            for h in range(1, p + 1):
                power = 3**h
                ell = power.bit_length() - 1
                for s in sorted({0, ell, ell + 1}):
                    moved = (3 ** (p - h) * C) << (b + s)
                    correction = xs[i] - moved
                    if not correction:
                        continue
                    ng = math.gcd(oldg, moved)
                    H = max(z, moved, abs(correction)) // ng
                    W = oldW * (C // out(oldg)) * out(power - (1 << s))
                    val = F(H, W)
                    if best is None or val > best[0]:
                        best = (val, h, s, moved, correction, ng, H, W)
            val, h, s, moved, correction, ng, H, W = best
            ys = xs[:i] + [moved, correction] + xs[i + 1 :] + [-z]
            direct = norm(ys)
            check(
                (H, W, ng) == (direct[0], direct[1], direct[3]),
                'one-toll exact Phi price',
            )
            records.append(
                dict(
                    name=name,
                    index=i,
                    N=N,
                    old_phi=oldphi,
                    new_phi=log_ratio(val),
                    gain=log_ratio(val) - oldphi,
                    phase_drop=h,
                    new_shift=s,
                    old_phase=p,
                    new_phase=p - h,
                    correction_sign=1 if correction > 0 else -1,
                    old_g3=valuation(oldg, 3),
                    new_g3=valuation(ng, 3),
                    coefficient_bits=C.bit_length(),
                )
            )
    write('single_toll', records)


def folding():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        old = ratio(xs + [-z])
        pmax = max(valuation(x, 3) for x in xs)
        caps = sorted(
            {
                1,
                2,
                3,
                4,
                8,
                16,
                32,
                64,
                128,
                256,
                512,
                513,
                514,
                515,
                1024,
                pmax // 2,
                pmax - 1,
            }
        )
        for L in caps:
            if L <= 0 or L > pmax:
                continue
            floor = (3**L).bit_length() - 1
            shifts = sorted({0, 1, L, L + 1, floor, floor + 1})
            for s in shifts:
                data = []
                targets = []
                for x in xs:
                    b, p = valuation(x, 2), valuation(x, 3)
                    count, r = divmod(p, L)
                    nb = b + s * count
                    y = (3**r * out(x)) << nb
                    targets.append(y)
                    data.append((nb, r, out(x)))
                residual = z - sum(targets)
                if not residual:
                    continue
                # Complete residual retains the common polynomial divisor.
                divisor = 3**L - (1 << s)
                check(
                    residual % divisor == 0,
                    'whole phase folding correction divisible by its defining binomial',
                )
                for kind in ['separate', 'equal_monomials', 'equal_phases']:
                    if kind == 'separate':
                        new = targets
                    else:
                        grouped = {}
                        for (b, p, C), value in zip(data, targets):
                            key = (b, p) if kind == 'equal_monomials' else p
                            grouped[key] = grouped.get(key, 0) + value
                        new = list(grouped.values())
                    ys = new + [residual, -z]
                    H, W, phi, g = norm(ys)
                    check(
                        F(H, W) < old,
                        'every declared phase-folding operation loses the full fixture norm',
                    )
                    records.append(
                        dict(
                            name=name,
                            L=L,
                            s=s,
                            kind=kind,
                            terms=len(new) + 1,
                            clock=N,
                            residual_sign=1 if residual > 0 else -1,
                            clock_lost=valuation(g, 2),
                            common_q=valuation(g, 3),
                            phi=phi,
                            gain=phi - log_ratio(old),
                            residual_out_bits=math.log2(out(residual)),
                            ratio_hex=[hex(H), hex(W)],
                        )
                    )
    (HERE / 'grouping_folding.json').write_text(json.dumps(records, indent=2) + '\n')
    for name in ['deep', 'crt']:
        for kind in ['separate', 'equal_monomials', 'equal_phases']:
            rr = [r for r in records if r['name'] == name and r['kind'] == kind]
            best = max(
                rr,
                key=lambda r: F(int(r['ratio_hex'][0], 16), int(r['ratio_hex'][1], 16)),
            )
            print(
                json.dumps({k: v for k, v in best.items() if k != 'ratio_hex'}),
                flush=True,
            )


def growing_counter():
    records = []
    for n in [16, 64, 256, 1024, 4096, 16384]:
        carry = (1 << (2 * n)) - 3**n
        pairs = smooth_greedy(carry, 3, math.isqrt(2 * n))
        terms = [(3**b) << r for r, b in pairs]
        check(all(out(t) == 1 for t in terms), 'all copied carry coefficients smooth')
        # Actual source is the fixed exit bank B0=3 of the seed-one cycle.
        vector = [3 ** (n + 1)] + [3 * t for t in terms] + [-(3 << (2 * n))]
        H, W, phi, g = norm(vector)
        check(
            H == (1 << (2 * n)) and W == 1 and g == 3,
            'exact Phi=2n in a fixed-source actual-prefix re-expression',
        )
        source_pairs = smooth_greedy(3**n, 3, math.isqrt(2 * n))
        all_low = (
            [3 * ((3**b) << r) for r, b in source_pairs]
            + [3 * t for t in terms]
            + [-(3 << (2 * n))]
        )
        HH, WW, _, gg = norm(all_low)
        check(
            (HH, WW, gg) == (H, W, g),
            'entire source and carry can have low phases without losing Phi',
        )
        ordered = sorted(terms, key=lambda t: valuation(t, 2))
        distinct2 = len({valuation(t, 2) for t in terms}) == len(terms)
        ordered3 = all(
            valuation(a, 3) > valuation(b, 3) for a, b in zip(ordered, ordered[1:])
        )
        records.append(
            dict(
                n=n,
                N=2 * n,
                terms=len(terms) + 1,
                phi=2 * n,
                terms_over_N=(len(terms) + 1) / (2 * n),
                all_low_phase_terms=len(terms) + len(source_pairs),
                source_expansion=source_pairs,
                cap=math.isqrt(2 * n),
                distinct_dyadic_starts=distinct2,
                strict_phase_order=ordered3,
                expansion=pairs,
            )
        )
        print(
            json.dumps(
                {
                    k: v
                    for k, v in records[-1].items()
                    if k not in ['expansion', 'source_expansion']
                }
            ),
            flush=True,
        )
    (HERE / 'grouping_growing_counter.json').write_text(
        json.dumps(records, indent=2) + '\n'
    )


def controls():
    from arithmetic import chart_chain, stretch_ledger

    records = []
    for q, sign, seed, period in [(3, -1, 5, [1, 1, 0]), (5, 1, 1, [1, 1, 0, 0, 0])]:
        word = period * 4
        yy = chart_chain(word, q, sign, (q - 2) * seed + sign)
        if q == 5:
            check(all(y % 3 == 1 for y in yy), 'five chart lattice')
        rows = stretch_ledger(yy, word, [i * len(period) for i in range(4)], q, sign)
        B0, Bn, N, O, ts = prefix(rows, len(rows), q)
        xs = [q**O * B0] + ts
        checks = []
        for cs in [
            [1] * len(xs),
            [-1] + [1] * (len(xs) - 1),
            [q] + [-2] * (len(xs) - 1),
        ]:
            if sum(x * a for x, a in zip(xs, cs)):
                checks.append(group_formula(xs, cs, q))
        transforms = []
        z = Bn << N
        old = ratio(xs + [-z], q)
        for L in [1, 2, 3]:
            for s in sorted({0, (q**L).bit_length() - 1, (q**L).bit_length()}):
                targets = []
                for x in xs:
                    v2, vq = valuation(x, 2), valuation(x, q)
                    count, r = divmod(vq, L)
                    targets.append(
                        ((q**r * out(x, q)) << (v2 + s * count)) * (1 if x > 0 else -1)
                    )
                residual = z - sum(targets)
                if not residual or any(t == 0 for t in targets):
                    continue
                check(
                    residual % (q**L - (1 << s)) == 0,
                    'same phase-folding divisor in each control chart',
                )
                vec = targets + [residual, -z]
                proper = sum(
                    sum(x for i, x in enumerate(vec) if mask >> i & 1) == 0
                    for mask in range(1, (1 << len(vec)) - 1)
                )
                new = ratio(vec, q)
                transforms.append(
                    dict(
                        L=L,
                        s=s,
                        proper_zero_subsums=proper,
                        phi=log_ratio(new),
                        gain=log_ratio(new) - log_ratio(old),
                    )
                )
        records.append(
            dict(
                q=q,
                sign=sign,
                seed=seed,
                N=N,
                O=O,
                source=B0,
                endpoint=Bn,
                subgroup_checks=checks,
                folding=transforms,
            )
        )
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
        (U, V) == (F(9, 4096), F(-63, 4096)) and U * 7 + V == 0, 'Delta(u)=9(u-7)/4096'
    )
    write('controls', dict(records=records, delta=[str(U), str(V)]))


def pair_rephase():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        oldH, oldW, oldPhi, oldg = norm(xs + [-z])
        chosen = [(1, 2), (len(xs) - 2, len(xs) - 1)] if len(xs) > 3 else [(1, 2)]
        for i, j in chosen:
            bi, pi = valuation(xs[i], 2), valuation(xs[i], 3)
            bj, pj = valuation(xs[j], 2), valuation(xs[j], 3)
            Ci, Cj = out(xs[i]), out(xs[j])
            hset = lambda p: sorted(
                {
                    h
                    for h in [1, 2, 3, 4, 8, 16, 32, 64, 128, 256, 512, p - 1, p]
                    if 0 < h <= p
                }
            )
            best = None
            tested = 0
            zero = 0
            for h in hset(pi):
                s0 = (3**h).bit_length() - 1
                for s in sorted({0, s0, s0 + 1}):
                    a = (3 ** (pi - h) * Ci) << (bi + s)
                    residue = xs[i] - a
                    for k in hset(pj):
                        base = (3 ** (pj - k) * Cj) << bj
                        t0 = (3**k).bit_length() - 1
                        # Choose the second move also near the opposite first residual.
                        target = max(1, xs[j] + residue)
                        near = target.bit_length() - base.bit_length()
                        choices = {0, t0, t0 + 1, near - 1, near, near + 1, near + 2}
                        for t in sorted(x for x in choices if x >= 0):
                            b = base << t
                            R = residue + xs[j] - b
                            tested += 1
                            new = xs.copy()
                            new[i] = a
                            new[j] = b
                            if R:
                                new.append(R)
                            else:
                                zero += 1
                            H, W, Phi, g = norm(new + [-z])
                            check(
                                H * oldW < oldH * W,
                                'every declared two-toll pooled correction loses the full fixture norm',
                            )
                            val = F(H, W)
                            if best is None or val > best[0]:
                                best = (
                                    val,
                                    dict(
                                        h=h,
                                        s=s,
                                        k=k,
                                        t=t,
                                        residual_sign=(R > 0) - (R < 0),
                                        residual_out_bits=math.log2(out(R))
                                        if R
                                        else None,
                                        old_g3=valuation(oldg, 3),
                                        new_g3=valuation(g, 3),
                                        common_out_bits=math.log2(out(g)),
                                        new_phi=Phi,
                                        gain=Phi - oldPhi,
                                        moved_hex=[hex(a), hex(b)],
                                        residual_hex=hex(R),
                                    ),
                                )
            records.append(
                dict(
                    name=name,
                    indices=[i, j],
                    tested=tested,
                    zero_residual=zero,
                    old_phi=oldPhi,
                    **best[1],
                )
            )
    (HERE / 'grouping_pair_rephase.json').write_text(
        json.dumps(records, indent=2) + '\n'
    )
    print(
        json.dumps(
            [
                {k: v for k, v in r.items() if k not in ['moved_hex', 'residual_hex']}
                for r in records
            ]
        ),
        flush=True,
    )


def gcd_fixtures():
    from flint import fmpz

    records = []
    for name in ['crt', 'deep']:
        rows, xs, z, N = row_vector(name)
        modulus = fmpz(out(z))
        res = [fmpz(x) % modulus for x in xs]
        m = len(xs) - 1
        total = res[0]
        previous = 0
        best = fmpz(0)
        bestgray = None
        count = 0
        begin = time.monotonic()
        for k in range(1 << m):
            gray = k ^ (k >> 1)
            if k:
                bit = (gray ^ previous).bit_length() - 1
                total = (
                    total + (res[bit + 1] if gray >> bit & 1 else -res[bit + 1])
                ) % modulus
            previous = gray
            if gray == (1 << m) - 1:
                continue
            g = total.gcd(modulus)
            count += 1
            if g > best:
                best = g
                bestgray = gray
            if k and k % 65536 == 0:
                print(
                    json.dumps(
                        dict(
                            name=name,
                            scanned=count,
                            seconds=round(time.monotonic() - begin, 2),
                            best_gcd_bits=int(best).bit_length(),
                        )
                    ),
                    flush=True,
                )
        source = [0] + [i + 1 for i in range(m) if bestgray >> i & 1]
        other = [i + 1 for i in range(m) if not bestgray >> i & 1]
        priced = positive_partition(xs, [source, other], N)
        g = out(math.gcd(sum(xs[i] for i in source), sum(xs[i] for i in other)))
        check(
            g == int(best),
            'Gray-code maximum replays against complete original integers',
        )
        records.append(
            dict(
                name=name,
                N=N,
                partitions=count,
                maximum_gcd_hex=hex(g),
                maximum_log2_gcd=math.log2(g),
                groups=[source, other],
                at_maximum_gcd=priced,
                seconds=round(time.monotonic() - begin, 3),
            )
        )
        print(json.dumps(records[-1]), flush=True)
    (HERE / 'grouping_gcd_fixtures.json').write_text(
        json.dumps(records, indent=2) + '\n'
    )


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument(
        'mode',
        choices=[
            'audit',
            'two_scale',
            'lattice',
            'single_toll',
            'folding',
            'growing_counter',
            'controls',
            'pair_rephase',
            'gcd_fixtures',
        ],
    )
    a = p.parse_args()
    globals()[a.mode]()
