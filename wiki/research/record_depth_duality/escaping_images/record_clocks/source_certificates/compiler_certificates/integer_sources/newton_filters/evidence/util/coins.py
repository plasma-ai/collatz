"""Symbolic coin factors, exact dual columns and full native replay."""

from __future__ import annotations

from math import comb, prod

from .core import B, cylinder, derivative_filter, need


def box_convolve(values, width, limit):
    out = []
    total = 0
    for n in range(limit):
        if n < len(values):
            total += values[n]
        if 0 <= n - width < len(values):
            total -= values[n - width]
        out.append(total)
    return out


def forward_differences(values, order):
    out = list(values)
    for _ in range(order):
        out = [y - x for x, y in zip(out, out[1:])]
    return out


def inverse_power_two(a, bits):
    need(a & 1 == 1, 'odd inverse')
    inverse = 1
    precision = 1
    while precision < bits:
        precision = min(2 * precision, bits)
        mask = (1 << precision) - 1
        inverse = (inverse * (2 - (a & mask) * inverse)) & mask
    need((a * inverse) & ((1 << bits) - 1) == 1, 'exact Newton inverse')
    return inverse


def factor(s, t):
    need(s >= 1 and t >= max(4, s + 2), 'stated coin-parameter domain')
    a = [t**s] + [t**s + t**j for j in range(s)]
    widths = [2 * z for z in a]
    L = 2 * (t ** (s + 1) + t)
    S = sum(widths)
    H = S - s - 1
    m = L - S
    need(m >= 0, 'full constant-output window')
    counts = [0] * (L + 1)
    counts[0] = 1
    for w in widths:
        for n in range(w, L + 1):
            counts[n] += counts[n - w]
    need(set(counts[:L]) <= {0, 1} and counts[L] == 2, 'first coin collision')
    bits = [1 - z for z in counts[:L]]
    need(all(bits[n] or bits[n + 1] for n in range(L - 1)), 'literal no-00 factor')
    p = [1]
    pe = list(bits)
    for w in widths:
        p = box_convolve(p, w, len(p) + w - 1)
        pe = box_convolve(pe, w, L)
    need(len(p) == H + 1 and sum(p) == prod(widths), 'positive product filter')
    scores = pe[H:]
    need(
        scores == [prod(widths) - comb(j + H + s, s) for j in range(L - H)],
        'every polynomial score including both boundaries',
    )
    outputs = forward_differences(scores, s)
    need(outputs == [-1] * (m + 1), 'full order-s constant forcing')
    dual = []
    for q in range(s):
        # y=-p, padded to any m_low>=H+1, strictly separates all lower
        # mixed generators. The smallest row count leaves most columns.
        last_j = L - (H + 1) - q - 1
        if last_j < 0:
            continue
        exact = [-z for z in forward_differences(scores, q + 1)[: last_j + 1]]
        expect = [comb(j + H + s, s - q - 1) for j in range(last_j + 1)]
        need(exact == expect and min(exact) > 0, 'all exact dual columns')
        dual.append(dict(q=q, columns=last_j + 1, first=exact[0], last=exact[-1]))
    return dict(
        s=s, t=t, a=a, widths=widths, L=L, S=S, H=H, m=m, bits=bits, p=p, dual=dual
    )


def audit(s, t):
    data = factor(s, t)
    bits, p = data['bits'], data['p']
    L, S, H, m = data['L'], data['S'], data['H'], data['m']
    c = derivative_filter(p, s)
    need(len(c) == S, 'complete filter endpoint')
    P = prod(9**w - 8**w for w in data['widths'])
    J = 9 ** (S - 1)
    mask = (1 << (3 * L)) - 1
    g = ((J * inverse_power_two(P, 3 * L) - 1) & mask) or 8**L
    if L <= 3500:
        need(g == cylinder(bits), 'independent original-cylinder reconstruction')
    x = g
    A = 0
    CK = 0
    for n, e in enumerate(bits):
        need((-x) & 7 == e, 'unchanged positive-source native guard')
        k = (x + e) >> 3
        if n < len(c):
            A += c[n] * x
            CK += c[n] * k
        x += k
    Z = A - 1
    need(Z == 8 * CK and Z > 0, 'root discharged on actual source')
    need(Z % (8 ** (m + 1)) == 0, 'all constant-output divisions')
    need(P > J, 'rational template has strictly negative real source')
    need(
        (8 ** (S - 1)) * Z == P * (g + 1) - J, 'exact signed root and source numerator'
    )
    need((P * (g + 1) - J) % (8**L) == 0, 'whole original-source cylinder')
    need(P * (g + 1) >= 8**L + J, 'sharp positive original-source price')
    K0 = (g + bits[0]) // 8
    need(K0 > B(s), 'source order threshold also holds')
    need(
        Z * 8 ** (S - 1) <= P * (g + 1) + 8 ** (S - s) * B(s) * prod(data['widths']),
        'coarse weighted Newton upper bound',
    )
    # Exact finite superiority over every mixture of lower orders, at
    # every placement and length inside this same retained word.
    lower_order_cap = 8 ** (H + s) + 8 * B(s - 1)
    sharp_num = 8**L + J - P
    strict = sharp_num > P * lower_order_cap
    return dict(
        s=s,
        t=t,
        L=L,
        H=H,
        m=m,
        source_bits=g.bit_length(),
        leading_floor_bits=(8**L // P).bit_length() - 1,
        cap_bits=lower_order_cap.bit_length(),
        strict=strict,
    )
