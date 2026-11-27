"""Exact native Bezout-basis, primitive Hankel-row and determinant-transport checks."""
from util.guard import require
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, log2
from random import Random
from util.boundary_checks import bmap, determinant, product_int, short_chain, val
WITNESSES = []

def egcd(a, b):
    old_r, r, old_s, s, old_t, t = (a, b, 1, 0, 0, 1)
    while r:
        q = old_r // r
        old_r, r = (r, old_r - q * r)
        old_s, s = (s, old_s - q * s)
        old_t, t = (t, old_t - q * t)
    return (old_r, old_s, old_t)

def bezout(a, b):
    """Small l1 Bezout pair, both coefficients nonzero for independence."""
    g, x, y = egcd(a, b)
    require(g == 1, 'bezout: g == 1')
    mid = -x // b
    candidates = [(x + j * b, y - j * a) for j in range(mid - 3, mid + 4)]
    x, y = min((p for p in candidates if p[0] and p[1]), key=lambda p: (abs(p[0]) + abs(p[1]), abs(p[1]), abs(p[0])))
    require(a * x + b * y == 1, 'bezout: a * x + b * y == 1')
    return (x, y)

def gcd_basis(U):
    """R_(i,l)=gcd(U_i,...,U_(i+l)), with all coefficient rows kept."""
    h = len(U)
    rows = [[int(i == j) for j in range(h)] for i in range(h)]
    values = list(U)
    basis = [rows[0]]
    target = [values[0]]
    for length in range(1, h):
        new_rows, new_values = ([], [])
        for i in range(h - length):
            g = gcd(values[i], values[i + 1])
            a, b = (values[i] // g, values[i + 1] // g)
            x, y = bezout(a, b)
            row = [x * u + y * v for u, v in zip(rows[i], rows[i + 1])]
            require(sum((c * u for c, u in zip(row, U))) == g, 'gcd_basis: sum((c * u for c, u in zip(row, U))) == g')
            new_rows.append(row)
            new_values.append(g)
        rows, values = (new_rows, new_values)
        basis.append(rows[0])
        target.append(values[0])
    require(all((basis[i][i] != 0 for i in range(h))), 'gcd_basis: all((basis[i][i] != 0 for i in range(h)))')
    require(determinant(basis) == product_int((basis[i][i] for i in range(h))), 'gcd_basis: determinant(basis) == product_int((basis[i][i] for i in range(h)))')
    return (basis, target)

def word(kind, h):
    if kind == 'all2':
        return [2] * h
    if kind == 'all3':
        return [3] * h
    if kind == 'alternating':
        return [2 + i % 2 for i in range(h)]
    if kind == 'thue_morse':
        return [2 + i.bit_count() % 2 for i in range(h)]
    raise ValueError(kind)

def native(ks):
    """Positive source for h e=1 transitions and final exact k guard."""
    h = len(ks) - 1
    a = 0
    U = []
    for j in range(h):
        U.append(2 ** a * 3 ** sum(ks[j + 1:h]))
        a += 1 + ks[j + 1]
    K = sum(ks[:h])
    modulus = 2 ** (a + 1)
    V = (2 ** a - sum(U)) * pow(3, -K, modulus) % modulus
    require(V > 0 and V & 1, 'native: V > 0 and V & 1')
    n0 = 2 ** ks[0] * V - 1
    n = n0
    for k in ks[:h]:
        n = bmap(n, k)
    require(val(n + 1, 2) == ks[-1], 'native: val(n + 1, 2) == ks[-1]')
    require(3 ** K * V + sum(U) == 2 ** a * ((n + 1) // 2 ** ks[-1]), 'native: 3 ** K * V + sum(U) == 2 ** a * ((n + 1) // 2 ** ks[-1])')
    return (n0, V, U, a, K)

def joint_height(B):
    h = len(B)
    d = h + 1
    coords = [tuple((int(i == j) for i in range(d))) for j in range(d)]
    rows = sorted(set(coords + [tuple([1] * d)] + [tuple([0] + row) for row in B]))
    return (max((abs(determinant(choice)) for choice in combinations(rows, d))), len(rows))

def logq(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)

def varied_basis_tests():
    for p in (9, 27):
        for q in (8, 16):
            x, y = bezout(p, q)
    for h in (4, 8, 16, 32, 64):
        for kind in ('all2', 'all3', 'alternating', 'thue_morse'):
            ks = word(kind, h + 1)
            n0, V, U, D, K = native(ks)
            B, R = gcd_basis(U)
            require(R == [3 ** sum(ks[j + 1:h]) for j in range(h)], 'varied_basis_tests: R == [3 ** sum(ks[j + 1:h]) for j in range(h)]')
            gain = product_int(U) // product_int(R)
            require(gain * product_int(R) == product_int(U), 'varied_basis_tests: gain * product_int(R) == product_int(U)')
            require(gain == 2 ** sum((sum((1 + k for k in ks[1:j + 1])) for j in range(h))), 'varied_basis_tests: gain == 2 ** sum((sum((1 + k for k in ks[1:j + 1])) for j in range(h)))')
            norms = product_int((sum((abs(c) for c in row)) for row in B))
            det = abs(product_int((B[i][i] for i in range(h))))
            require(all((sum((abs(c) for c in row)) <= 13 ** i for i, row in enumerate(B))), 'varied_basis_tests: all((sum((abs(c) for c in row)) <= 13 ** i for i, row in enumerate(B)))')
            d, Rcount = (h + 1, 2 * h + 1)
            Hbound = d * 13 ** (h * (h - 1) // 2)
            Y = 3 ** K * V
            require(Y ** Rcount > Hbound, 'varied_basis_tests: Y ** Rcount > Hbound')
            w = V // 3 ** val(V, 3)
            P = F(w, 2 ** D * gain)
            if h >= 8:
                require(P * d ** d < 1, 'varied_basis_tests: P * d ** d < 1')
            require(gcd(U[0], U[-1]) == 1, 'varied_basis_tests: gcd(U[0], U[-1]) == 1')
            C = sum(U)
            require(0 < C < 3 ** K, 'varied_basis_tests: 0 < C < 3 ** K')
            require(C % 2 and C % 3, 'varied_basis_tests: C % 2 and C % 3')
            require(Y + C == 2 ** D * ((bmap_chain(n0, ks[:h]) + 1) // 2 ** ks[-1]), 'varied_basis_tests: Y + C == 2 ** D * ((bmap_chain(n0, ks[:h]) + 1) // 2 ** ks[-1])')
            descended_P = F(w, 2 ** D)
            require(descended_P == P * gain, 'varied_basis_tests: descended_P == P * gain')
            require((F(V * V, 1) / descended_P) ** 3 > (3 ** K) ** 2, 'varied_basis_tests: (F(V * V, 1) / descended_P) ** 3 > (3 ** K) ** 2')
    for h in range(2, 7):
        for kind in ('all2', 'all3', 'alternating', 'thue_morse'):
            _, _, U, _, _ = native(word(kind, h + 1))
            B, R = gcd_basis(U)
            H, count = joint_height(B)
            det = abs(determinant(B))
            require(H >= det >= 1, 'varied_basis_tests: H >= det >= 1')
            require(H <= (h + 1) * 13 ** (h * (h - 1) // 2),
                    'enumerated joint height obeys the paid bound')
            if kind == 'all3' and h == 6:
                require((H, det) == (72734375000, 30517578125),
                        'nonunimodular joint-height calibration')

def bmap_chain(n, ks):
    for k in ks:
        n = bmap(n, k)
    return n

def exhaustive_native_tests():
    count, min_ratio, witness = (0, None, None)
    for h in range(2, 10):
        for middle in product((2, 3), repeat=h - 1):
            ks = [2, *middle, 2]
            _, V, U, D, K = native(ks)
            B, R = gcd_basis(U)
            gain = F(product_int(U), product_int(R))
            price = product_int((sum((abs(c) for c in row)) for row in B))
            ratio = gain / price
            if min_ratio is None or ratio < min_ratio:
                min_ratio, witness = (ratio, tuple(middle))
            require(gain.denominator == 1 and gain > 1, 'exhaustive_native_tests: gain.denominator == 1 and gain > 1')
            require(all((sum((abs(c) for c in row)) <= 13 ** i for i, row in enumerate(B))), 'exhaustive_native_tests: all((sum((abs(c) for c in row)) <= 13 ** i for i, row in enumerate(B)))')
            require((3 ** K * V) ** (2 * h + 1) > (h + 1) * 13 ** (h * (h - 1) // 2), 'exhaustive_native_tests: (3 ** K * V) ** (2 * h + 1) > (h + 1) * 13 ** (h * (h - 1) // 2)')
            count += 1
    require(count == 510, "all binary interiors of lengths one through eight")

def actual_bursts(n0, h, q=3, sign=1):
    n, ks, es, vs = (n0, [], [], [])
    for _ in range(h + 1):
        y = (q - 2) * n + sign
        require(n > 0 and n % 2 and (y > 0), 'actual_bursts: n > 0 and n % 2 and (y > 0)')
        k = val(y, 2)
        v = y // 2 ** k
        z = n
        for _ in range(k):
            require(z % 2, 'actual_bursts: z % 2')
            z = (q * z + sign) // 2
        require(z > 0 and z % 2 == 0, 'actual_bursts: z > 0 and z % 2 == 0')
        e = val(z, 2)
        z //= 2 ** e
        require(z % 2, 'actual_bursts: z % 2')
        ks.append(k)
        es.append(e)
        vs.append(v)
        n = z
    K = sum(ks[:h])
    X, U, a = (q ** K * vs[0], [], 0)
    for j in range(h):
        U.append((2 ** es[j] - 1) * 2 ** a * q ** sum(ks[j + 1:h]))
        a += es[j] + ks[j + 1]
        require(val(X + sign * sum(U), 2) == a, 'actual_bursts: val(X + sign * sum(U), 2) == a')
    require(X + sign * sum(U) == 2 ** a * vs[h], 'actual_bursts: X + sign * sum(U) == 2 ** a * vs[h]')
    return (X, U, a, K, vs, ks, es)

def product_of_forms(X, U, B, prime=3, sign=1):
    g = X
    for u in U:
        g = gcd(g, u)
    z = [X // g] + [sign * u // g for u in U]
    inf = [z[0]] + [sum((c * u for c, u in zip(row, z[1:]))) for row in B]
    two = [sum(z)] + z[1:]
    other = z
    require(all(inf) and all(two) and all(other), 'product_of_forms: all(inf) and all(two) and all(other)')
    P = F(product_int((abs(v) for v in inf)), 2 ** sum((val(v, 2) for v in two)) * prime ** sum((val(v, prime) for v in other)))
    return (P, max((abs(v) for v in inf)), g)

def arbitrary_conductor_tests():
    examples = [(n, n, f'actual source {n}') for n in (27, 2 ** 40 - 1, 2 ** 101 - 1, 3 ** 60 + 2)]
    for r in (3, 5, 10):
        source, boundary = short_chain(r)
        examples.append((source, source, f'L5198 r={r} original'))
        examples.append((source, boundary, f'L5198 r={r} boundary clock86'))
    for source, boundary, label in examples:
        h = 12
        X, U, D, K, vs, ks, es = actual_bursts(boundary, h)
        B, values = gcd_basis(U)
        P, M, g = product_of_forms(X, U, B)
        d = h + 1
        Hbound = d * product_int((sum((abs(c) for c in row)) for row in B))
        Rcount = 2 * h + 2
        gain = F(product_int(U), product_int(values))
        q_height_pass = F(M ** (d * Rcount), 1) / P ** Rcount > Hbound ** d
        dimension_pass = P * d ** d < 1
        require(q_height_pass and dimension_pass, "arbitrary native conductor entry thresholds")
    for q, sign, n0 in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        for h in (4, 16):
            X, U, D, K, vs, ks, es = actual_bursts(n0, h, q, sign)
            B, values = gcd_basis(U)
            P, M, g = product_of_forms(X, U, B, q, sign)
            gain = F(product_int(U), product_int(values))
            Hbound = (h + 1) * product_int((sum((abs(c) for c in row)) for row in B))
            Rcount = 2 * h + 2
            require(P * (h + 1) ** (h + 1) < 1, 'arbitrary_conductor_tests: P * (h + 1) ** (h + 1) < 1')
            require(F(M ** ((h + 1) * Rcount), 1) / P ** Rcount > Hbound ** (h + 1), 'arbitrary_conductor_tests: F(M ** ((h + 1) * Rcount), 1) / P ** Rcount > Hbound ** (h + 1)')

def rational_det(rows):
    a = [[F(v) for v in row] for row in rows]
    out = F(1)
    for i in range(len(a)):
        pivot = next((j for j in range(i, len(a)) if a[j][i]), None)
        if pivot is None:
            return F(0)
        if pivot != i:
            a[i], a[pivot] = (a[pivot], a[i])
            out = -out
        out *= a[i][i]
        for j in range(i + 1, len(a)):
            z = a[j][i] / a[i][i]
            for k in range(i + 1, len(a)):
                a[j][k] -= z * a[i][k]
    return out

def min_assignment_dp(cost):
    r = len(cost)
    dp = {0: 0}
    for i in range(r):
        nxt = {}
        for mask, old in dp.items():
            for j in range(r):
                if not mask >> j & 1:
                    key, value = (mask | 1 << j, old + cost[i][j])
                    if key not in nxt or value < nxt[key]:
                        nxt[key] = value
        dp = nxt
    return dp[(1 << r) - 1]

def min_assignment(cost):
    """Integer Hungarian algorithm; cross-checked by subset DP at small size."""
    n = len(cost)
    u, v, p, way = ([0] * (n + 1) for _ in range(4))
    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv, used = ([None] * (n + 1), [False] * (n + 1))
        while True:
            used[j0] = True
            i0, delta, j1 = (p[j0], None, None)
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if minv[j] is None or cur < minv[j]:
                        minv[j], way[j] = (cur, j0)
                    if delta is None or minv[j] < delta:
                        delta, j1 = (minv[j], j)
            for j in range(n + 1):
                if used[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                elif minv[j] is not None:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0], j0 = (p[j1], j1)
            if j0 == 0:
                break
    result = -v[0]
    require(result == sum((cost[p[j] - 1][j - 1] for j in range(1, n + 1))), 'min_assignment: result == sum((cost[p[j] - 1][j - 1] for j in range(1, n + 1)))')
    if n <= 6:
        require(result == min_assignment_dp(cost), 'min_assignment: result == min_assignment_dp(cost)')
    return result

def hankel_rows(n0, h, q=3, sign=1):
    _, _, _, _, vs, ks, es = actual_bursts(n0, h, q, sign)
    qq, aa, KK = ([F(0)], [0], [0])
    for t in range(h):
        KK.append(KK[-1] + ks[t])
        qq.append(qq[-1] + F(sign * (2 ** es[t] - 1) * 2 ** aa[-1], q ** KK[-1]))
        aa.append(aa[-1] + es[t] + ks[t + 1])
        require(vs[0] + qq[-1] == F(2 ** aa[-1] * vs[t + 1], q ** KK[-1]), 'hankel_rows: vs[0] + qq[-1] == F(2 ** aa[-1] * vs[t + 1], q ** KK[-1])')
    return (qq, aa, KK, vs[0], ks[0])

def hankel_test(n0, label, ranks, q=3, sign=1):
    qq, aa, KK, V, k0 = hankel_rows(n0, 2 * max(ranks) - 2, q, sign)
    qualities = {}
    for r in ranks:
        B = rational_det([[qq[i + j] for j in range(r)] for i in range(r)])
        A = rational_det([[1 + qq[i + j] for j in range(r)] for i in range(r)]) - B
        require(rational_det([[2 + qq[i + j] for j in range(r)] for i in range(r)]) == 2 * A + B, 'hankel_test: rational_det([[2 + qq[i + j] for j in range(r)] for i in range(r)]) == 2 * A + B')
        actual = rational_det([[V + qq[i + j] for j in range(r)] for i in range(r)])
        require(actual == A * V + B, 'hankel_test: actual == A * V + B')
        if A == B == 0:
            continue
        den = lcm(A.denominator, B.denominator)
        a, b = (int(A * den), int(B * den))
        content = gcd(abs(a), abs(b))
        a, b = (a // content, b // content)
        an, bn = (a * (q - 2), a * sign + 2 ** k0 * b)
        orig_content = gcd(abs(an), abs(bn))
        an, bn = (an // orig_content, bn // orig_content)
        evaluation = an * n0 + bn
        nu = min_assignment([[aa[i + j] for j in range(r)] for i in range(r)])
        lower = nu - val(content, 2) + k0 - val(orig_content, 2)
        if evaluation == 0:
            continue
        actual_precision = val(evaluation, 2)
        require(actual_precision >= lower, 'hankel_test: actual_precision >= lower')
        row_height = abs(an) + abs(bn)
        quality = F(2 ** actual_precision, row_height)
        require(quality <= n0, 'hankel_test: quality <= n0')
        qualities[r] = quality
        WITNESSES.append({'label': label, 'source': n0, 'multiplier': q, 'sign': sign, 'rank': r, 'source_row': [an, bn], 'source_cofactor': V, 'initial_k': k0, 'precision': actual_precision, 'lower_precision': lower, 'height': row_height, 'denominator': den, 'content': content, 'original_content': orig_content})
        gain = actual_precision - log2(row_height)
    return qualities

def source_hankel_tests():
    for kind in ('all2', 'all3', 'alternating', 'thue_morse'):
        n0, _, _, _, _ = native(word(kind, 31))
        hankel_test(n0, 'one native ' + kind, (2, 3, 4, 6, 8, 10))
    block_bits = ''.join((f'{j:0{width}b}' for width in range(1, 8) for j in range(2 ** width)))
    n0, _, _, _, _ = native([2 + int(bit) for bit in block_bits[:61]])
    hankel_test(n0, 'one native concatenated binary blocks', (2, 3, 4, 6, 8, 10, 12))
    for seed in (8175, 8176, 8177):
        rng = Random(seed)
        ks = [2 + rng.randrange(2) for _ in range(101)]
        n0, _, _, _, _ = native(ks)
        qualities = hankel_test(n0, 'one native pseudorandom seed=' + str(seed), (2, 4, 8, 12, 16, 20))
        if seed == 8175:
            require(qualities[12] > 2 ** 26, 'source_hankel_tests: qualities[12] > 2 ** 26')
            require(qualities[16] < 1 and qualities[20] < qualities[16], 'source_hankel_tests: qualities[16] < 1 and qualities[20] < qualities[16]')
    for n0 in (27, 2 ** 40 - 1, 2 ** 101 - 1, 3 ** 60 + 2):
        hankel_test(n0, 'actual ' + str(n0), (2, 3, 4, 6, 8, 10))
    for r in (3, 5, 10):
        n0, _ = short_chain(r)
        hankel_test(n0, 'L5198 original r=' + str(r), (2, 4, 6, 8))
    for q, sign, n0 in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        hankel_test(n0, 'native control ' + str((q, sign, n0)), (2, 3, 4, 6), q, sign)

def fresh_hankel_tests():
    cases = [(27, 'actual27'), (2 ** 40 - 1, 'Mersenne40')]
    for seed in (8175, 8176, 8177):
        rng = Random(seed)
        n0, _, _, _, _ = native([2 + rng.randrange(2) for _ in range(101)])
        cases.append((n0, 'native seed ' + str(seed)))
    for n0, label in cases:
        qq, aa, _, V, k0 = hankel_rows(n0, 42)
        for end in (20, 30, 40):
            best, zero_poly, zero_eval = (None, 0, 0)
            for last in range(end - 3, end + 1):
                for r in range(2, 9):
                    shift = last - 2 * r + 2
                    if shift < 0:
                        continue
                    C = rational_det([[qq[shift + i + j] for j in range(r)] for i in range(r)])
                    A = rational_det([[1 + qq[shift + i + j] for j in range(r)] for i in range(r)]) - C
                    if not A and (not C):
                        zero_poly += 1
                        continue
                    den = lcm(A.denominator, C.denominator)
                    a, b = (int(A * den), int(C * den))
                    content = gcd(abs(a), abs(b))
                    a, b = (a // content, b // content)
                    an, bn = (a, a + 2 ** k0 * b)
                    original_content = gcd(abs(an), abs(bn))
                    an, bn = (an // original_content, bn // original_content)
                    value = an * n0 + bn
                    if not value:
                        zero_eval += 1
                        continue
                    precision = val(value, 2)
                    nu = min_assignment([[aa[shift + i + j] for j in range(r)] for i in range(r)])
                    require(precision >= nu - val(content, 2) + k0 - val(original_content, 2), 'fresh_hankel_tests: precision >= nu - val(content, 2) + k0 - val(original_content, 2)')
                    quality = F(2 ** precision, abs(an) + abs(bn))
                    require(quality <= n0, 'fresh_hankel_tests: quality <= n0')
                    if best is None or quality > best[0]:
                        best = (quality, shift, r, precision, abs(an) + abs(bn))
            if n0 == 27 and end in (30, 40):
                require(best is None, 'post-cycle finite bank has no nonzero source evaluation')
            elif n0 == 2 ** 40 - 1:
                lower_bits = {20: 9, 30: 10, 40: 6}[end]
                require(best is not None and 2 ** lower_bits < best[0] < 2 ** (lower_bits + 1),
                        'Mersenne shifted bank pays the original coefficients')

def determinant_transport_tests():

    def poly_times(x, y):
        return (x[0] * y[0], x[0] * y[1] + x[1] * y[0], x[1] * y[1])
    sources = [(3, 1, 27), (3, 1, 2 ** 40 - 1), (3, -1, 5), (5, 1, 13)]
    for seed in (8175, 8176, 8177):
        rng = Random(seed)
        n0, _, _, _, _ = native([2 + rng.randrange(2) for _ in range(101)])
        sources.append((3, 1, n0))
    total, primitive_failures, first_primitive_failure = (0, 0, None)
    for q, sign, n0 in sources:
        qq, aa, _, V, k0 = hankel_rows(n0, 20, q, sign)
        cache = {}
        for r in range(1, 8):
            for shift in range(6):
                B = rational_det([[qq[shift + i + j] for j in range(r)] for i in range(r)])
                A = rational_det([[1 + qq[shift + i + j] for j in range(r)] for i in range(r)]) - B
                cache[r, shift] = (B, A)
        for r in range(2, 7):
            for shift in range(4):
                left = poly_times(cache[r + 1, shift], cache[r - 1, shift + 2])
                first = poly_times(cache[r, shift], cache[r, shift + 2])
                second = poly_times(cache[r, shift + 1], cache[r, shift + 1])
                require(left == tuple((x - y for x, y in zip(first, second))), 'determinant_transport_tests: left == tuple((x - y for x, y in zip(first, second)))')
                require(sum((c * V ** i for i, c in enumerate(left))) == sum(((x - y) * V ** i for i, (x, y) in enumerate(zip(first, second)))), 'determinant_transport_tests: sum((c * V ** i for i, c in enumerate(left))) == sum(((x - y) * V ** i for i, (x, y) in enumerate(zip(first, second))))')

                def prim(pair):
                    den = lcm(pair[0].denominator, pair[1].denominator)
                    bb, aa = (int(pair[0] * den), int(pair[1] * den))
                    g = gcd(abs(aa), abs(bb))
                    return (bb // g, aa // g) if g else (0, 0)
                pairs = [cache[r + 1, shift], cache[r - 1, shift + 2], cache[r, shift], cache[r, shift + 2], cache[r, shift + 1]]
                pp = list(map(prim, pairs))
                primitive_left = poly_times(pp[0], pp[1])
                primitive_first = poly_times(pp[2], pp[3])
                primitive_second = poly_times(pp[4], pp[4])
                if primitive_left != tuple((x - y for x, y in zip(primitive_first, primitive_second))):
                    primitive_failures += 1
                    if first_primitive_failure is None:
                        first_primitive_failure = (q, sign, n0, r, shift, pp)
                total += 1
    require(total == 140 and primitive_failures == 69, "full and primitive transport coverage")
    require(first_primitive_failure == (3, 1, 27, 2, 0, [(7643, 10611), (307, 2187), (-27, -179), (-1075, -2187), (17, 729)]), "explicit primitive transport counterexample")
    require(primitive_failures > 0, 'determinant_transport_tests: primitive_failures > 0')

def hadamard_boundary_tests():
    for k in (2, 3):
        r = 128
        margin = F(2 ** ((2 * k + 2) * (r - 1)), 3 ** (k * (r - 1)) * r ** (r // 2))
        require(margin < 1, 'hadamard_boundary_tests: margin < 1')
