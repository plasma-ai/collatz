"""Actual-orbit head identities, adjacent-transform denominators, and exact lattice controls for L1090-L1092."""
import argparse
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

def valuation(n, prime):
    if not n:
        return None
    value = 0
    while n % prime == 0:
        value += 1
        n //= prime
    return value

def cycle(A, qs, multiplier=3, offset=1):
    K = len(qs)
    D = 2 ** A - multiplier ** K
    rho = sum((multiplier ** (K - 1 - i) * 2 ** q for i, q in enumerate(qs)))
    y = F(offset * rho, D)
    start = y
    odd = []
    for pos in range(A):
        if not y.denominator % 2 == 1:
            raise ValueError('Failed exact obligation: y.denominator % 2 == 1')
        if not y.numerator % 2 == (pos in qs):
            raise ValueError('Failed exact obligation: y.numerator % 2 == (pos in qs)')
        if pos in qs:
            odd.append(y)
            y = (multiplier * y + offset) / 2
        else:
            y /= 2
    if not y == start:
        raise ValueError('Failed exact obligation: y == start')
    return (D, rho, odd)

def data(A, qs, multiplier=3, offset=1):
    K = len(qs)
    if not (qs[0] == 0 and K > 1 and (math.gcd(A, K) == 1)):
        raise ValueError('Failed exact obligation: qs[0] == 0 and K > 1 and (math.gcd(A, K) == 1)')
    D, rho, ys = cycle(A, qs, multiplier, offset)
    C = [A * i // K for i in range(K)]
    rs = [A * i % K for i in range(K)]
    ar, vr = ([F(0)] * K, [F(0)] * K)
    for i, r in enumerate(rs):
        ar[r] = F(2) ** (qs[i] - C[i])
        vr[r] = ar[r] * ys[i]
    br = [2 * ar[0] - ar[-1]] + [2 * (ar[r] - ar[r - 1]) for r in range(1, K)]
    xr = [2 * vr[0] - vr[-1]] + [2 * (vr[r] - vr[r - 1]) for r in range(1, K)]
    scale = max((x.denominator for x in br))
    bi = [int(scale * br[r]) for r in rs]
    xi = [scale * xr[r] for r in rs]
    I = sum((bi[i] * multiplier ** (K - 1 - i) * 2 ** C[i] for i in range(K)))
    Q = F(offset * I, D)
    if not Q == xi[0]:
        raise ValueError('Failed exact obligation: Q == xi[0]')
    head = multiplier * Q + offset * bi[0]
    heads = []
    for j in range(K):
        if j:
            head = multiplier * head + offset * bi[j] * 2 ** C[j]
        nextC = C[j + 1] if j + 1 < K else A
        if not head == 2 ** nextC * xi[(j + 1) % K]:
            raise ValueError('Failed exact obligation: head == 2 ** nextC * xi[(j + 1) % K]')
        if not head != 0:
            raise ValueError('Failed exact obligation: head != 0')
        heads.append(head)
    if not head == Q * 2 ** A:
        raise ValueError('Failed exact obligation: head == Q * 2 ** A')
    if not all((x for x in xi)):
        raise ValueError('Failed exact obligation: all((x for x in xi))')
    if not math.gcd(I, D) == math.gcd(rho, D):
        raise ValueError('Failed exact obligation: math.gcd(I, D) == math.gcd(rho, D)')
    return dict(A=A, K=K, qs=qs, multiplier=multiplier, offset=offset, Delta=D, rho=rho, odd=list(map(str, ys)), C=C, rs=rs, scale=scale, coefficients_by_i=bi, Q=str(Q), transformed_odd=list(map(str, xi)), heads=list(map(str, heads)))

def census(max_A):
    counts = dict(words=0, positive=0, negative=0, heads=0, positive_integer=0, negative_integer=0)
    first_mixed = None
    for A in range(3, max_A + 1):
        for K in range(2, A):
            if math.gcd(A, K) != 1:
                continue
            for rest in itertools.combinations(range(1, A), K - 1):
                row = data(A, (0,) + rest)
                counts['words'] += 1
                counts['heads'] += K
                sign = 'positive' if row['Delta'] > 0 else 'negative'
                counts[sign] += 1
                if row['rho'] % row['Delta'] == 0:
                    counts[sign + '_integer'] += 1
                xs = list(map(F, row['transformed_odd']))
                if first_mixed is None and 0 < row['Delta'] and (K < A < 2 * K):
                    if min(xs) < 0 < max(xs):
                        first_mixed = row
        print(json.dumps(dict(A_complete=A, counts=counts)), flush=True)
    return dict(counts=counts, first_positive_mixed_sign=first_mixed)

def controls():
    inputs = [(7, (0, 1, 5, 6), 3, 1), (3, (0, 1), 3, 1), (3, (0, 1), 3, -1), (7, (0, 1, 2), 5, 1), (7, (0, 1, 4), 5, 1), (5, (0, 1, 2), 3, 1), (5, (0, 1, 2), 3, 5)]
    for start, multiplier, offset in [(-17, 3, 1), (17, 3, -1)]:
        word, n = ([], start)
        while n not in word:
            word.append(n)
            n = (multiplier * n + offset) // 2 if n % 2 else n // 2
        if not n == start:
            raise ValueError('Failed exact obligation: n == start')
        inputs.append((len(word), tuple((i for i, n in enumerate(word) if n % 2)), multiplier, offset))
    rows = [data(A, qs, m, d) for A, qs, m, d in inputs]
    for row in rows:
        print(json.dumps(row), flush=True)
    return rows

def all_cell_data(A, qs, multiplier=3, offset=1, h_override=None):
    """Keep all odd indices, including the common factors of A and K."""
    K = len(qs)
    if not (qs[0] == 0 and K > 1):
        raise ValueError('Failed exact obligation: qs[0] == 0 and K > 1')
    g = math.gcd(A, K)
    hs = [h for h in range(1, K) if (A * h - g) % K == 0]
    if not hs:
        raise ValueError('Failed exact obligation: hs')
    h = min((h for h in hs if math.gcd(h, K) == 1)) if h_override is None else h_override
    if not h in hs:
        raise ValueError('Failed exact obligation: h in hs')
    u = (A * h - g) // K
    D, rho, ys = cycle(A, qs, multiplier, offset)
    C = [A * i // K for i in range(K)]
    rs = [A * i % K for i in range(K)]
    heights = [qs[i] - C[i] for i in range(K)]
    scale = 2 ** (-min(heights))
    aa = [2 ** (height - min(heights)) for height in heights]
    bi = [2 * aa[i] - (1 if rs[i] == 0 else 2) * aa[(i - h) % K] for i in range(K)]
    xi = [2 * aa[i] * ys[i] - (1 if rs[i] == 0 else 2) * aa[(i - h) % K] * ys[(i - h) % K] for i in range(K)]
    I = sum((bi[i] * multiplier ** (K - 1 - i) * 2 ** C[i] for i in range(K)))
    Q = F(offset * I, D)
    if not Q == xi[0]:
        raise ValueError('Failed exact obligation: Q == xi[0]')
    head = multiplier * Q + offset * bi[0]
    for j in range(K):
        if j:
            head = multiplier * head + offset * bi[j] * 2 ** C[j]
        if not head == 2 ** (C[j + 1] if j + 1 < K else A) * xi[(j + 1) % K]:
            raise ValueError('Failed exact obligation: head == 2 ** (C[j + 1] if j + 1 < K else A) * xi[(j + 1) % K]')
        if not head != 0:
            raise ValueError('Failed exact obligation: head != 0')
    if not all((x for x in xi)):
        raise ValueError('Failed exact obligation: all((x for x in xi))')
    multiplier_mod = 2 * scale * (1 - pow(2, u, abs(D)) * pow(multiplier, -h, abs(D))) % abs(D) if abs(D) > 1 else 0
    if not (I - multiplier_mod * rho) % D == 0:
        raise ValueError('Failed exact obligation: (I - multiplier_mod * rho) % D == 0')
    J = sum((heights[i] != heights[(i - h) % K] for i in range(K)))
    support = sum((bool(b) for b in bi))
    W = sum((abs(b) for b in bi))
    span = max(heights) - min(heights)
    if not support <= J + g:
        raise ValueError('Failed exact obligation: support <= J + g')
    if not W <= (J + g) * 2 ** (span + 1):
        raise ValueError('Failed exact obligation: W <= (J + g) * 2 ** (span + 1)')
    if K < A < 2 * K:
        if not span <= J + math.gcd(h, K) - 1:
            raise ValueError('Failed exact obligation: span <= J + math.gcd(h, K) - 1')
        if math.gcd(h, K) == 1:
            if not (span == 0 if J == 0 else span <= J - 1):
                raise ValueError('Failed exact obligation: span == 0 if J == 0 else span <= J - 1')
    return dict(A=A, K=K, g=g, h=h, u=u, qs=qs, Delta=D, rho=rho, n=str(ys[0]), scale=scale, J=J, span=span, support=support, W=W, coefficients_by_i=bi, Q=str(Q), transformed_odd=list(map(str, xi)), conductor_multiplier_gcd=math.gcd(multiplier_mod, D))

def all_cells(max_A):
    counts = dict(words=0, heads=0, noncoprime_words=0, paired_recoveries=0)
    first_nonunit = None
    for A in range(3, max_A + 1):
        for K in range(2, A):
            for rest in itertools.combinations(range(1, A), K - 1):
                row = all_cell_data(A, (0,) + rest)
                counts['words'] += 1
                counts['heads'] += K
                counts['noncoprime_words'] += row['g'] > 1
                if first_nonunit is None and row['conductor_multiplier_gcd'] > 1:
                    first_nonunit = row
                if 1 < row['g'] and K < A < 2 * K:
                    g = row['g']
                    a, k = (A // g, K // g)
                    h0 = pow(a, -1, k)
                    h1 = h0 + k
                    u0, u1 = ((a * h0 - 1) // k, (a * h1 - 1) // k)
                    if not math.gcd(2 ** u0 - 3 ** h0, 2 ** u1 - 3 ** h1) == 1:
                        raise ValueError('Failed exact obligation: math.gcd(2 ** u0 - 3 ** h0, 2 ** u1 - 3 ** h1) == 1')
                    r0 = all_cell_data(A, (0,) + rest, h_override=h0)
                    r1 = all_cell_data(A, (0,) + rest, h_override=h1)
                    if not math.lcm(F(r0['Q']).denominator, F(r1['Q']).denominator) == F(row['n']).denominator:
                        raise ValueError("Failed exact obligation: math.lcm(F(r0['Q']).denominator, F(r1['Q']).denominator) == F(row['n']).denominator")
                    counts['paired_recoveries'] += 1
        print(json.dumps(dict(A_complete=A, counts=counts)), flush=True)
    nonunit = all_cell_data(55, tuple(range(32)) + (34,), h_override=26)
    if not nonunit['conductor_multiplier_gcd'] % 23 == 0:
        raise ValueError("Failed exact obligation: nonunit['conductor_multiplier_gcd'] % 23 == 0")
    if not nonunit['rho'] % 23 != 0:
        raise ValueError("Failed exact obligation: nonunit['rho'] % 23 != 0")
    return dict(counts=counts, first_nonunit=first_nonunit, selected_nonunit_example=nonunit)

def bounds():
    examples = [(5, (0, 1, 2), None), (7, (0, 1, 5, 6), None), (10, (0, 1, 2, 3, 4, 5), None), (13, (0, 1, 2, 3, 4, 6, 8, 9), None), (55, tuple(range(32)) + (34,), 26), (55, tuple(range(32)) + (34,), 29)]
    rows = []
    for A, qs, h in examples:
        row = all_cell_data(A, qs, h_override=h)
        K = len(qs)
        if not row['Delta'] > 0:
            raise ValueError("Failed exact obligation: row['Delta'] > 0")
        d = F(row['n']).denominator
        Q = F(row['Q']) * d
        if not Q.denominator == 1:
            raise ValueError('Failed exact obligation: Q.denominator == 1')
        Q = Q.numerator
        bs = [b * d for b in row['coefficients_by_i']]
        C = [A * i // K for i in range(K)]
        W = sum((abs(b) for b in bs))
        indices = [i for i in range(1, K) if bs[i]]
        H = abs(Q)
        R = 3 * H + W
        B = 3 * Q + bs[0]
        prev = 0
        for nxt in indices:
            if not (B and B % 2 ** C[nxt] == 0):
                raise ValueError('Failed exact obligation: B and B % 2 ** C[nxt] == 0')
            if not abs(B) ** K <= R ** K * 2 ** (A * prev):
                raise ValueError('Failed exact obligation: abs(B) ** K <= R ** K * 2 ** (A * prev)')
            if not 3 ** (nxt - prev) < 2 * R:
                raise ValueError('Failed exact obligation: 3 ** (nxt - prev) < 2 * R')
            B = 3 ** (nxt - prev) * B + bs[nxt] * 2 ** C[nxt]
            prev = nxt
        if not B * 3 ** (K - 1 - prev) == Q * 2 ** A:
            raise ValueError('Failed exact obligation: B * 3 ** (K - 1 - prev) == Q * 2 ** A')
        if not 3 ** (K - 1 - prev) <= H:
            raise ValueError('Failed exact obligation: 3 ** (K - 1 - prev) <= H')
        if indices:
            if not 3 ** (K - 1) < H * (2 * R) ** len(indices):
                raise ValueError('Failed exact obligation: 3 ** (K - 1) < H * (2 * R) ** len(indices)')
        elif not 3 ** (K - 1) <= H:
            raise ValueError('Failed exact obligation: 3 ** (K - 1) <= H')
        if not H < W * A ** 14:
            raise ValueError('Failed exact obligation: H < W * A ** 14')
        if not 3 ** (K - 1) < (8 * W * A ** 14) ** (len(indices) + 1):
            raise ValueError('Failed exact obligation: 3 ** (K - 1) < (8 * W * A ** 14) ** (len(indices) + 1)')
        rows.append(dict(A=A, K=K, h=row['h'], offset=d, W=W, Q=Q, s=len(indices), original_denominator=F(row['n']).denominator, transformed_denominator=F(row['Q']).denominator))
    left, right = rows[-2:]
    if not math.lcm(left['transformed_denominator'], right['transformed_denominator']) == left['original_denominator']:
        raise ValueError("Failed exact obligation: math.lcm(left['transformed_denominator'], right['transformed_denominator']) == left['original_denominator']")
    print(json.dumps(rows, indent=2), flush=True)
    return rows

def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
