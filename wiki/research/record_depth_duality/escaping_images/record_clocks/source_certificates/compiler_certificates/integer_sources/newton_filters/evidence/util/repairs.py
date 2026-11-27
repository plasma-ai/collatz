"""Balanced factors, original-source placements and a paid infinite code."""

from __future__ import annotations

from fractions import Fraction as Q
from math import comb, log2, prod

from .coins import box_convolve, factor, forward_differences, inverse_power_two
from .core import B, R, audit_ray, cylinder, derivative_filter, eval_r, need, state_path


def balanced(s, t):
    original = factor(s, t)
    f = [1 - e for e in original['bits']]
    bits = [digit for z in f for digit in (z, 1 - z)]
    N = len(bits)
    need(
        '000' not in ''.join(map(str, bits)) and '111' not in ''.join(map(str, bits)),
        'balanced hard factor avoids both constant triples',
    )
    widths = [2 * w for w in original['widths']]
    S = sum(widths)
    p = [1]
    pe = list(bits)
    for w in widths:
        p = box_convolve(p, w, len(p) + w - 1)
        pe = box_convolve(pe, w, N)
    H = len(p) - 1
    q = s - 1
    c = derivative_filter(p, q)
    m = N - len(c)
    mass = prod(widths)
    need(
        pe[H:] == [mass // 2 + comb(j + H + s - 1, s - 1) for j in range(N - H)],
        'balanced polynomial score including boundaries',
    )
    forcing = mass // 2 + 1 if s == 1 else 1
    need(
        forward_differences(pe[H:], q) == [forcing] * (m + 1),
        'balanced code reduces required derivative order by one',
    )
    P = prod(9**w - 8**w for w in widths)
    need(P % 17 == 0, 'exact denominator cancellation')
    C = 8 * (P // 17) + 9 ** (S - 2)
    need(0 < C < P, 'negative rational root strictly between minus one and zero')
    mask = (1 << (3 * N)) - 1
    g = (-C * inverse_power_two(P, 3 * N)) & mask
    g = g or 8**N
    x = g
    A = 0
    CK = 0
    for n, e in enumerate(bits):
        need((-x) & 7 == e, 'balanced unchanged-source guard')
        k = (x + e) >> 3
        if n < len(c):
            A += c[n] * x
            CK += c[n] * k
        x += k
    Z = A + forcing
    need(Z == 8 * CK and Z > 0 and Z % 8 ** (m + 1) == 0, 'balanced native price state')
    need(Z * 8 ** (S - 2) == P * g + C, 'balanced signed root identity')
    need(P * g >= 8**N - C, 'balanced sharp original-source price')
    need((g + bits[0]) // 8 > B(q), 'balanced source-sized derivative threshold')
    out = dict(
        s=s,
        t=t,
        order=q,
        N=N,
        H=H,
        m=m,
        forcing=forcing,
        word=''.join(map(str, bits)),
        source_hex=hex(g),
        endpoint_hex=hex(x),
        source_bits=g.bit_length(),
        leading_price_log2=3 * N - log2(P),
        source_floor_numerator_hex=hex(8**N - C),
        source_floor_denominator_hex=hex(P),
    )
    return out


def placements():
    cases = [factor(1, 17), factor(2, 12)]
    for item in cases:
        item['u'] = 18 * (item['H'] + item['s'] + 1)
    N = max(item['u'] + item['L'] for item in cases)
    bits = [n.bit_count() % 2 for n in range(N)]
    for item in cases:
        u = item['u']
        bits[u : u + item['L']] = item['bits']
        bits[u - 1] = 1
    word = ''.join(map(str, bits))
    need('000' not in word, 'one-source placement tape remains no-000')
    offset = 0
    power8 = 1
    for e in bits:
        offset = 9 * offset + power8 * e
        power8 <<= 3
    power9 = 9**N
    source = (-offset * inverse_power_two(power9, 3 * N)) & (power8 - 1)
    source = source or power8
    for item in cases:
        item['c'] = derivative_filter(item['p'], item['s'])
        item['A'] = 0
    x = source
    for n, e in enumerate(bits):
        need((-x) & 7 == e, 'one original source for every placement and filler')
        for item in cases:
            j = n - item['u']
            if j == 0:
                item['entrance'] = x
            if 0 <= j < len(item['c']):
                item['A'] += item['c'][j] * x
        x += (x + e) >> 3
        for item in cases:
            if n + 1 == item['u'] + item['L']:
                item['endpoint'] = x
    records = []
    for item in cases:
        u, L, S, s, H = (item[key] for key in ('u', 'L', 'S', 's', 'H'))
        P = prod(9**w - 8**w for w in item['widths'])
        J = 9 ** (S - 1)
        g = item['entrance']
        Z = item['A'] - 1
        need(
            Z * 8 ** (S - 1) == P * (g + 1) - J and Z > 0,
            'same-source local signed identity',
        )
        need(Z % 8 ** (item['m'] + 1) == 0, 'local original-cylinder divisibility')
        numerator_a = 8**u * g - 9**u * source
        need(0 <= numerator_a < 9**u, 'exact initial affine correction')
        num = 8**u * (8**L + J - P) - 9**u * P
        den = 9**u * P
        need(
            source * den >= num > den, 'large positive source price after paying start'
        )
        cap = 8 ** (H + s) + 8 * B(s - 1)
        need(
            4 * 8**u * cap < 9**u,
            'every lower-order in-block price is below one quarter',
        )
        exact_num = 8**u * (8**L + J - P) - numerator_a * P
        need(source * den >= exact_num >= num, 'negative correction retained exactly')
        records.append(
            dict(
                s=s,
                t=item['t'],
                u=u,
                L=L,
                H=H,
                entrance_hex=hex(g),
                endpoint_hex=hex(item['endpoint']),
                leading_paid_log2=3 * L - log2(P) - u * log2(9 / 8),
                coarse_paid_numerator_hex=hex(num),
                paid_denominator_hex=hex(den),
                exact_affine_correction_numerator_hex=hex(numerator_a),
                lower_order_in_block_price_less_than='1/4',
            )
        )
    out = dict(
        N=N,
        source_hex=hex(source),
        source_bits=source.bit_length(),
        word=word,
        endpoint_hex=hex(x),
        placements=records,
    )
    return out


def block(a):
    b, t = a + 2, (a - 1) // 2
    D = t * b
    width = 2 * a + 1
    bits = [int(j % 2 == 0) for j in range(a)]
    pulses = {ell * b - 1 for ell in range(1, t + 1)}
    for n in range(D + width - a):
        bits.append(bits[n] + int(n in pulses))
    p = [sum(s + t == j for s in range(a) for t in range(b)) for j in range(width)]
    need(
        len(bits) == D + width and all(e in (0, 1) for e in bits),
        'exact block endpoint',
    )
    need(all(bits[i] or bits[i + 1] for i in range(len(bits) - 1)), 'no 00')
    need(bits[-1] == bits[0] == 1, 'safe no-00 join')
    return bits, p, D


def delay_placements():
    fixtures = [block(2 ** (n + 2) + 1) for n in range(5)]
    bits = sum((row[0] for row in fixtures), [])
    g = cylinder(bits)
    vals = state_path(g, bits)
    need(
        all(bits[i] or bits[i + 1] for i in range(len(bits) - 1)),
        'complete no-00 prefix',
    )
    out = dict(
        source_hex=hex(g),
        source_bits=g.bit_length(),
        word=''.join(map(str, bits)),
        length=len(bits),
        final_endpoint_hex=hex(vals[-1]),
        certificates=[],
    )
    u = 0
    for n, (ww, p, D) in enumerate(fixtures):
        a = 2 ** (n + 2) + 1
        row = audit_ray(ww, p, 1, D - 1, g=vals[u])
        need(row['constant'] == 1, 'positive slope forcing')
        pr = eval_r(p)
        bill = (Q(8 ** (D + 1), 1) / pr - 8) / R**u - 1
        need(g >= bill, 'full original-source price at shifted placement')
        need(u < D, 'uniform placement price bound')
        need(pr < 64 * R ** (2 * a + 2), 'explicit polynomial evaluation upper bound')
        # This last lower bound grows without bound in the infinite construction.
        lower = Q(8 ** (D - 1), 1) / R ** (u + 2 * a + 2) - 8 / R**u - 1
        need(bill > lower, 'analytic bill lower bound')
        out['certificates'].append(
            dict(
                n=n,
                a=a,
                u=u,
                D=D,
                last_digit=u + len(ww) - 1,
                entry_hex=hex(vals[u]),
                endpoint_hex=hex(vals[u + len(ww)]),
                price_bits=3 * (D + 1)
                - log2(pr.numerator)
                + log2(pr.denominator)
                - u * log2(R),
                original_bill=str(bill),
                lower_bound=str(lower),
                p=p,
                forcing=1,
                divisible_state=row['state'],
            )
        )
        u += len(ww)
    need(u == len(bits), 'entire endpoint budget used')
    return out
