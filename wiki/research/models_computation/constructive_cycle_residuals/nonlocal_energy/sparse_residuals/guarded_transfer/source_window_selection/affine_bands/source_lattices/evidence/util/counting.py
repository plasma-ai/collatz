"""Count all endpoint-small affine images in one odd congruence coset.

Counts affine functions, not the infinitely many coefficient lifts through
the affine kernel. Uses strict rational endpoints and Euclidean floor sums
along at most a few projection intervals. Every returned representative is
lifted with its original row cost by lattice.py.
"""

import gmpy2
from gmpy2 import mpq, mpz
from flint import fmpz_mat

from .lattice import need, add, congruence_basis, reduce_basis, numerators
from .controls import native_affine


def floorq(x):
    return int(x.numerator // x.denominator)


def ceilq(x):
    return -floorq(-x)


def floor_sum(n, m, a, b):
    """Sum floor((a*i+b)/m), 0<=i<n, by Euclidean reciprocity."""
    total = 0
    while True:
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        total += qa * n * (n - 1) // 2 + qb * n
        y = a * n + b
        if y < m:
            return total
        n, b = divmod(y, m)
        m, a = a, m


def sum_line(line, first, last):
    a, b = line
    q = gmpy2.lcm(a.denominator, b.denominator)
    ai, bi = int(a * q), int(b * q)
    return floor_sum(last - first + 1, int(q), ai, ai * first + bi)


def segment_count(low, high, first, last):
    if first > last:
        return 0
    return (
        -sum_line((-high[0], -high[1]), first, last)
        - sum_line(low, first, last)
        - (last - first + 1)
    )


def odd_coset(basis, chosen, modulus):
    values = [
        sum(c * z[2] for c, z in zip(row[2:], chosen)) % (2 * modulus) for row in basis
    ]
    need(len(basis) in [1, 2], 'rank one or two for coset construction')
    if len(basis) == 1:
        g, u, _ = gmpy2.gcdext(values[0], 2 * modulus)
        if modulus % g:
            return None
        target = [int(u * modulus // g) * x for x in basis[0]]
        kernel = [[int(2 * modulus // g) * x for x in basis[0]]]
    else:
        g, u, v = gmpy2.gcdext(*values)
        gg, ss, _ = gmpy2.gcdext(g, 2 * modulus)
        if modulus % gg:
            return None
        scale = ss * (modulus // gg)
        target = add(
            [int(scale * u) * x for x in basis[0]],
            [int(scale * v) * x for x in basis[1]],
        )
        kernel, _ = congruence_basis(basis, chosen, 2 * modulus)
    need(
        sum(c * z[2] for c, z in zip(target[2:], chosen)) % (2 * modulus) == modulus,
        'odd coset has exactly the selected binary level',
    )
    return target, kernel


def endpoint(row, lo, hi, modulus):
    return ((row[0] * lo + row[1]) / modulus, (row[0] * hi + row[1]) / modulus)


def strict_integer_interval(constant, velocity):
    low = high = None
    for a, b in zip(constant, velocity):
        if b == 0:
            if not -1 < a < 1:
                return None
            continue
        left, right = sorted(((-1 - a) / b, (1 - a) / b))
        low = left if low is None else max(low, left)
        high = right if high is None else min(high, right)
    need(low is not None and high is not None, 'nonzero endpoint direction')
    first, last = floorq(low) + 1, ceilq(high) - 1
    return (first, last) if first <= last else None


def count_coset(target, kernel, lo, hi, modulus):
    if len(kernel) == 2:
        kernel, _ = reduce_basis(kernel, lo, hi)
    tt = endpoint(target, lo, hi, modulus)
    bb = [endpoint(row, lo, hi, modulus) for row in kernel]
    if len(kernel) == 1:
        interval = strict_integer_interval(tt, bb[0])
        if interval is None:
            return dict(count=0, scan_rows=1, representatives=[])
        first, last = interval
        row = add(target, kernel[0], (first + last) // 2)
        return dict(count=last - first + 1, scan_rows=1, representatives=[row])
    (a, b), (c, d) = bb
    det = a * d - b * c
    need(det != 0, 'rank-two endpoint lattice')
    corners = [(mpq(x) - tt[0], mpq(y) - tt[1]) for x in (-1, 1) for y in (-1, 1)]
    c1 = [(d * x - c * y) / det for x, y in corners]
    c2 = [(a * y - b * x) / det for x, y in corners]
    ranges = [(floorq(min(v)) + 1, ceilq(max(v)) - 1) for v in (c1, c2)]
    outer = min(range(2), key=lambda j: ranges[j][1] - ranges[j][0])
    inner = 1 - outer
    first, last = ranges[outer]
    if first > last:
        return dict(
            count=0,
            scan_rows=0,
            projection_rows=0,
            representatives=[],
            endpoint_covolume=abs(det),
        )
    # The two lower and upper endpoint lines each switch at most once.
    lower = []
    upper = []
    for j in range(2):
        velocity = bb[inner][j]
        if not velocity:
            need(
                all(-1 < tt[j] + z * bb[outer][j] < 1 for z in (first, last)),
                'zero-velocity endpoint restriction',
            )
            continue
        slope = -bb[outer][j] / velocity
        left, right = sorted(((-1 - tt[j]) / velocity, (1 - tt[j]) / velocity))
        lower.append((slope, left))
        upper.append((slope, right))
    cuts = {first, last + 1}
    for lines in (lower, upper):
        if len(lines) == 2 and lines[0][0] != lines[1][0]:
            crossing = (lines[1][1] - lines[0][1]) / (lines[0][0] - lines[1][0])
            for z in (floorq(crossing), floorq(crossing) + 1):
                if first < z < last + 1:
                    cuts.add(z)
    cuts = sorted(cuts)
    count = 0
    representatives = []
    probes = 0
    for start, end in zip(cuts, cuts[1:]):
        mid = (start + end - 1) // 2
        low = max(lower, key=lambda line: line[0] * mid + line[1])
        high = min(upper, key=lambda line: line[0] * mid + line[1])
        subtotal = segment_count(low, high, start, end - 1)
        need(subtotal >= 0, 'nonnegative strict slice count')
        count += subtotal
        if not subtotal:
            continue
        left, right = start, end - 1
        while left < right:
            mid = (left + right) // 2
            if segment_count(low, high, left, mid):
                right = mid
            else:
                left = mid + 1
            probes += 1
        z = left
        constant = tuple(tt[j] + z * bb[outer][j] for j in range(2))
        interval = strict_integer_interval(constant, bb[inner])
        need(interval is not None, 'positive slice supplies an integer representative')
        row = add(add(target, kernel[outer], z), kernel[inner], sum(interval) // 2)
        need(
            max(abs(x) for x in endpoint(row, lo, hi, modulus)) < 1,
            'strict coset representative',
        )
        representatives.append(row)
    return dict(
        count=int(count),
        scan_rows=probes,
        projection_rows=last - first + 1,
        segments=len(cuts) - 1,
        representatives=representatives,
        endpoint_covolume=abs(det),
        kernel=kernel,
        target=target,
        ranges=ranges,
    )


def native_data(w, p, c):
    d, ns = numerators(w, p, c)
    if d < 0:
        d, ns = -d, [-n for n in ns]
    k = len(w)
    r = min(range(k), key=lambda j: ns[j])
    minimum = mpq(ns[r], d)
    raw = []
    for i in range(k):
        aa, bb = native_affine(w, r, (i + 2) % k, p, c)
        f = (1 << w[i]) - (1 << w[(i + 1) % k])
        raw.append((f * aa, f * bb, f * ns[(i + 2) % k]))
    aff = []
    chosen = []
    q = mpz(1)
    for i in range(1, k):
        aa, bb, nn = [raw[i][j] - raw[0][j] for j in range(3)]
        if aa or bb:
            aff.append((aa, bb))
            chosen.append((i, 0, nn))
            q = gmpy2.lcm(q, aa.denominator, bb.denominator)
    if not aff:
        return [], [], minimum - mpq(1, 3), minimum + mpq(2, 5)
    matrix = fmpz_mat([[int(a * q), int(b * q)] for a, b in aff])
    h, t = matrix.hnf(transform=True)
    need(h == t * matrix, 'native affine basis')
    basis = []
    for i in range(len(aff)):
        if h[i, 0] or h[i, 1]:
            basis.append(
                [mpq(int(h[i, 0]), q), mpq(int(h[i, 1]), q)]
                + [int(t[i, j]) for j in range(len(aff))]
            )
    return basis, chosen, minimum - mpq(1, 3), minimum + mpq(2, 5)


def full_fibres(basis, chosen, lo, hi, modulus):
    if not basis:
        return dict(near=1, zero=1, strict=0)
    if len(basis) == 1:
        nn = sum(c * z[2] for c, z in zip(basis[0][2:], chosen))
        multiple = modulus // gmpy2.gcd(nn, modulus)
        kernel = [[int(multiple) * c for c in basis[0]]]
    else:
        kernel, _ = congruence_basis(basis, chosen, modulus)
    result = count_coset([mpq(0), mpq(0)] + [0] * len(chosen), kernel, lo, hi, modulus)
    if len(basis) == 1:
        zeros = result['count'] if nn == 0 else 1
    else:
        values = [sum(c * z[2] for c, z in zip(row[2:], chosen)) for row in kernel]
        g = gmpy2.gcd(*values)
        need(g > 0, 'nontrivial evaluation on a rank-two module')
        zrow = add(
            [int(values[1] // g) * x for x in kernel[0]],
            [int(-values[0] // g) * x for x in kernel[1]],
        )
        need(
            sum(c * z[2] for c, z in zip(zrow[2:], chosen)) == 0,
            'primitive source-zero affine row',
        )
        zero_endpoint = max(abs(x) for x in endpoint(zrow, lo, hi, modulus))
        need(zero_endpoint > 0, 'nonzero affine kernel direction')
        zeros = 2 * ceilq(1 / zero_endpoint) - 1
    need(result['count'] >= zeros, 'complete affine zero subtraction')
    return dict(near=result['count'], zero=zeros, strict=result['count'] - zeros)


def family_cost(w, data, result):
    """Explicit finite cost for every canonical lift in the counted M=2 coset."""
    _, _, _, _, _, anchor, chosen, _, _, _ = data
    ranges = result['ranges']
    bounds = [max(abs(a), abs(b)) for a, b in ranges]
    lifts = [result['target'][2:]] + [row[2:] for row in result['kernel']]
    caps = [
        abs(lifts[0][i]) + sum(bounds[j] * abs(lifts[j + 1][i]) for j in range(2))
        for i in range(len(chosen))
    ]
    original = sum(cap * (3 + (1 << w[z[0]])) for cap, z in zip(caps, chosen))
    original += sum(caps) * (3 + (1 << w[anchor]))
    unit = 3 + (1 << w[w.index(1)])
    literal = mpq(unit)
    for cap, (i, factor, _) in zip(caps, chosen):
        literal += (
            cap
            * abs(factor)
            * (mpq(1) + mpq(unit, 2) + (1 << (w[(i + 2) % len(w)] - 1)))
        )
    need(literal.denominator == 1, 'integer literal cost bound')
    return dict(
        original_mass_bound=int(original),
        literal_even_mass_bound=int(literal),
        literal_height_bound=int(literal),
        literal_support_bound=2 * len(chosen) + 2,
        scope='canonical lifts of every counted odd affine function; fixed binary divisor two',
    )


def brute_check():
    checked = 0
    for n in range(0, 9):
        for m in range(1, 10):
            for a in range(-9, 10):
                for b in range(-5, 6):
                    need(
                        floor_sum(n, m, a, b)
                        == sum((a * i + b) // m for i in range(n)),
                        'signed Euclidean floor sum versus direct sum',
                    )
    for a in range(1, 4):
        for b in range(-2, 3):
            for c in range(-2, 3):
                for d in range(1, 4):
                    if a * d == b * c:
                        continue
                    # Construct these endpoint vectors on [0,1] exactly.
                    kernel = [[mpq(b - a, 3), mpq(a, 3)], [mpq(d - c, 3), mpq(c, 3)]]
                    target = [mpq(1, 7), mpq(-1, 5)]
                    result = count_coset(target, kernel, mpq(0), mpq(1), 1)
                    reduced, _ = reduce_basis(kernel, mpq(0), mpq(1))
                    expected = 0
                    for i in range(-30, 31):
                        for j in range(-30, 31):
                            row = add(add(target, reduced[0], i), reduced[1], j)
                            expected += int(
                                max(abs(x) for x in endpoint(row, mpq(0), mpq(1), 1))
                                < 1
                            )
                    need(
                        expected == result['count'],
                        'strict coset count versus independent box',
                    )
                    checked += 1
    return checked
