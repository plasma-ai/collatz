"""Exact reader quotients, length-mixture counterexample, reset crossing and bounded-killed tail tests."""
from checking import require, OUTPUT
from collections import Counter, deque
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys
import numpy as np
from group_words import analyse, compose, gen_group
from wall_words import wall_constants

def inv(p):
    ans = [0] * len(p)
    for i, j in enumerate(p):
        ans[j] = i
    return tuple(ans)

def power(p, k):
    if k < 0:
        return power(inv(p), -k)
    out = tuple(range(len(p)))
    while k:
        if k & 1:
            out = compose(out, p)
        p = compose(p, p)
        k //= 2
    return out

def quotient_check(label, gens):
    elems, idx = gen_group(gens)
    identity = elems[0]
    u, v = gens
    t = compose(inv(v), u)
    rel = compose(compose(compose(inv(u), t), u), power(t, -2))
    conjugates = [compose(compose(inv(g), rel), g) for g in elems]
    normal = {identity}
    todo = deque([identity])
    while todo:
        g = todo.popleft()
        for s in conjugates:
            h = compose(g, s)
            if h not in normal:
                normal.add(h)
                todo.append(h)

    def same_coset(x, y):
        return compose(x, inv(y)) in normal

    def qorder(g):
        k, x = (1, g)
        while x not in normal:
            x = compose(x, g)
            k += 1
        return k
    r, p = (qorder(t), qorder(u))
    require(r % 2 == 1 and len(elems) == len(normal) * r * p, 'r % 2 == 1 and len(elems) == len(normal) * r * p')
    require(pow(2, p, r) == 1 % r, 'pow(2, p, r) == 1 % r')
    for length in range(9):
        for bits in product((0, 1), repeat=length):
            g, value = (identity, 0)
            for b in bits:
                g = compose(g, gens[b])
                value = 2 * value + b
            target = compose(power(u, length), power(t, -value))
            require(same_coset(g, target), 'same_coset(g, target)')
    return dict(label=label, group=len(elems), kernel=len(normal), reader_r=r, length_p=p, checked_words=511)

def small():
    t, c = ((1, 0, 2), (1, 2, 0))
    a0 = tuple((2 * x % 9 for x in range(9)))
    a1 = tuple(((2 * x + 1) % 9 for x in range(9)))
    cases = [('S3', [t, c]), ('length parity', [(1, 0), (1, 0)]), ('Aff9', [a0, a1]), ('S3 x Aff9', [t + tuple((3 + x for x in a0)), c + tuple((3 + x for x in a1))]), ('S3 x length parity', [(1, 0, 2, 4, 3), (1, 2, 0, 4, 3)]), ('S4 hidden reader', [(1, 0, 2, 3), (1, 2, 3, 0)]), ('S4 no reader', [(1, 2, 0, 3), (1, 2, 3, 0)])]
    out = {'quotients': [quotient_check(lab, gs) for lab, gs in cases]}
    values = range(2 ** 12, 2 ** 13 + 2 ** 10, 2)
    counts = Counter((x.bit_length() % 2 for x in values))
    require(sorted(counts.values()) == [512, 2048], 'sorted(counts.values()) == [512, 2048]')
    out['length_mixture'] = {str(k): str(Fraction(v, len(values))) for k, v in sorted(counts.items())}
    reset = [np.array([[1, 1], [0, 0]], dtype=object), np.array([[0, 0], [1, 1]], dtype=object)]
    perms = []
    for perm in (t, c):
        mat = np.zeros((3, 3), dtype=object)
        for i, j in enumerate(perm):
            mat[i, j] = 1
        perms.append(mat)
    crossing = [np.array([[1, 2, 0], [0, 1, 3]], dtype=object), np.array([[2, 0, 1], [1, 1, 0]], dtype=object)]
    mats = []
    for e in (0, 1):
        mat = np.zeros((5, 5), dtype=object)
        mat[:2, :2], mat[:2, 2:], mat[2:, 2:] = (reset[e], crossing[e], perms[e])
        mats.append(mat)
    checked = 0
    for length in range(1, 9):
        for rest in product((0, 1), repeat=length - 1):
            bits = (1,) + rest
            full = np.eye(5, dtype=object)
            for e in bits:
                full = full @ mats[e]
            rhs = np.zeros((2, 3), dtype=object)
            for j, e in enumerate(bits):
                suffix = np.eye(3, dtype=object)
                for b in bits[j + 1:]:
                    suffix = suffix @ perms[b]
                left = np.eye(2, dtype=object) if j == 0 else reset[1]
                rhs += left @ crossing[e] @ suffix
            require(np.array_equal(rhs, full[:2, 2:]), 'np.array_equal(rhs, full[:2, 2:])')
            checked += 1
    out['reset_crossing_words'] = checked
    _, k, m, b, D = wall_constants(8)
    p9 = -b * pow(D, -1, 9) % 9
    residues, x = ([], p9)
    sigma = '110' * 8 + '10'
    for e in sigma:
        residues.append(x)
        x = (3 * x + 1 if e == '1' else x) * 5 % 9
    require(x == p9, 'x == p9')
    out['K8_mod9'] = {'endpoint': p9, 'phase_residues': sorted(set(residues)), 'all_phases': residues}
    centers = []
    for zeros in range(6):
        K = max(2, 6 * zeros + 2)
        aa, bb, dd = (9 ** K, 5 * (9 ** K - 8 ** K), 9 ** K - 2 ** zeros * 8 ** K)
        require(dd > 0, 'dd > 0')
        residue = -bb * pow(dd, -1, 9) % 9
        require(residue == -5 * pow(2 ** zeros, -1, 9) % 9, 'residue == -5 * pow(2 ** zeros, -1, 9) % 9')
        centers.append(dict(extra_zeros=zeros, K=K, residue=residue, denominator=dd))
    out['unit_centers'] = centers
    return out

