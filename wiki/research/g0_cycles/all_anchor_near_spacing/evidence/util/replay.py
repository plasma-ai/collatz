"""Exact author replay of the all-anchor spacing witnesses.

No discovery/search module is imported. Orbits are reconstructed by affine
composition. Transform coefficients come directly from the weighted shift U,
using floor(A*(i-j*h)/K), including negative indices, rather than seam counts.
Zero differences are omitted, as the proposed supplier requires.
"""

from fractions import Fraction
from itertools import combinations
from math import gcd


def require(ok, message):
    if not ok:
        raise ValueError(message)


def parameters(word):
    a, k = len(word), sum(word)
    g = gcd(a, k)
    require(k >= 2 and k // g >= 2, "nondegenerate cell")
    h = pow(a // g, -1, k // g)
    u = (a * h - g) // k
    require(a * h - k * u == g and 0 < h < k // g, "least Bezout choice")
    return a, k, h, u


def orbit(word, multiplier=3, offset=1):
    require(set(word) <= {0, 1} and word, "binary word")
    scale, constant, denominator = 1, 0, 1
    for bit in word:
        if bit:
            scale *= multiplier
            constant = multiplier * constant + offset * denominator
        denominator *= 2
    delta = denominator - scale
    require(delta != 0, "nonzero conductor")
    start = Fraction(constant, delta)
    d = start.denominator
    require(gcd(d, 2 * multiplier) == 1, "denominator coprime to branch factors")
    n = start.numerator
    nums = []
    for bit in word:
        require(n % 2 == bit, "literal odd-denominator parity")
        nums.append(n)
        top = multiplier * n + offset * d if bit else n
        require(top % 2 == 0, "exact branch division")
        n = top // 2
    require(n == start.numerator, "exact cycle closure")
    require(len(set(nums)) == len(word), "primitive state orbit")
    return delta, d, nums


def transform(word, nums, d, anchor, power=1, multiplier=3, offset=1, h=None):
    a, k, canonical_h, _ = parameters(word)
    h = canonical_h if h is None else h
    g = gcd(a, k)
    require((a * h - g) % k == 0, "Bezout h")
    u = (a * h - g) // k
    require(power >= 1 and power * h % k != 0, "two different coefficient columns")
    positions = sorted((p - anchor) % a for p in range(a) if word[p])
    require(positions[0] == 0, "odd anchor")
    ys = [nums[(anchor + p) % a] for p in positions]
    c = [a * (i + 1) // k - a * i // k for i in range(k)]
    height = [positions[i] - a * i // k for i in range(k)]
    source_index = [(i - power * h) % k for i in range(k)]
    exponents_left = height
    exponents_right = [
        power * u + a * (i - power * h) // k - a * i // k
        + height[source_index[i]]
        for i in range(k)
    ]
    minimum = min(exponents_left + exponents_right)
    left = [1 << (e - minimum) for e in exponents_left]
    right = [1 << (e - minimum) for e in exponents_right]
    require(gcd(*(left + right)) == 1, "primitive integer coefficient entries")
    x = [left[i] * ys[i] - right[i] * ys[source_index[i]] for i in range(k)]
    b = [offset * (left[i] - right[i]) for i in range(k)]
    for i in range(k):
        require((1 << c[i]) * x[(i + 1) % k] == multiplier * x[i] + b[i] * d,
                "complete source recurrence")
    if power == 1:
        # Independent comparison with the exact L1090 coefficient recipe.
        aa = [1 << (e - min(height)) for e in height]
        ll = [2 * e for e in aa]
        rr = [(1 if a * i % k == 0 else 2) * aa[(i - h) % k] for i in range(k)]
        common = gcd(*(ll + rr))
        require(left == [v // common for v in ll] and right == [v // common for v in rr],
                "L1090 primitive coefficient interface")
    return dict(x=x, c=c, b=b, left=left, right=right, source_index=source_index,
                minimum_exponent=minimum)


def spacings(values, d, labels, forward_weights, backward_weights, stop=False):
    size = len(values)
    best = None
    zeros = matched = tested = 0
    for i, j in combinations(range(size), 2):
        diff = abs(values[i] - values[j])
        if diff == 0:
            zeros += 1
            continue
        r = 0
        forward = 1
        while r < size and labels[(i + r) % size] == labels[(j + r) % size]:
            forward *= forward_weights[(i + r) % size]
            r += 1
        t = 0
        backward = 1
        while t < size and labels[(i - 1 - t) % size] == labels[(j - 1 - t) % size]:
            backward *= backward_weights[(i - 1 - t) % size]
            t += 1
        require(r < size and t < size, "nonzero difference has finite context")
        bound = forward * backward
        require(diff % bound == 0, "rational divisibility of conductor numerators")
        row = (Fraction(diff, d * bound), i, j, r, t, bound)
        if best is None or row < best:
            best = row
        tested += 1
        matched += bool(r + t)
        if stop and diff < d * bound:
            break
    return dict(best=best, zeros=zeros, matched=matched, tested=tested)


def original(word, nums, d, multiplier=3, stop=False):
    return spacings(nums, d, word, [2] * len(word),
                    [multiplier if b else 1 for b in word], stop)


def transformed(system, d, multiplier=3, stop=False):
    return spacings(system['x'], d, list(zip(system['c'], system['b'])),
                    [1 << e for e in system['c']], [multiplier] * len(system['x']), stop)


def gauge_check(base, rotated, a, k, m):
    residues = [a * i % k for i in range(k)]
    changes = [int(residues[(i + m) % k] < residues[m]) for i in range(k)]
    # Determine lambda from a coefficient, without dividing by an orbit value.
    lam = Fraction(rotated['left'][0], (1 << changes[0]) * base['left'][m])
    require(lam in (1, Fraction(1, 2)), "primitive gauge scale is 1 or 1/2")
    for i in range(k):
        p = (i + m) % k
        factor = lam * (1 << changes[i])
        for key in ('x', 'b', 'left', 'right'):
            require(rotated[key][i] == factor * base[key][p], "anchor gauge " + key)
        require(rotated['c'][i] == base['c'][p] + changes[i] - changes[(i + 1) % k],
                "anchor exponent gauge")
    return str(lam)


def replay(data, powers=None):
    word = [int(c) for c in data['word']]
    a, k, h, u = parameters(word)
    delta, d, nums = orbit(word)
    require((a, k, h, u) == (data['A'], data['K'], data['h'], data['u']), "cell data")
    require(delta == data['Delta'] > 0 and 3 ** h > 2 ** u, "positive canonical near cell")
    require(d == data['reduced_D'] > 1, "nonintegral actual orbit")
    require(Fraction(nums[0], d) == Fraction(data['point']), "displayed point")
    require(Fraction(min(nums), d) == Fraction(data['minimum']), "displayed orbit minimum")
    orig = original(word, nums, d)
    require(orig['best'][0] == Fraction(data['orig_min']) > 1, "original witness minimum")
    require(orig['tested'] == a * (a - 1) // 2, "complete original pair coverage")
    anchors = [i for i in range(a) if word[i]]
    results = {}
    for power in powers or range(1, k):
        require(power * h % k != 0, "supported non-scalar power")
        base = transform(word, nums, d, anchors[0], power)
        best = None
        zero_pairs = pair_count = failed = 0
        matched_counts = []
        for m, anchor in enumerate(anchors):
            system = transform(word, nums, d, anchor, power)
            require(min(system['x']) > 0, "near transform positivity")
            gauge_check(base, system, a, k, m)
            check = transformed(system, d)
            row = (check['best'][0], anchor, *check['best'][1:]) if check['best'] else None
            if row is not None and (best is None or row < best):
                best = row
            zero_pairs += check['zeros']
            pair_count += check['tested']
            failed += bool(row and row[0] < 1)
            matched_counts.append(check['matched'])
        require(pair_count + zero_pairs == k * k * (k - 1) // 2, "all-anchor pair coverage")
        results[power] = dict(best=best, failing_anchors=failed, zero_pairs=zero_pairs,
                              tested=pair_count, min_matched=min(matched_counts))
    require(results[1]['best'][0] == Fraction(data['j1']['min']) > 1, "all-anchor witness minimum")
    return dict(A=a, K=k, D=d, original=orig, powers=results)


def controls():
    out = []
    for start, multiplier, offset in [(1,3,1),(5,3,-1),(17,3,-1),(-1,3,1),
                                      (-5,3,1),(-17,3,1),(1,5,1),(13,5,1),(17,5,1)]:
        values = []
        x = start
        while x not in values and len(values) < 200:
            values.append(x)
            x = (multiplier * x + offset) // 2 if x % 2 else x // 2
        require(x == start, "integer control is purely periodic")
        word = [v % 2 for v in values]
        _, d, nums = orbit(word, multiplier, offset)
        require(d == 1 and nums == values, "control reconstruction")
        original_check = original(word, nums, d, multiplier)
        require(original_check['best'] is None or original_check['best'][0] >= 1,
                "integer original control spacing")
        a, k = len(word), sum(word)
        tested = zeros = 0
        if k >= 2 and k // gcd(a,k) >= 2:
            _, _, h, _ = parameters(word)
            for power in range(1, k):
                if power * h % k == 0:
                    continue
                for anchor in [i for i, bit in enumerate(word) if bit]:
                    system = transform(word, nums, d, anchor, power, multiplier, offset)
                    result = transformed(system, d, multiplier)
                    require(result['best'] is None or result['best'][0] >= 1,
                            "integer transformed control spacing")
                    tested += result['tested']
                    zeros += result['zeros']
        out.append(dict(start=start, multiplier=multiplier, offset=offset,
                        A=a, K=k, original=original_check, transformed_pairs=tested,
                        zero_pairs=zeros))
    return out
