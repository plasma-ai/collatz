"""Exact full-length source-order certificates on unbounded binary lifts.

This is not a JOIN supplier. A certificate excludes only strictly better
noncontracting heads whose positive source is larger than the backbone root.
It does not enumerate all smaller sources or assert that a gain exists.
"""
from fractions import Fraction as F

def require(condition, label):
    if not condition:
        raise AssertionError(label)

def glide(n, q=3, limit=2000):
    x, p, power = (n, 0, 1)
    rows = []
    for t in range(limit + 1):
        clock = F(power, 1 << t)
        rows.append((x, clock, t, p))
        if clock < 1:
            return rows
        bit = x & 1
        x = (q * x + 1) // 2 if bit else x // 2
        p += bit
        power *= q if bit else 1
    raise RuntimeError(('uncompleted_glide', n, q, limit))

def certify(n, q=3):
    root = glide(n, q)
    S = root[-1][2]
    prefix = root[:-1]
    R = max((F(x) / a - n for x, a, _, _ in prefix))
    D = (R.numerator - 1) // R.denominator if R else 0
    D = max(0, D)
    neighbours = {d: glide(n + d, q) for d in range(1, D + 1)}
    T = S - 1
    H = max([T] + [r[-1][2] for r in neighbours.values()])
    B = 1 << H
    exceptions = []
    persistent_ties = []
    positive_fractional_parameters = []
    comparisons = 0
    for d, rows in neighbours.items():
        for x, a, t, o in prefix:
            if d >= F(x) / a - n:
                continue
            for z, b, m, p in rows[:-1]:
                if b == a:
                    if z == x:
                        persistent_ties.append(dict(d=d, t=t, m=m, p=p))
                    continue
                if b < a:
                    continue
                comparisons += 1
                j = F(x - z) / (B * (b - a))
                row = dict(d=d, t=t, m=m, p=p, parameter=str(j), gamma=str(b / a))
                if j >= 0 and j.denominator == 1:
                    exceptions.append(row)
                elif j > 0:
                    positive_fractional_parameters.append(row)
    for j in (0, 1, 2, 7, 100):
        for d, rows in [(0, prefix), *neighbours.items()]:
            x = n + d + B * j
            for x0, a, t, p in rows:
                require(x == x0 + a * B * j, 'exact parity, affine, or clock obligation')
                require((a * B).denominator == 1, 'exact parity, affine, or clock obligation')
                bit = x & 1
                x = (q * x + 1) // 2 if bit else x // 2
    return dict(n=n, q=q, S=S, T=T, R=str(R), D=D, H=H, neighbours={str(d): rows[-1][2] for d, rows in neighbours.items()}, strict_comparisons=comparisons, strict_exceptional_integer_parameters=exceptions, strict_positive_noninteger_parameters=positive_fractional_parameters, persistent_ties=persistent_ties, order_on_every_nonnegative_lift=not exceptions)

def same_clock_words():
    sources = (311291, 311295)
    words = ('11011011011011101010111110010110110100111011111000111100', '11111111111111010011111001100011110100100111111000000101')
    rows = []
    for n, w in zip(sources, words):
        x, carry, p = (n, 0, 0)
        for t, b in enumerate(w):
            require(x & 1 == int(b), 'exact parity, affine, or clock obligation')
            if b == '1':
                carry = 3 * carry + (1 << t)
                p += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
            require(3 ** p >= 1 << t + 1, 'exact parity, affine, or clock obligation')
        require(3 ** p * n + carry == (1 << len(w)) * x, 'exact parity, affine, or clock obligation')
        rows.append(dict(n=n, word=w, M=len(w), P=p, C=carry, x=x, normalized=str(F((1 << len(w)) * x, 3 ** p))))
    require(rows[0]['x'] == rows[1]['x'] == 648425, 'exact parity, affine, or clock obligation')
    require(rows[0]['C'] - rows[1]['C'] == 4 * 3 ** 36, 'exact parity, affine, or clock obligation')
    return rows

def first_dip_word_counterexample():
    ans = []
    for n, word in ((7, '1110100'), (59, '1101100')):
        x, p, c = (n, 0, 0)
        for t, bit in enumerate(word):
            require(x & 1 == int(bit), 'exact parity, affine, or clock obligation')
            if bit == '1':
                x = (3 * x + 1) // 2
                c = 3 * c + (1 << t)
                p += 1
            else:
                x //= 2
            if t + 1 < len(word):
                require(3 ** p > 1 << t + 1, 'exact parity, affine, or clock obligation')
        require(3 ** p < 1 << len(word), 'exact parity, affine, or clock obligation')
        ans.append(dict(n=n, word=word, C=c, x=x, margin=n * ((1 << len(word)) - 3 ** p) - c))
    require([r['C'] for r in ans] == [73, 85], 'exact parity, affine, or clock obligation')
    require([r['margin'] for r in ans] == [256, 2688], 'exact parity, affine, or clock obligation')
    return ans

def carry_criterion(n):
    """Sufficient all-length ORDER test; a failure is only inconclusive."""
    rows = glide(n)
    delta = 4 if n % 6 == 3 else 2
    g0 = F(3, 2) if n % 6 == 5 else F(1)
    uncovered = []
    for x, a, t, o in rows[:-1]:
        R = F(x) / a - n
        pmin = 1
        while F(3, 2) ** pmin <= a:
            pmin += 1
        min_carry = 1 - F(2, 3) ** pmin
        threshold = (g0 - 1) * n + g0 * (delta + min_carry)
        sufficient = R <= threshold if g0 == 1 else R < threshold
        if not sufficient:
            uncovered.append(dict(t=t, A=str(a), R=str(R), min_P=pmin, threshold=str(threshold)))
    return dict(n=n, delta=delta, incoming_lower_gain=str(g0), tested_endpoints=len(rows) - 1, uncovered=uncovered)

def rational_order_control():
    P, T = (13, 20)
    positions = {(3 ** i).bit_length() - 1 for i in range(P)}
    w = ''.join(('1' if t in positions else '0' for t in range(T)))
    v = '1' * P + '0' * (T - 1 - P)

    def data(word):
        c, p = (0, 0)
        for t, bit in enumerate(word):
            if bit == '1':
                c = 3 * c + (1 << t)
                p += 1
            require(3 ** p >= 1 << t + 1, 'exact parity, affine, or clock obligation')
        return (c, p)
    cw, pw = data(w)
    cv, pv = data(v)
    require(pw == pv == P, 'exact parity, affine, or clock obligation')
    residue = -cw * pow(3 ** P, -1, 1 << T) % (1 << T)
    n = F(residue, (1 << T) + 1)
    x = F(3 ** P * n + cw, 1 << T)
    y = F((1 << T - 1) * x - cv, 3 ** P)
    require(0 < n < y, 'exact parity, affine, or clock obligation')
    for source, word in ((n, w), (y, v)):
        z = source
        for bit in word:
            require(z.denominator & 1, 'exact parity, affine, or clock obligation')
            require(z.numerator & 1 == int(bit), 'exact parity, affine, or clock obligation')
            z = (3 * z + 1) / 2 if bit == '1' else z / 2
        require(z == x, 'exact parity, affine, or clock obligation')
    return dict(n=str(n), y=str(y), x=str(x), w=w, v=v, M=len(v), T=T, P=P, gamma=2, ordinary_integer_sources=False)
