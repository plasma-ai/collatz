"""Exact small tests for the probabilistic-barrier repair; no global supplier claim."""
from checks import require, SPARSE_WORD, load
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json

def strip(n):
    n = abs(n)
    require(n, 'n')
    n >>= (n & -n).bit_length() - 1
    while n % 3 == 0:
        n //= 3
    return n

def norm(x):
    x = F(x)
    require(x, 'x')
    return F(strip(x.numerator), strip(x.denominator))

def val(x, p):
    if not x:
        return None
    x = F(x)

    def iv(n):
        n = abs(n)
        ans = 0
        while n % p == 0:
            n //= p
            ans += 1
        return ans
    return iv(x.numerator) - iv(x.denominator)

def source(w, q=3, c=1):
    E = S = 0
    for a in w:
        S = q * S + (1 << E)
        E += a
    D = (1 << E) - q ** len(w)
    require(D, 'D')
    x = F(c * S, D)
    xs = []
    for a in w:
        xs.append(x)
        require(x.numerator & 1 and x.denominator & 1, 'x.numerator & 1 and x.denominator & 1')
        y = (q * x + c) / (1 << a)
        require(val(q * x + c, 2) == a, 'val(q * x + c, 2) == a')
        x = y
    require(x == xs[0], 'x == xs[0]')
    return xs

def fl2(x):
    require(x > 0, 'x > 0')
    a, b = (x.numerator, x.denominator)
    h = a.bit_length() - b.bit_length()
    if h >= 0:
        if a < b << h:
            h -= 1
    elif a << -h < b:
        h -= 1
    return h

def pow2(h):
    return F(1 << h) if h >= 0 else F(1, 1 << -h)

def forwards(w, i, j):
    s = 0
    for t in range(len(w)):
        a, b = (w[(i + t) % len(w)], w[(j + t) % len(w)])
        if a != b:
            return s + min(a, b)
        s += a
    return None

