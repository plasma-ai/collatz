"""Primitive full-tape Hankel forms with exact assignment certificates."""

from math import gcd

from .arithmetic import integral_root, seed, step, valuation
from .bilateral import quadratic_word
from .checks import require

def determinant(matrix):
    if not matrix:
        return 1
    a = [row[:] for row in matrix]
    n, previous, sign = (len(a), 1, 1)
    for k in range(n - 1):
        pivot = next((i for i in range(k, n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = (a[pivot], a[k])
            sign = -sign
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * p - a[i][k] * a[k][j]
                require(numerator % previous == 0, 'numerator % previous == 0')
                a[i][j] = numerator // previous
            a[i][k] = 0
        previous = p
    return sign * a[-1][-1]

def assignment(cost):
    """Integer primal/dual assignment certificate, checked after solving."""
    n = len(cost)
    u, v, p, way = ([0] * (n + 1), [0] * (n + 1), [0] * (n + 1), [0] * (n + 1))
    for i in range(1, n + 1):
        p[0], j0 = (i, 0)
        mins, used = ([None] * (n + 1), [False] * (n + 1))
        while True:
            used[j0], i0 = (True, p[j0])
            delta, j1 = (None, None)
            for j in range(1, n + 1):
                if used[j]:
                    continue
                cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                if mins[j] is None or cur < mins[j]:
                    mins[j], way[j] = (cur, j0)
                if delta is None or mins[j] < delta:
                    delta, j1 = (mins[j], j)
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                elif mins[j] is not None:
                    mins[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
    matching = [None] * n
    for j in range(1, n + 1):
        matching[p[j] - 1] = j - 1
    require(sorted(matching) == list(range(n)), 'sorted(matching) == list(range(n))')
    require(all((u[i + 1] + v[j + 1] <= cost[i][j] for i in range(n) for j in range(n))), 'all((u[i + 1] + v[j + 1] <= cost[i][j] for i in range(n) for j in range(n)))')
    value = sum((cost[i][matching[i]] for i in range(n)))
    require(value == sum(u[1:]) + sum(v[1:]), 'value == sum(u[1:]) + sum(v[1:])')
    return (value, matching, u[1:], v[1:])

def form(word, s, actual_seed=None):
    end = 2 * s - 2
    depths = [next((j - i for j in range(i, len(word)) if not word[j])) if word[i] else 0 for i in range(end + 1)]
    o, odds = (0, [])
    for bit in word[:end]:
        odds.append(o)
        o += bit
    denominator = 3 ** o
    c = [(1 - bit) * 3 ** (o - odds[i]) for i, bit in enumerate(word[:end])]
    matrix = [[0] * s for _ in range(s)]
    for j in range(1, s):
        matrix[0][j] = c[j - 1]
        matrix[j][0] = c[j - 1]
    for i in range(1, s):
        for j in range(1, s):
            matrix[i][j] = 2 * c[i + j - 1] - c[i + j - 2]
    alpha = denominator * determinant([row[1:] for row in matrix[1:]])
    beta = determinant(matrix)
    content = gcd(alpha, beta)
    mu, match, u, v = assignment([[depths[i + j] for j in range(s)] for i in range(s)])
    out = {'s': s, 'endpoint_time': end, 'endpoint_depth': depths[-1], 'mu': mu, 'assignment': match, 'dual_rows': u, 'dual_columns': v}
    if not content:
        out['identically_zero'] = True
        return out
    a, b = (alpha // content, (alpha + beta) // content)
    precision = 2 * s - 2 + mu - valuation(content)
    height = abs(a) + abs(b)
    end_lookahead = max((i + depths[i] + 1 for i in range(end + 1)))
    realizer = actual_seed if actual_seed is not None else seed(word[:end_lookahead])
    value = a * realizer + b
    if precision >= 0:
        require(value % (1 << precision) == 0, 'value % (1 << precision) == 0')
    if actual_seed is not None and value:
        require(1 << max(precision, 0) <= max(actual_seed, 1) * height, '1 << max(precision, 0) <= max(actual_seed, 1) * height')
    if s <= 8:
        raw_h, cumulative = ([], 0)
        for i in range(end + 1):
            raw_h.append(denominator * (realizer + 1) + cumulative)
            if i < end:
                cumulative += (1 << i) * c[i]
        raw_det = determinant([[raw_h[i + j] for j in range(s)] for i in range(s)])
        require(raw_det == (1 << (s - 1) * (s - 2)) * (alpha * (realizer + 1) + beta), 'raw_det == (1 << (s - 1) * (s - 2)) * (alpha * (realizer + 1) + beta)')
    out.update(pair=[a, b], precision=precision, content_v2=valuation(content), height_bits=height.bit_length(), quality_strict_lower_bound=precision - height.bit_length(), positive_integer_root=integral_root(a, b), value_zero_at_test_realizer=value == 0, test_realizer=realizer, lookahead=end_lookahead)
    return out

def control_cycles():
    all_results = []
    for a, b, initial, period in ((3, -1, 5, 3), (5, 1, 1, 5)):
        x, bits, zs = (initial, [], [])
        for _ in range(32):
            bits.append(x % 2)
            zs.append((a - 2) * x + b)
            x = step(x, a, b)
        require(all((z != 0 for z in zs)), 'all((z != 0 for z in zs))')
        odds, o = ([], 0)
        for bit in bits:
            odds.append(o)
            o += bit
        results = []
        for s in range(2, 13):
            end = 2 * s - 2
            total = odds[end]
            denominator = a ** total
            c = [(1 - bits[i]) * a ** (total - odds[i]) for i in range(end)]
            reduced = [[0] * s for _ in range(s)]
            reduced[0][0] = denominator * zs[0]
            for j in range(1, s):
                reduced[0][j] = reduced[j][0] = b * c[j - 1]
            for i in range(1, s):
                for j in range(1, s):
                    reduced[i][j] = b * (2 * c[i + j - 1] - c[i + j - 2])
            hs = [(1 << i) * a ** (total - odds[i]) * zs[i] for i in range(end + 1)]
            raw = determinant([[hs[i + j] for j in range(s)] for i in range(s)])
            rr = determinant(reduced)
            require(raw == (1 << (s - 1) * (s - 2)) * rr, 'raw == (1 << (s - 1) * (s - 2)) * rr')
            mu, _, _, _ = assignment([[valuation(zs[i + j]) for j in range(s)] for i in range(s)])
            if rr:
                require(valuation(rr) >= 2 * s - 2 + mu, 'valuation(rr) >= 2 * s - 2 + mu')
            if s > period:
                require(raw == 0, 'raw == 0')
            results.append({'s': s, 'mu': mu, 'determinant_zero': raw == 0})
        all_results.append({'a': a, 'b': b, 'seed': initial, 'period': period, 'checks': results})
    return all_results
