"""Exact original-bank lifts and fully paid terminal transfers.

All data is reconstructed from retained integer fixtures.  Search optima are
only over the explicitly stated phase and one-direction transfer classes.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import json
import math
from pathlib import Path
import sys
import time

HERE = Path(__file__).resolve().parents[1] / 'output'
from grouping import row_vector, ratio, log_ratio
from arithmetic import check, prefix, out, valuation, norm, chart_chain, stretch_ledger


def write(name, data):
    (HERE / ('transfer_' + name + '.json')).write_text(
        json.dumps(data, indent=2) + '\n'
    )


def gcd_witness(name, xs):
    group = [0, 2, 3, 5, 6, 7, 9, 10, 12, 13, 16] if name == 'deep' else [0]
    expected = 26827 if name == 'deep' else 1
    check(
        out(math.gcd(sum(xs[i] for i in group), sum(xs))) == expected,
        'retained outside-gcd witness regenerated from its complete row',
    )
    check(0 in group and len(xs) - 1 not in group, 'earlier-ending source group')
    return group


def lift():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        group = gcd_witness(name, xs)
        y = sum(xs[i] for i in group)
        v = z - y
        I = out(v)
        B0, Bn, _, O, _ = prefix(rows, len(rows))
        R = (-(y - xs[0]) * pow(3**O, -1, I)) % I if I > 1 else 0
        g = math.gcd(I, B0 - R)
        check(g == out(math.gcd(y, v)), 'original-source evaluation ideal')
        banks = []
        for i in range(len(rows) + 1):
            if i:
                M, B, ni, oi, ts = prefix(rows, i)
                C = sum(ts)
            else:
                M = B = B0
                ni = oi = C = 0
            Ri = ((3**oi * R + C) * pow(1 << ni, -1, I)) % I if I > 1 else 0
            check((B << ni) == 3**oi * B0 + C, 'one fixed-bank affine prefix')
            check(math.gcd(I, B - Ri) == g, 'moving-bank evaluation ideal unchanged')
            # Exact rational pullback of u*B+v, with its denominator retained.
            for u, vv in [(1, -B), (2, 1), (3, -7), (0, 1)]:
                U = u * 3**oi
                V = u * C + vv * (1 << ni)
                check(U * B0 + V == (u * B + vv) << ni, 'exact affine coefficient lift')
                check(
                    (u * Ri + vv) % I == ((U * R + V) * pow(1 << ni, -1, I)) % I
                    if I > 1
                    else True,
                    'denominator is an odd-modulus unit, not zero cost',
                )
            banks.append((B, Ri, ni, oi, C))
        local = []
        for i, row in enumerate(rows):
            B, Ri, *_ = banks[i]
            Bnext, Rnext, *_ = banks[i + 1]
            a = 3 ** (row['o'] + row['d'])
            b = 1 << row['k']
            toll = 3 ** row['d'] * row['toll']
            check(b * Bnext - a * B == toll, 'full local exit identity')
            check(
                (b * Rnext - a * Ri - toll) % I == 0 if I > 1 else True,
                'local affine polynomial is already zero at the transported residue',
            )
            required = g // math.gcd(g, out(toll))
            check(
                (required * out(toll)) % g == 0,
                'minimal outside scaling has admissible evaluation',
            )
            local.append(
                dict(
                    index=i,
                    local_clock=row['k'],
                    local_phase=row['o'] + row['d'],
                    local_toll_out_bits=math.log2(out(toll)),
                    minimum_scaling=hex(required),
                    unscaled_nonzero_value_in_ideal=(toll % g == 0),
                )
            )
        t = xs[-1]
        A = out(t)
        shifts = list(range(-64, 65)) + [g, -g, 3 * g, -3 * g]
        for c in shifts:
            if y + c * t in (0, z):
                continue
            gp = out(math.gcd(y + c * t, z))
            check(math.gcd(g, gp) == math.gcd(g, c * A), 'exact common-gcd transition')
            check(
                (gp % g == 0) == (c % (g // math.gcd(g, A)) == 0),
                'gcd-retaining transfer congruence',
            )
        records.append(
            dict(
                name=name,
                source_group=group,
                modulus_bits=I.bit_length(),
                g=hex(g),
                g_bits=math.log2(g),
                prefix_lifts=len(banks),
                local=local,
                transfer_checks=len(shifts),
            )
        )
        print(
            json.dumps({k: v for k, v in records[-1].items() if k != 'local'}),
            flush=True,
        )
    write('lift', records)


def phi_for_w(w, P, T):
    """P=q**h, h>=1, w odd and prime to q, endpoint T=power of two."""
    a = P * w
    b = T - a
    check(w and b, 'nonzero two-group relation')
    return F(max(T, abs(a), abs(b)), abs(w) * abs(b))


def candidate_ws(w0, Q, P, T, q):
    """Neighbors of both real singularities; exclude multiples of q.

    On (-inf,0) and (T/P,inf) the objective decreases away from its boundary.
    Inside (0,T/P), it has one minimum and no interior maximum.  Since q is
    invertible mod Q, at most one consecutive residue candidate is a q-multiple.
    """
    ks = {(-w0) // Q, (T - P * w0) // (P * Q)}
    vals = set()
    for k in ks:
        for delta in [-2, -1, 0, 1, 2, 3]:
            w = w0 + (k + delta) * Q
            if w and w % q:
                vals.add(w)
    return sorted(vals)


def coprime_candidates(w0, Q, P, T, q, E):
    if E == 1:
        return candidate_ws(w0, Q, P, T, q)
    check(math.gcd(w0, Q, E) == 1, 'nonempty primitive residue progression')
    vals = set()
    for k0 in {(-w0) // Q, (T - P * w0) // (P * Q)}:
        for direction in [-1, 1]:
            k = k0 if direction < 0 else k0 + 1
            for tries in range(1024):
                w = w0 + k * Q
                if w and w % q and math.gcd(w, E) == 1:
                    vals.add(w)
                    break
                k += direction
            else:
                raise ValueError(
                    'nearest primitive residue not located within search ceiling'
                )
    return sorted(vals)


def endpoint_capture(
    xs,
    z,
    q,
    source_group,
    phase_cap,
    label,
    high_side='source',
    direction=None,
    captured=None,
):
    source_y = sum(xs[i] for i in source_group)
    y = source_y if high_side == 'source' else z - source_y
    t = xs[-1] if direction is None else direction
    check(
        0 in source_group and len(xs) - 1 not in source_group,
        'source retains original bank, terminal is transferred',
    )
    lam = valuation(y, 2)
    b = valuation(t, 2)
    nu = valuation(z, q)
    check(
        b > lam and valuation(t, q) == nu and valuation(y, q) >= nu,
        'strict terminal clock and no phase below endpoint',
    )
    check(valuation(z, 2) > b, 'terminal is before endpoint')
    fullG = out(z, q)
    G = fullG if captured is None else captured
    check(fullG % G == 0, 'captured outside factor divides the endpoint')
    E = fullG // G
    C = t // ((1 << b) * q**nu)  # signed; use absolute modulus
    Q0 = (1 << (b - lam)) * abs(C)
    u0 = y // ((1 << lam) * q**nu)
    d = math.gcd(G, Q0)
    if u0 % d:
        return dict(
            label=label,
            feasible=False,
            reason='endpoint outside factor incompatible with terminal progression',
            gcd=hex(d),
        )
    Q = Q0 // d
    # G*q**h*W = u0 mod Q0.  Divide gcd and iterate inverse q modulo Q.
    w0 = (u0 // d) * pow(G // d, -1, Q) % Q
    if math.gcd(w0, Q, E) > 1:
        return dict(
            label=label,
            feasible=False,
            reason='remaining endpoint factor divides every residue coefficient',
        )
    invq = pow(q, -1, Q)
    T = (1 << (valuation(z, 2) - lam)) * E
    old = ratio([y, z - y, -z], q)
    full = ratio(xs + [-z], q)
    P = 1
    best = None
    checks = 0
    best_records = []
    for h in range(1, phase_cap + 1):
        P *= q
        w0 = w0 * invq % Q
        localbest = None
        for w in coprime_candidates(w0, Q, P, T, q, E):
            check(w & 1 and w % q, 'exact source prime orders')
            a = P * w
            bb = T - a
            numerator = max(T, abs(a), abs(bb))
            denominator = E * abs(w) * abs(bb)
            check(denominator > 0, 'nonzero two-group transfer')
            if (
                localbest is None
                or numerator * localbest[1] > localbest[0] * denominator
            ):
                localbest = (numerator, denominator, h, w)
            checks += 1
        if best is None or localbest[0] * best[1] > best[0] * localbest[1]:
            best = localbest
            numerator, denominator, hh, w = best
            best_records.append(
                dict(h=hh, phi=math.log2(numerator) - math.log2(denominator))
            )
    numerator, denominator, h, w = best
    value = F(numerator, denominator)
    Y = (1 << lam) * q**nu * G * q**h * w
    check((Y - y) % t == 0, 'winner exact integer terminal transfer')
    c = (Y - y) // t
    if high_side != 'source':
        c = -c
    source_Y = source_y + c * t
    check(
        source_Y == (Y if high_side == 'source' else z - Y),
        'signed original source transfer retained',
    )
    gp = math.gcd(Y, z - Y)
    check(gp == (1 << lam) * q**nu * G, 'winner entire primitive gcd paid')
    check(value == ratio([Y, z - Y, -z], q), 'winner full integer norm replay')
    check(w % q, 'winner source exact phase')
    rec = dict(
        label=label,
        feasible=True,
        source_group=source_group,
        high_side=high_side,
        phase_cap=phase_cap,
        phases_tested=phase_cap,
        candidate_checks=checks,
        Q_bits=Q.bit_length(),
        endpoint_out_bits=fullG.bit_length(),
        captured_out_bits=G.bit_length(),
        remaining_endpoint_out=hex(E),
        best_phase=h,
        best_phi=log_ratio(value),
        original_partition_phi=log_ratio(old),
        full_phi=log_ratio(full),
        improvement_on_partition=log_ratio(value) - log_ratio(old),
        improvement_on_full=log_ratio(value) - log_ratio(full),
        coefficient_hex=hex(c),
        coefficient_out_bits=math.log2(out(c, q)) if c else 0,
        w_hex=hex(w),
        source_new_sign=1 if source_Y > 0 else -1,
        other_new_sign=1 if z - source_Y > 0 else -1,
        norm_hex=[hex(value.numerator), hex(value.denominator)],
        improvements=best_records,
    )
    check(
        q ** (phase_cap + 1) >= 2 * T,
        'all omitted higher phases have ratio at most two',
    )
    rec['global_ratio_upper_hex'] = [
        hex(max(value, F(2)).numerator),
        hex(max(value, F(2)).denominator),
    ]
    print(
        json.dumps(
            {
                k: v
                for k, v in rec.items()
                if k not in ['coefficient_hex', 'w_hex', 'norm_hex', 'improvements']
            }
        ),
        flush=True,
    )
    return rec


def partial_capture():
    rows, xs, z, N = row_vector('deep')
    group = gcd_witness('deep', xs)
    y = sum(xs[i] for i in group)
    g = out(math.gcd(y, z))
    fullG = out(z)
    check(g == 26827 and fullG % g == 0, 'known nontrivial endpoint factor retained')
    records = []
    # Cancel all but this known small factor, instead of cancelling all outside
    # content.  Its cofactor is still charged in the exact primitive norm.
    for side in ['source', 'other']:
        rec = endpoint_capture(
            xs,
            z,
            3,
            group,
            N + g.bit_length(),
            'deep partial endpoint capture',
            side,
            captured=fullG // g,
        )
        records.append(rec)
        write('partial_capture', records)


def packet_and_blocks():
    from arithmetic import c

    records = []
    # Full last-term coefficients of a packet are replaced only by their exact
    # integer span.  Bezout below reconstructs the winning original coefficients.
    rows, xs, z, N = row_vector('deep')
    for width in [2, 4]:
        indices = list(range(len(xs) - width, len(xs)))
        step = math.gcd(*(xs[i] for i in indices))
        aa, bb = xs[indices[0]] // step, xs[indices[-1]] // step
        check(
            math.gcd(aa, bb) == 1,
            'packet endpoints already span its full integer ideal',
        )
        u = pow(aa, -1, bb)
        v = (1 - u * aa) // bb
        check(
            u * xs[indices[0]] + v * xs[indices[-1]] == step,
            'exact original-toll Bezout lift',
        )
        for side in ['source', 'other']:
            rec = endpoint_capture(
                xs, z, 3, [0], N, f'deep suffix width={width}', side, step
            )
            cc = int(rec['coefficient_hex'], 16)
            rec['packet_indices'] = indices
            rec['packet_coefficients_hex'] = [hex(cc * u), hex(cc * v)]
            rec['packet_coefficient_out_bits'] = sum(
                math.log2(out(a)) for a in [cc * u, cc * v] if a
            )
            check(
                cc * u * xs[indices[0]] + cc * v * xs[indices[-1]] == cc * step,
                'complete winner packet correction',
            )
            records.append(rec)
            write('packet_and_blocks', records)
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        B0, Bn, _, O, _ = prefix(rows, len(rows))
        l, K = max(c.runs(Bn - 1), key=lambda x: x[1] - x[0])
        D = (1 << l) - 1 - ((Bn - 1) % (1 << l))
        Z = (Bn + D) << N
        whole = xs + [D << N]
        check(
            sum(whole) == Z and valuation(Z, 2) == N + K,
            'whole terminal-block completion',
        )
        for side in ['source', 'other']:
            rec = endpoint_capture(
                whole, Z, 3, [0], N + K, f'{name} terminal block', side
            )
            rec['block'] = [l, K]
            rec['completion_coefficient_hex'] = hex(D)
            records.append(rec)
            write('packet_and_blocks', records)


def transfers():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        groups = [[0], gcd_witness(name, xs)]
        if name == 'deep':
            groups += [list(range(1 + len(rows) // 2)), [0, len(rows) // 2]]
        used = set()
        for group in groups:
            if tuple(group) in used:
                continue
            used.add(tuple(group))
            for high_side in ['source', 'other']:
                rec = endpoint_capture(xs, z, 3, group, N, f'{name}:{group}', high_side)
                records.append(rec)
                write('transfers', records)
    write('transfers', records)


def optimizer_audit():
    infeasible = endpoint_capture(
        [5, 25, 10], 40, 3, [0], 8, 'primitive congruence obstruction', captured=1
    )
    check(
        not infeasible['feasible'],
        'solvable congruence need not have prescribed outside gcd',
    )
    count = 0
    # Exhaust all small moduli Q prime to q and all odd residue classes.
    # This independently checks the neighbor reduction against every tested k.
    for q in [3, 5]:
        for Q in range(2, 40, 2):
            if Q % q == 0:
                continue
            for w0 in range(1, Q, 2):
                for h in range(1, 6):
                    P = q**h
                    for n in range(1, 9):
                        T = 1 << n
                        candidates = candidate_ws(w0, Q, P, T, q)
                        best = max(phi_for_w(w, P, T) for w in candidates)
                        for k in range(-16, 17):
                            w = w0 + k * Q
                            if w and w % q:
                                check(
                                    phi_for_w(w, P, T) <= best,
                                    'complete transfer neighbor optimum',
                                )
                                check(
                                    phi_for_w(w, P, T)
                                    == ratio([P * w, T - P * w, -T], q),
                                    'optimizer uses same full primitive norm',
                                )
                                count += 1
    print(json.dumps(dict(optimizer_comparisons=count)), flush=True)
    write('optimizer_audit', dict(optimizer_comparisons=count))


def price_audit():
    records = []
    for name in ['deep', 'crt']:
        rows, xs, z, N = row_vector(name)
        groups = [[0], gcd_witness(name, xs)]
        for group in groups:
            y = sum(xs[i] for i in group)
            t = xs[-1]
            lam, nu = valuation(y, 2), valuation(z, 3)
            check(
                lam < valuation(t, 2) and valuation(t, 3) == nu,
                'source-transfer exact valuations',
            )
            h = valuation(y, 3) - nu
            shifts = set(range(-32, 33))
            for a in [1, 2, 4, 16, h - 1, h, h + 1]:
                if a > 0:
                    shifts.update([3**a, -(3**a)])
            count = 0
            for cc in shifts:
                yy = y + cc * t
                if yy in [0, z]:
                    continue
                gg = math.gcd(yy, z)
                M = max(z, abs(yy), abs(z - yy))
                rhs = (
                    F(M, abs(yy))
                    * 3 ** (valuation(yy, 3) - nu)
                    / (out(z // gg) * out((z - yy) // gg))
                )
                check(
                    rhs == ratio([yy, z - yy, -z]), 'full signed source-phase identity'
                )
                if cc and valuation(cc, 3) < h:
                    check(
                        valuation(yy, 3) == nu + valuation(cc, 3),
                        'strict terminal transfer phase collapse',
                    )
                    if abs(cc * t) * 2 <= y:
                        check(
                            rhs <= F(2 * z, y) * 3 ** valuation(cc, 3),
                            'no free signed gain away from cancellation',
                        )
                count += 1
            records.append(
                dict(name=name, group=group, checks=count, source_phase_gap=h)
            )
    # The broad "every fully paid terminal transfer loses Phi" assertion is false.
    saved = json.loads((HERE / 'transfer_transfers.json').read_text())
    gains = []
    for rec in saved:
        name = rec['label'].split(':')[0]
        rows, xs, z, N = row_vector(name)
        y = sum(xs[i] for i in rec['source_group'])
        cc = int(rec['coefficient_hex'], 16)
        yy = y + cc * xs[-1]
        direct = ratio([yy, z - yy, -z])
        check(
            direct == F(*(int(a, 16) for a in rec['norm_hex'])),
            'all transfer winners independently replayed',
        )
        check(
            3 ** (rec['phase_cap'] + 1) >= 2 ** (valuation(z, 2) - valuation(y, 2) + 1),
            'infinite phase tail bound',
        )
        check(direct < 1, 'all retained phase-range optima have negative Phi')
        if direct > ratio(xs + [-z]):
            gains.append(rec['label'] + ':' + rec['high_side'])
    check(
        gains == ['crt:[0]:source', 'crt:[0]:other'],
        'exact CRT gain and its true scope',
    )
    write(
        'price_audit',
        dict(
            identity_checks=records,
            fully_paid_gain_witnesses=gains,
            every_tested_family_global_ratio_upper='2',
        ),
    )
    print(
        json.dumps(
            dict(
                identity_checks=sum(r['checks'] for r in records),
                paid_gain_witnesses=gains,
            )
        ),
        flush=True,
    )


def partial_audit():
    count = 0
    for q in [3, 5]:
        for Q in [2, 4, 8, 14, 22]:
            if Q % q == 0:
                continue
            for E in [1, 7, 11, 35, 77, 143]:
                if E % q == 0:
                    continue
                for w0 in range(1, Q, 2):
                    if math.gcd(w0, Q, E) > 1:
                        continue
                    for h in range(1, 5):
                        P = q**h
                        for n in range(1, 8):
                            T = (1 << n) * E
                            vals = coprime_candidates(w0, Q, P, T, q, E)
                            best = max(phi_for_w(w, P, T) / E for w in vals)
                            for k in range(-12, 13):
                                w = w0 + k * Q
                                if w and w % q and math.gcd(w, E) == 1:
                                    v = phi_for_w(w, P, T) / E
                                    check(
                                        v == ratio([P * w, T - P * w, -T], q),
                                        'remaining endpoint cofactor paid',
                                    )
                                    check(
                                        v <= best, 'nearest coprime progression optimum'
                                    )
                                    count += 1
    # Replay every packet/block/partial winner, rebuilding its original data.
    replay = 0
    for filename in [
        'transfer_packet_and_blocks.json',
        'transfer_partial_capture.json',
    ]:
        for rec in json.loads((HERE / filename).read_text()):
            name = 'crt' if rec['label'].startswith('crt') else 'deep'
            rows, xs, z, N = row_vector(name)
            if 'terminal block' in rec['label']:
                D = int(rec['completion_coefficient_hex'], 16)
                xs = xs + [D << N]
                z = sum(xs)
            y = sum(xs[i] for i in rec['source_group'])
            cc = int(rec['coefficient_hex'], 16)
            if 'packet_indices' in rec:
                ii = rec['packet_indices']
                cs = [int(a, 16) for a in rec['packet_coefficients_hex']]
                change = cs[0] * xs[ii[0]] + cs[1] * xs[ii[-1]]
                check(
                    change == cc * math.gcd(*(xs[i] for i in ii)),
                    'packet replay retains original coefficients',
                )
            else:
                change = cc * xs[-1]
            newy = y + change
            actual = ratio([newy, z - newy, -z])
            check(
                actual == F(*(int(a, 16) for a in rec['norm_hex'])),
                'packet/block/partial winner replay',
            )
            E = int(rec.get('remaining_endpoint_out', '0x1'), 16)
            check(
                out(z) // out(math.gcd(newy, z)) == E,
                'new actual endpoint outside cofactor',
            )
            T = (1 << (valuation(z, 2) - valuation(y, 2))) * E
            check(
                3 ** (rec['phase_cap'] + 1) >= 2 * T,
                'full omitted-phase ceiling checked',
            )
            check(
                actual < 1 and rec['global_ratio_upper_hex'] == ['0x2', '0x1'],
                'negative tested optimum and all-c one-bit ceiling',
            )
            if rec['label'] == 'deep terminal block':
                check(
                    ratio(xs + [-z]) > 2,
                    'deep original terminal margin strictly exceeds whole transfer-class ceiling',
                )
            replay += 1
    write('partial_audit', dict(comparisons=count, winner_replays=replay))
    print(json.dumps(dict(comparisons=count, winner_replays=replay)), flush=True)


def controls():
    records = []
    for q, sign, seed, period in [(3, -1, 5, [1, 1, 0]), (5, 1, 1, [1, 1, 0, 0, 0])]:
        word = period * 4
        ys = chart_chain(word, q, sign, (q - 2) * seed + sign)
        if q == 5:
            check(all(y % 3 == 1 for y in ys), 'multiplier-five original chart')
        rows = stretch_ledger(ys, word, [i * len(period) for i in range(4)], q, sign)
        B0, Bn, N, O, ts = prefix(rows, len(rows), q)
        xs = [q**O * B0] + ts
        z = Bn << N
        for high_side in ['source', 'other']:
            records.append(
                endpoint_capture(
                    xs, z, q, [0], max(N, 12), f'control q={q} toll={sign}', high_side
                )
            )
    # Preserve the already derived exact seed-seven affine functional.
    banks = [
        (F(1, 8), F(1, 8)),
        (F(27, 32), F(35, 32)),
        (F(81, 256), F(201, 256)),
        (F(243, 4096), F(2395, 4096)),
    ]
    weights = [629, -963, 295, 195]
    scales = [9, 1, 1, 1]
    slope = sum(w * s * a for w, s, (a, b) in zip(weights, scales, banks))
    intercept = sum(w * s * b for w, s, (a, b) in zip(weights, scales, banks))
    check((slope, intercept) == (F(9, 4096), F(-63, 4096)), 'Delta(u)=9(u-7)/4096')
    check(7 * slope + intercept == 0, 'seed seven not excluded')
    write(
        'controls',
        dict(records=records, delta_slope=str(slope), delta_intercept=str(intercept)),
    )


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'mode',
        choices=[
            'lift',
            'transfers',
            'optimizer_audit',
            'controls',
            'packet_and_blocks',
            'price_audit',
            'partial_capture',
            'partial_audit',
        ],
    )
    args = parser.parse_args()
    globals()[args.mode]()