def pair_tails():
    checks = 0
    table = []
    K = 10
    for j in (1, 2, 3, 5):
        hist = Counter()
        two = Counter()
        two_nonzero = Counter()
        biased_three = Counter()
        biased_two_nonzero = Counter()
        for w in product((1, 2), repeat=K):
            xs = source(w)
            delta = xs[0] - xs[j]
            require(val(delta, 2) == forwards(w, 0, j), 'val(delta, 2) == forwards(w, 0, j)')
            v3 = val(delta, 3)
            v2 = val(delta, 2)
            weight = 4 ** w.count(1)
            for n in range(1, K - j + 1):
                if v3 is None or v3 >= n:
                    hist[n] += 1
                    biased_three[n] += weight
            for m in range(1, 2 * K + 1):
                if v2 is None or v2 >= m:
                    two[m] += 1
                if v2 is not None and v2 >= m:
                    two_nonzero[m] += 1
                    biased_two_nonzero[m] += weight
            checks += 1
        for n, count in hist.items():
            require(count <= 2 ** (K - n), 'count <= 2 ** (K - n)')
            require(biased_three[n] <= 4 ** n * 5 ** (K - n), 'biased_three[n] <= 4 ** n * 5 ** (K - n)')
        for m, count in two.items():
            L = max(0, (m + 1) // 2 - 1)
            require(count * count * (1 << L) <= 1 << 2 * K, 'count * count * (1 << L) <= 1 << 2 * K')
        for m in range(1, 2 * K + 1):
            L = max(0, (m + 1) // 2 - 1)
            if L >= K - gcd(K, j):
                require(two_nonzero[m] == biased_two_nonzero[m] == 0, 'two_nonzero[m] == biased_two_nonzero[m] == 0')
            else:
                require(two_nonzero[m] <= 2 ** (K - L), 'two_nonzero[m] <= 2 ** (K - L)')
                require(biased_two_nonzero[m] <= 4 ** L * 5 ** (K - L), 'biased_two_nonzero[m] <= 4 ** L * 5 ** (K - L)')
        table.append(dict(j=j, three_tail=dict(hist), two_tail=dict(two)))
    return dict(words_checked=checks, rows=table)

def balanced_height_occupancy():
    K, E = (306, 485)
    w = [(i + 1) * E // K - i * E // K for i in range(K)]
    xs = source(w)
    hs = [fl2(x) for x in xs]
    counts = dict(Counter(hs))
    require(gcd(K, E) == 1 and min(xs) > 1, 'gcd(K, E) == 1 and min(xs) > 1')
    require(max(counts.values()) >= K // 3, 'max(counts.values()) >= K // 3')
    anchor = next((i for i, h in enumerate(hs) if h == max(hs)))
    slopes = sorted((abs((x - xs[anchor]) / (pow2(-h) - pow2(-hs[anchor]))) for x, h in zip(xs, hs) if h != hs[anchor]))
    left = comparable = 0
    for right, s in enumerate(slopes):
        while 2 * slopes[left] < s:
            left += 1
        comparable = max(comparable, right - left + 1)
    return dict(K=K, E=E, minimum=float(min(xs)), heights=counts, slope_anchor=anchor, factor_two_comparable_slopes=comparable)

def separated_forms():
    K = 12
    recipes = [((0, 4, 8), (1, -2, 1)), ((0, 4, 8), (3, -5, 2)), ((0, 4, 8), (3, -1, -2)), ((0, 3, 6, 9), (18, -31, 16, -3))]
    rows = []
    words = [(w, source(w)) for w in product((1, 2), repeat=K)]
    for labels, cs in recipes:
        gap = min(((labels[(j + 1) % len(labels)] - labels[j]) % K for j in range(len(labels))))
        c2, c3, b2, b3 = (Counter(), Counter(), Counter(), Counter())
        for w, xs in words:
            z = sum((c * xs[i] for c, i in zip(cs, labels)))
            a, b = (val(z, 2), val(z, 3))
            weight = 4 ** w.count(1)
            for m in range(1, gap + 1):
                if a is None or a >= m:
                    c2[m] += 1
                    b2[m] += weight
                if b is None or b >= m:
                    c3[m] += 1
                    b3[m] += weight
        for m in range(1, gap + 1):
            L = (m - 1) // 2
            require(c2[m] <= 2 ** (K - L), 'c2[m] <= 2 ** (K - L)')
            require(b2[m] <= 4 ** L * 5 ** (K - L), 'b2[m] <= 4 ** L * 5 ** (K - L)')
            require(c3[m] <= 2 ** (K - m), 'c3[m] <= 2 ** (K - m)')
            require(b3[m] <= 4 ** m * 5 ** (K - m), 'b3[m] <= 4 ** m * 5 ** (K - m)')
        rows.append(dict(labels=labels, coefficients=cs, gap=gap, two_tail=dict(c2), three_tail=dict(c3)))
    return dict(words=len(words), forms=len(recipes), rows=rows)

def clustered_forms():
    K = 12
    recipes = [(((0, 1, 2),), (3, -5, 2)), (((0, 1, 2),), ((3 + 3 ** 8) // 2, -(5 + 3 ** 8) // 2, 1)), (((0, 1), (6, 7)), (18, -31, 16, -3)), (((0, 1), (6, 7)), (3, -2, -4, 3))]
    words = [(w, source(w)) for w in product((1, 2), repeat=K)]
    rows = []
    for clusters, coef_tuple in recipes:
        labels = [i for cl in clusters for i in cl]
        cs = dict(zip(labels, coef_tuple))
        internals = tuple((i for cl in clusters for i in range(cl[0], cl[-1])))
        gap = min(((clusters[(r + 1) % len(clusters)][0] - cl[-1]) % K for r, cl in enumerate(clusters)))
        free = K - len(internals)
        contexts = {}

        def content(w):
            vals = {}
            for p in (2, 3):
                As = []
                B = F(0)
                for cl in clusters:
                    Acl = Bcl = F(0)
                    aa, bb = (F(1), F(0))
                    if p == 3:
                        for i in range(cl[0], cl[-1] + 1):
                            Acl += cs.get(i, 0) * aa
                            Bcl += cs.get(i, 0) * bb
                            aa, bb = (3 * aa / (1 << w[i]), (3 * bb + 1) / (1 << w[i]))
                    else:
                        for i in range(cl[-1], cl[0] - 1, -1):
                            Acl += cs.get(i, 0) * aa
                            Bcl += cs.get(i, 0) * bb
                            if i > cl[0]:
                                aa, bb = ((1 << w[i - 1]) * aa / 3, ((1 << w[i - 1]) * bb - 1) / 3)
                    As.append(Acl)
                    B += Bcl
                values = [val(v, p) for v in As + [B] if v]
                if not values:
                    return None
                vals[p] = min(values)
            return vals
        formal_zeros = 0
        for w, xs in words:
            key = tuple((w[i] for i in internals))
            if key not in contexts:
                contexts[key] = dict(content=content(w), c2=Counter(), c3=Counter(), b2=Counter(), b3=Counter())
            row = contexts[key]
            z = sum((cs[i] * xs[i] for i in labels))
            if row['content'] is None:
                require(z == 0, 'z == 0')
                formal_zeros += 1
                continue
            v2, v3 = (val(z, 2), val(z, 3))
            weight = 4 ** sum((w[i] == 1 for i in range(K) if i not in internals))
            for m in range(1, gap + 1):
                if v2 is None or v2 - row['content'][2] >= m:
                    row['c2'][m] += 1
                    row['b2'][m] += weight
                if v3 is None or v3 - row['content'][3] >= m:
                    row['c3'][m] += 1
                    row['b3'][m] += weight
        for row in contexts.values():
            if row['content'] is None:
                continue
            for m in range(1, gap + 1):
                L = (m - 1) // 2
                require(row['c2'][m] <= 2 ** (free - L), "row['c2'][m] <= 2 ** (free - L)")
                require(row['b2'][m] <= 4 ** L * 5 ** (free - L), "row['b2'][m] <= 4 ** L * 5 ** (free - L)")
                require(row['c3'][m] <= 2 ** (free - m), "row['c3'][m] <= 2 ** (free - m)")
                require(row['b3'][m] <= 4 ** m * 5 ** (free - m), "row['b3'][m] <= 4 ** m * 5 ** (free - m)")
        rows.append(dict(clusters=clusters, coefficients=coef_tuple, gap=gap, contexts=len(contexts), formal_zero_words=formal_zeros, contents=[r['content'] for r in contexts.values()]))
    return dict(words=len(words), recipes=len(recipes), rows=rows)

def slope_factorization():
    checks = zeros = 0
    for w in product((1, 2, 3, 4), repeat=4):
        xs = source(w)
        if min(xs) <= 1:
            continue
        hs = [fl2(x) for x in xs]
        for i, j, k in ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)):
            if len({hs[i], hs[j], hs[k]}) != 3:
                continue
            top = max(hs[i], hs[j], hs[k])
            ls = {t: 1 << top - hs[t] for t in (i, j, k)}
            cs = [ls[j] - ls[k], ls[k] - ls[i], ls[i] - ls[j]]
            G = gcd(*cs)
            a, b = (abs(hs[i] - hs[j]), abs(hs[k] - hs[j]))
            require(G == (1 << gcd(a, b)) - 1, 'G == (1 << gcd(a, b)) - 1')
            z = sum((c * xs[t] for c, t in zip(cs, (i, j, k)))) / G
            diff = (xs[k] - xs[j]) / (ls[k] - ls[j]) - (xs[i] - xs[j]) / (ls[i] - ls[j])
            require((z == 0) == (diff == 0), '(z == 0) == (diff == 0)')
            if z:
                phi = F(strip((1 << a) - 1) * strip((1 << b) - 1), strip(G))
                require(norm(z) == phi * norm(diff), 'norm(z) == phi * norm(diff)')
            else:
                zeros += 1
            checks += 1
    for a, b in product(range(1, 41), repeat=2):
        phi = F(strip((1 << a) - 1) * strip((1 << b) - 1), strip((1 << gcd(a, b)) - 1))
        require(phi.denominator == 1, 'phi.denominator == 1')
        require((phi == 1) == (a in (1, 2) and b in (1, 2)), '(phi == 1) == (a in (1, 2) and b in (1, 2))')
    return dict(identities=checks, zeros=zeros, phi_cases=1600)

def height_permutation():
    wa = [1] * 50 + [1] * 20 + [2] * 20 + [1] * 57 + [2] * 159
    wb = [1] * 50 + [2] * 20 + [1] * 20 + [1] * 57 + [2] * 159
    require(len(wa) == len(wb) == 306 and sum(wa) == sum(wb) == 485, 'len(wa) == len(wb) == 306 and sum(wa) == sum(wb) == 485')
    xa, xb = (source(wa), source(wb))
    ha, hb = ([fl2(x) for x in xa], [fl2(x) for x in xb])
    require(min(xa) > 1 and min(xb) > 1, 'min(xa) > 1 and min(xb) > 1')
    require(abs(ha[70] - hb[70]) >= 19, 'abs(ha[70] - hb[70]) >= 19')
    phase_checks = 0
    for w, xs in ((wa, xa), (wb, xb)):
        E = sum(w)
        upper = F(1 << E, 3 ** len(w))
        s = 0
        for i, x in enumerate(xs):
            ratio = x * (1 << s) / (xs[0] * 3 ** i)
            require(1 <= ratio <= upper, '1 <= ratio <= upper')
            hi = fl2(x) - fl2(xs[0])
            base = (3 ** i).bit_length() - 1 - s
            require(hi in (base, base + 1, base + 2), 'hi in (base, base + 1, base + 2)')
            phase_checks += 1
            s += w[i]
    return dict(K=306, E=485, height_at_70=[ha[70], hb[70]], height_at_50=[ha[50], hb[50]], height_at_90=[ha[90], hb[90]], phase_checks=phase_checks)

def local_forms():
    forms = []
    for cs in product(range(-3, 4), repeat=5):
        if sum(cs) or not any(cs) or gcd(*cs) != 1:
            continue
        if next((c for c in cs if c)) < 0:
            continue
        forms.append(cs)
    require(len(forms) == 675, 'len(forms) == 675')
    return forms

def growing_buffer():
    W = [1, 1, 2, 1]
    aff = [(F(1), F(0))]
    for a in W:
        aa, bb = aff[-1]
        aff.append((3 * aa / (1 << a), (3 * bb + 1) / (1 << a)))
    forms = [(sum((c * p[0] for c, p in zip(cs, aff))), sum((c * p[1] for c, p in zip(cs, aff)))) for cs in local_forms()]
    for r in range(1, 676):
        U = [1] * r + [2]
        AU, BU = (F(1), F(0))
        for a in U:
            AU, BU = (3 * AU / (1 << a), (3 * BU + 1) / (1 << a))
            require(AU > 1, 'AU > 1')
        root = BU / (1 - AU)
        X2 = (root - aff[-1][1]) / aff[-1][0]
        if all((aa == 0 or aa * X2 + bb for aa, bb in forms)):
            return dict(word=U, fixed_point=str(root), window_centre=str(X2), forms=675)
    raise AssertionError('finite root avoidance did not select a buffer')

def fixed_window(K, E, future_word=None):
    W, b, T = ([1, 1, 2, 1], 3, 6)
    future_word = [4] if future_word is None else future_word
    f = max(future_word)
    r = K - len(W) - (len(future_word) + 1) * T - 1
    drop = E - sum(W) - sum(future_word) * T - b * T - r
    require(r > 0 and drop > max(f, b), 'r > 0 and drop > max(f, b)')
    prefix = W + future_word * T
    A = s = 0
    for a in prefix:
        A = 3 * A + (1 << s)
        s += a
    A = 3 ** r * A + (1 << s) * (3 ** r - (1 << r))
    s += r
    for a in [drop] + [b] * T:
        A = 3 * A + (1 << s)
        s += a
    require(s == E, 's == E')
    D = (1 << E) - 3 ** K
    g = gcd(A, D)
    n, d = (A // g, D // g)
    require(d > 1 and gcd(d, 6) == 1, 'd > 1 and gcd(d, 6) == 1')
    n0 = n
    grows = future_word == [1, 2]
    for i, a in enumerate(prefix):
        require(n > d and n & 1, 'n > d and n & 1')
        if grows:
            require(n >= n0, 'n >= n0')
            if i >= len(W):
                require(n >= 2 * n0, 'n >= 2 * n0')
        v = 3 * n + d
        require(v & -v == 1 << a, 'v & -v == 1 << a')
        n = v >> a
    run_start = n
    require(n + d & -(n + d) >= 1 << r + 1, 'n + d & -(n + d) >= 1 << r + 1')
    require(strip((n + d) // 2) < d, 'strip((n + d) // 2) < d')
    n = (3 ** r * (n + d) >> r) - d
    require(n > d and n & 1, 'n > d and n & 1')
    for a in [drop] + [b] * T:
        require(n > d and n & 1, 'n > d and n & 1')
        if grows:
            require(n >= 2 * n0, 'n >= 2 * n0')
        v = 3 * n + d
        require(v & -v == 1 << a, 'v & -v == 1 << a')
        n = v >> a
    require(n == n0 and run_start > d, 'n == n0 and run_start > d')
    ns = [n]
    for a in W:
        t = 3 * n + d
        require(t & -t == 1 << a, 't & -t == 1 << a')
        n = t >> a
        ns.append(n)
    forms = local_forms()
    norms, zeros = ([], 0)
    for cs in forms:
        V = sum((c * n for c, n in zip(cs, ns)))
        if not V:
            zeros += 1
            continue
        norms.append(strip(V))
    distinct = sorted(set(norms))
    gaps = [y - x for x, y in zip(distinct, distinct[1:])]
    small_gap = min(gaps)
    out = dict(K=K, E=E, r=r, drop=drop, d_bits=d.bit_length(), future_word=future_word, forms=len(forms), zeros=zeros, distinct=len(distinct), strict=sum((x < d for x in norms)), close_gaps=sum((x < 2 * d for x in gaps)), min_norm=float(F(min(norms), d)), min_gap=float(F(small_gap, d)), min_gap_is_two=small_gap == 2 * d)
    out['literal_closure_and_strict_external_pair'] = True
    if grows:
        out['all_states_below_twice_minimum_in_window'] = True
    H = fl2(F(n0, d))
    padded = ((3 + 3 ** H) // 2, -(5 + 3 ** H) // 2, 1)
    require(sum(padded) == 0 and gcd(*padded) == 1, 'sum(padded) == 0 and gcd(*padded) == 1')
    P = sum((c * n for c, n in zip(padded, ns[:3])))
    pair = ns[0] - ns[1]
    require(2 * P == 3 ** H * pair, '2 * P == 3 ** H * pair')
    require(strip(P) == strip(pair), 'strip(P) == strip(pair)')
    require(val(P, 3) >= H, 'val(P, 3) >= H')
    out['padding'] = dict(height=H, valuation3=val(P, 3), same_norm_as_pair=True)
    aff = [(F(1), F(0))]
    for a in W:
        aa, bb = aff[-1]
        aff.append((3 * aa / (1 << a), (3 * bb + 1) / (1 << a)))
    AU, BU = (F(1), F(0))
    for a in future_word:
        AU, BU = (3 * AU / (1 << a), (3 * BU + 1) / (1 << a))
    X2 = (BU / (1 - AU) - aff[-1][1]) / aff[-1][0]
    X3 = F(1, (1 << b) - 3)
    slots = []
    for cs in forms:
        aa = sum((c * p[0] for c, p in zip(cs, aff)))
        bb = sum((c * p[1] for c, p in zip(cs, aff)))
        V = sum((c * n for c, n in zip(cs, ns)))
        den = max(aa.denominator, bb.denominator)
        require((aa * den).numerator * n0 + (bb * den).numerator * d == V * den, '(aa * den).numerator * n0 + (bb * den).numerator * d == V * den')
        if V:
            if aa:
                require(aa * X2 + bb and aa * X3 + bb, 'aa * X2 + bb and aa * X3 + bb')
                require(val(V, 2) == val(aa * X2 + bb, 2), 'val(V, 2) == val(aa * X2 + bb, 2)')
                require(val(V, 3) == val(aa * X3 + bb, 3), 'val(V, 3) == val(aa * X3 + bb, 3)')
            sign = 1 if V > 0 else -1
            unit = F(sign, 2 ** val(V, 2) * 3 ** val(V, 3))
            slots.append((unit * aa, unit * bb, strip(V)))
    groups = {}
    for aa, bb, v in slots:
        groups.setdefault(aa, []).append((bb, v))
    identities = 0
    for vals in groups.values():
        base, base_v = vals[0]
        for bb, v in vals[1:]:
            c = bb - base
            require(c.denominator == 1 and c.numerator % 2 == 0, 'c.denominator == 1 and c.numerator % 2 == 0')
            require(c * d == v - base_v, 'c * d == v - base_v')
            identities += 1
    out['constant_gap_identities'] = identities
    return out

def controls():
    tests = [(3, -1, [1, 2]), (3, -1, [1, 1, 1, 2, 1, 1, 4]), (5, 1, [1, 1, 5]), (5, 1, [1, 3, 3])]
    rows = []
    for q, c, w in tests:
        xs = source(w, q, c)
        require(all((x.denominator == 1 and x > 0 for x in xs)), 'all((x.denominator == 1 and x > 0 for x in xs))')
        vs = [norm(x - y) for i, x in enumerate(xs) for y in xs[i + 1:] if x != y]
        require(all((n >= 1 for n in vs)), 'all((n >= 1 for n in vs))')
        uniq = sorted(set(vs))
        require(all((b - a >= 2 for a, b in zip(uniq, uniq[1:]))), 'all((b - a >= 2 for a, b in zip(uniq, uniq[1:])))')
        rows.append(dict(q=q, c=c, word=w, states=[int(x) for x in xs]))
    return rows