def make_tail(K, period):
    _, _, _, b, D = wall_constants(K)
    carry, pre = (-b, 0)
    while not -D < carry < 0:
        carry = (carry - (carry & 1) * D) // 2
        pre += 1
    start = carry
    data = bytearray(period)
    for i in range(period):
        digit = carry & 1
        data[period - 1 - i] = digit
        carry = (carry - digit * D) // 2
    require(carry == start, 'carry == start')
    return (np.frombuffer(data, dtype=np.uint8), pre)

def tail(K, period):
    word, pre = make_tail(K, period)
    _, k, m, b, D = wall_constants(K)
    log_lower = Fraction(5151, 250) if K == 6 else Fraction(26944, 1000)
    require((3 ** k) ** log_lower.denominator > 2 ** log_lower.numerator, '(3 ** k) ** log_lower.denominator > 2 ** log_lower.numerator')
    ones = np.flatnonzero(word)
    runs = np.diff(np.r_[ones, ones[0] + period]) - 1
    square_sum = int(np.dot(runs, runs))
    square_tail, square_top = (Fraction(square_sum, period), Fraction(3, 2))
    require(log_lower * square_top - m * square_tail > 0, 'log_lower * square_top - m * square_tail > 0')
    elems, idx = gen_group([(1, 0, 2), (1, 2, 0)])
    mul = np.array([[idx[compose(x, y)] for y in elems] for x in elems], dtype=np.uint8)
    dig = np.array([idx[1, 0, 2], idx[1, 2, 0]], dtype=np.uint8)
    pref = dig[word]
    shift = 1
    while shift < period:
        nxt = pref.copy()
        nxt[shift:] = mul[pref[:-shift], pref[shift:]]
        pref = nxt
        shift *= 2
    pi = int(pref[-1])
    order, state = (1, pi)
    while state:
        state = int(mul[state, pi])
        order += 1
    excl = np.empty_like(pref)
    excl[0], excl[1:] = (0, pref[:-1])
    groups_at_ones = excl[ones]
    counts = np.zeros((6, 2), dtype=np.int64)
    weighted = np.zeros((6, 2), dtype=np.int64)
    state = 0
    for _ in range(order):
        gg = mul[state, groups_at_ones]
        for g in range(6):
            for parity in (0, 1):
                chosen = runs[(gg == g) & (runs & 1 == parity)]
                counts[g, parity] += len(chosen)
                weighted[g, parity] += int(np.left_shift(np.int64(1), chosen).sum())
        state = int(mul[state, pi])
    require(state == 0, 'state == 0')
    total = order * period
    margins = []
    for g in range(6):
        for parity in (0, 1):
            top = Fraction(1, 18 if parity == 0 else 36)
            margins.append(log_lower * top - m * Fraction(int(counts[g, parity]), total))
    require(min(margins) > 0, 'min(margins) > 0')
    return dict(K=K, D=D, period=period, preperiod=pre, joint_period=total, square_sum=square_sum, square_top=str(square_top), square_tail=str(square_tail), square_margin_lower=str(log_lower * square_top - m * square_tail), run_histogram={str(x): int(y) for x, y in zip(*np.unique(runs, return_counts=True))}, bounded_killed_counts=counts.tolist(), bounded_killed_margin_lower=str(min(margins)), heavy_tail_weights=weighted.tolist(), heavy_top='diverges: 1/(24) per zero-run length, per prefix group')
