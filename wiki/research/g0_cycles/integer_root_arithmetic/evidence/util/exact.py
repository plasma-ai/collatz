"""Exact word arithmetic and finite checks for the integer-root route.

All guards raise explicitly, including under python -O. The entry point
records any failure with tools.Checker. The source theorem is not checked.
"""

from collections import Counter
from fractions import Fraction
from itertools import product as cartesian_product
from math import comb, gcd


def require(condition, detail):
    """Fail a finite obligation without relying on removable assertions."""
    if not condition:
        raise ValueError(detail)


def necklaces(n, k):
    """FKM binary necklaces, with exact weight pruning; one per rotation."""
    a = [0] * (n + 1)

    def visit(t, p, ones):
        if ones > k or ones + n - t + 1 < k:
            return
        if t > n:
            if n % p == 0 and ones == k:
                yield (tuple(a[1:]), p)
            return
        a[t] = a[t - p]
        yield from visit(t + 1, p, ones + a[t])
        if a[t - p] == 0:
            a[t] = 1
            yield from visit(t + 1, t, ones + 1)

    yield from visit(1, 1, 0)


def rho(w, multiplier=3):
    b = 0
    for j, bit in enumerate(w):
        b = multiplier**bit * b + bit * (1 << j)
    return b


def rotations(w, multiplier=3, offset=1):
    n, k = (len(w), sum(w))
    modulus = 1 << n
    power = multiplier**k
    delta = modulus - power
    b0 = offset * rho(w, multiplier)
    b = b0
    inv = -pow(power, -1, modulus)
    nums, residues = ([], [])
    for bit in w:
        nums.append(b)
        residues.append(b * inv % modulus)
        c = multiplier**bit * b + offset * bit * delta
        require(c % 2 == 0, 'c % 2 == 0')
        b = c // 2
    require(b == b0, 'b == b0')
    require(
        all((r & 1 == bit for r, bit in zip(residues, w))),
        'all((r & 1 == bit for r, bit in zip(residues, w)))',
    )
    return (delta, nums, residues)


def carries(w, residues, multiplier=3, offset=1):
    modulus = 1 << len(w)
    out = []
    for i, (bit, r) in enumerate(zip(w, residues)):
        c = multiplier**bit * r + offset * bit - 2 * residues[(i + 1) % len(w)]
        require(c % modulus == 0, 'c % modulus == 0')
        out.append(c // modulus)
    return out


def primitive(w):
    return all((w != w[p:] + w[:p] for p in range(1, len(w))))


def normalized_spacing(w, nums, delta):
    """Minimum |x_i-x_j|/2^L, with L the cyclic parity LCP."""
    n = len(w)
    best = None
    best_pair = None
    for i in range(n):
        for j in range(i):
            length = 0
            while length < n and w[(i + length) % n] == w[(j + length) % n]:
                length += 1
            if length == n:
                continue
            ratio = Fraction(abs(nums[i] - nums[j]), abs(delta) * (1 << length))
            if best is None or ratio < best:
                best = ratio
                best_pair = (j, i, length)
    return (best, best_pair)


def small_necklaces():
    count = 0
    half_negative = []
    half_positive_nonintegral = []
    for n in range(2, 14):
        for k in range(1, n + 1):
            generated = list(necklaces(n, k))
            require(
                sum((p for _, p in generated)) == comb(n, k),
                'sum((p for _, p in generated)) == comb(n, k)',
            )
            if n <= 8:
                brute = {
                    min((w[i:] + w[:i] for i in range(n)))
                    for w in cartesian_product((0, 1), repeat=n)
                    if sum(w) == k
                }
                require(
                    {w for w, _ in generated} == brute,
                    '{w for w, _ in generated} == brute',
                )
            for w, period in generated:
                count += 1
                d, nums, rr = rotations(w)
                cc = carries(w, rr)
                require(
                    all((nums[i] == rho(w[i:] + w[:i]) for i in range(n))),
                    'all((nums[i] == rho(w[i:] + w[:i]) for i in range(n)))',
                )
                require(
                    all((-1 <= c <= 2 for c in cc)), 'all((-1 <= c <= 2 for c in cc))'
                )
                if d > 0 and all(c >= 0 for c in cc):
                    require(
                        not any(cc) and nums[0] % d == 0,
                        'nonnegative carries force zero and integrality',
                    )
                require(
                    d * rr[0]
                    == nums[0]
                    - (1 << n)
                    * sum((cc[j] * (1 << j) * 3 ** sum(w[j + 1 :]) for j in range(n))),
                    'd * rr[0] == nums[0] - (1 << n) * sum((cc[j] * (1 << j) * 3 ** sum(w[j + 1:]) for j in range(n)))',
                )
                if max(rr) < 1 << n - 1:
                    require(all((c >= 0 for c in cc)), 'all((c >= 0 for c in cc))')
                    if d > 0:
                        require(not any(cc), 'not any(cc)')
                        require(nums[0] % d == 0, 'nums[0] % d == 0')
                        if nums[0] % d:
                            half_positive_nonintegral.append(''.join(map(str, w)))
                    else:
                        half_negative.append(''.join(map(str, w)))
                if n >= 2 and max(rr) < 1 << n - 2:
                    require(not any(cc), 'not any(cc)')
                    require(nums[0] % d == 0, 'nums[0] % d == 0')
    controls = []
    for multiplier, offset, start in (
        (3, 1, Fraction(1)),
        (3, 1, Fraction(19, 5)),
        (3, 1, Fraction(23, 5)),
        (3, -1, Fraction(5)),
        (3, -1, Fraction(17)),
        (5, 1, Fraction(13)),
        (5, 1, Fraction(17)),
    ):
        xx = []
        x = start
        for _ in range(100):
            if x in xx:
                require(x == start, 'x == start')
                break
            xx.append(x)
            bit = x.numerator & 1
            x = (multiplier**bit * x + offset * bit) / 2
        else:
            raise AssertionError('fixture did not close')
        w = tuple((x.numerator & 1 for x in xx))
        d, nums, rr = rotations(w, multiplier, offset)
        require(
            [Fraction(b, d) for b in nums] == xx, '[Fraction(b, d) for b in nums] == xx'
        )
        cc = carries(w, rr, multiplier, offset)
        best, pair = normalized_spacing(w, nums, d)
        controls.append(
            {
                'a': multiplier,
                'c': offset,
                'start': str(start),
                'word': ''.join(map(str, w)),
                'delta': d,
                'residues': rr,
                'carries': cc,
                'minimum_normalized_spacing': str(best),
                'pair': pair,
            }
        )
    return {
        'small_necklaces_checked': count,
        'half_positive_nonintegral': half_positive_nonintegral,
        'half_negative': half_negative,
        'controls': controls,
    }


def census(n, k):
    require(0 < k < n, '0 < k < n')
    modulus = 1 << n
    power = 3**k
    d = modulus - power
    require(d > 0, 'd > 0')
    inv = -pow(power, -1, modulus)
    histogram = Counter()
    half_histogram = Counter()
    carry_histogram = Counter()
    joint = Counter()
    total, weighted, primitive_count, integer_count = (0, 0, 0, 0)
    best_quarter = (-1, None)
    best_half = (-1, None)
    minimum_maximum = (modulus, None)
    previous = None
    for w, period in necklaces(n, k):
        require(len(w) == n and sum(w) == k, 'fixed-length and fixed-weight census')
        require(
            previous is None or previous < w,
            'strict order excludes duplicate necklaces',
        )
        require(
            all(w <= w[j:] + w[:j] for j in range(1, n)),
            'each counted word is its canonical rotation',
        )
        previous = w
        total += 1
        weighted += period
        primitive_count += period == n
        b0 = rho(w)
        b = b0
        rr = []
        for bit in w:
            rr.append(b * inv % modulus)
            b = (3**bit * b + bit * d) // 2
        require(b == b0, 'b == b0')
        q = sum((4 * r < modulus for r in rr))
        h = sum((2 * r < modulus for r in rr))
        cc = carries(w, rr)
        histogram[q] += 1
        half_histogram[h] += 1
        carry_histogram.update(cc)
        for i in range(n):
            joint[int(4 * rr[i] < modulus), int(4 * rr[(i + 1) % n] < modulus)] += 1
        if q > best_quarter[0]:
            best_quarter = (q, ''.join(map(str, w)))
        if h > best_half[0]:
            best_half = (h, ''.join(map(str, w)))
        if max(rr) < minimum_maximum[0]:
            minimum_maximum = (max(rr), ''.join(map(str, w)))
        integral = b0 % d == 0
        integer_count += integral
        if h == n:
            require(integral and (not any(cc)), 'integral and (not any(cc))')
        if q == n:
            require(integral and (not any(cc)), 'integral and (not any(cc))')
    require(weighted == comb(n, k), 'weighted == comb(n, k)')
    if gcd(n, k) == 1:
        require(
            total == comb(n, k) // n == primitive_count,
            'total == comb(n, k) // n == primitive_count',
        )
    result = {
        'N': n,
        'K': k,
        'delta': d,
        'necklaces': total,
        'primitive_necklaces': primitive_count,
        'integer_necklaces': integer_count,
        'quarter_histogram': dict(sorted(histogram.items())),
        'half_histogram': dict(sorted(half_histogram.items())),
        'carry_histogram': dict(sorted(carry_histogram.items())),
        'quarter_adjacent_pairs': {
            str(key): value for key, value in sorted(joint.items())
        },
        'best_quarter': best_quarter,
        'best_half': best_half,
        'minimum_maximum_residue': minimum_maximum,
    }
    return result


def product(values):
    result = Fraction(1)
    for value in values:
        result *= value
    return result


def fixtures():
    reports = []
    for a, c, start in (
        (3, 1, Fraction(1)),
        (3, 1, Fraction(19, 5)),
        (3, 1, Fraction(23, 5)),
        (3, -1, Fraction(5)),
        (3, -1, Fraction(17)),
        (5, 1, Fraction(13)),
        (5, 1, Fraction(17)),
        (3, 1, Fraction(-17)),
    ):
        xx, x = ([], start)
        for _ in range(100):
            if x in xx:
                require(x == start, 'x == start')
                break
            xx.append(x)
            bit = x.numerator & 1
            x = (a**bit * x + c * bit) / 2
        else:
            raise AssertionError('fixture did not close')
        n = len(xx)
        odd = [x for x in xx if x.numerator & 1]
        even = [x for x in xx if not x.numerator & 1]
        k = len(odd)
        r = product((e - o for e in even for o in odd))
        mixed = product((e - a * o - c for e in even for o in odd))
        require(
            a ** (k * (k - 1) // 2) * mixed
            == (-1) ** (n - 1) * 2 ** (n * (n - 1) // 2) * r,
            'a ** (k * (k - 1) // 2) * mixed == (-1) ** (n - 1) * 2 ** (n * (n - 1) // 2) * r',
        )
        if a == 3:
            require(
                product((3 * o + c for o in odd)) == 2**n * product(odd),
                'product((3 * o + c for o in odd)) == 2 ** n * product(odd)',
            )
            require(
                2**n * product((e + c for e in even))
                == 3**k * product((e + 2 * c for e in even)),
                '2 ** n * product((e + c for e in even)) == 3 ** k * product((e + 2 * c for e in even))',
            )
        w = tuple((x.numerator & 1 for x in xx))
        delta, nums, residues = rotations(w, a, c)
        require(
            [Fraction(v, delta) for v in nums] == xx,
            '[Fraction(v, delta) for v in nums] == xx',
        )
        smallest, pair = normalized_spacing(w, nums, delta)
        if all((x.denominator == 1 for x in xx)):
            require(smallest >= 1, 'smallest >= 1')
        else:
            require(smallest < 1, 'smallest < 1')
        reports.append(
            {
                'a': a,
                'c': c,
                'start': str(start),
                'N': n,
                'K': k,
                'resultant': str(r),
                'minimum_normalized_spacing': str(smallest),
                'pair': pair,
                'residues': residues,
                'carries': carries(w, residues, a, c),
            }
        )
    require(
        reports[1]['resultant'] == '-20264013/3125',
        "reports[1]['resultant'] == '-20264013/3125'",
    )
    require(
        reports[2]['resultant'] == '15001497/3125',
        "reports[2]['resultant'] == '15001497/3125'",
    )
    return reports


def sparse_rho(w):
    positions = [i for i, bit in enumerate(w) if bit]
    return sum(
        (3 ** (len(positions) - 1 - j) * (1 << q) for j, q in enumerate(positions))
    )


def tail_comparison(k, b):
    return 2 ** (10 * k) * 69**10 > 72000**10 * 3 ** (10 * b) * k**133


def block_calibration():
    require(
        Fraction(2, 3) + Fraction(2, 81) > Fraction(69, 100),
        'Fraction(2, 3) + Fraction(2, 81) > Fraction(69, 100)',
    )
    require(tail_comparison(100, 1), 'tail_comparison(100, 1)')
    require(2**10 * 100**133 > 101**133, '2 ** 10 * 100 ** 133 > 101 ** 133')
    require(
        tail_comparison(655, 328) and tail_comparison(656, 329),
        'tail_comparison(655, 328) and tail_comparison(656, 329)',
    )
    require(
        4**10 * 655**133 > 3**10 * 657**133,
        '4 ** 10 * 655 ** 133 > 3 ** 10 * 657 ** 133',
    )
    reports = {}
    for m, cutoff in ((1, 100), (2, 655)):
        cells, hits, words = ([], [], 0)
        for k in range(m, cutoff):
            p3 = 3**k
            for n in range(p3.bit_length(), 2 * k + 1):
                h = n - k
                if h < m:
                    continue
                delta = (1 << n) - p3
                amin = k - 1 if m == 1 else (k + 1) // 2 - 1
                if 3**amin * delta >= (1 << h) * (p3 - (1 << k)):
                    continue
                cells.append((n, k))
                splits = (
                    [(k, h)]
                    if m == 1
                    else [
                        (k1, h1, k - k1, h - h1)
                        for k1 in range(1, k)
                        for h1 in range(1, h)
                    ]
                )
                for split in splits:
                    words += 1
                    w = tuple(
                        (
                            bit
                            for j, length in enumerate(split)
                            for bit in [1 - j % 2] * length
                        )
                    )
                    value = sparse_rho(w)
                    require(value == rho(w), 'value == rho(w)')
                    if value % delta == 0:
                        dd, numerators, _ = rotations(w)
                        require(
                            dd == delta and all((v % delta == 0 for v in numerators)),
                            'dd == delta and all((v % delta == 0 for v in numerators))',
                        )
                        require(
                            set((v // delta for v in numerators)) == {1, 2},
                            'set((v // delta for v in numerators)) == {1, 2}',
                        )
                        hits.append((n, k, split, value // delta))
        require(
            hits == ([(2, 1, (1, 1), 1)] if m == 1 else [(4, 2, (1, 1, 1, 1), 1)]),
            'hits == ([(2, 1, (1, 1), 1)] if m == 1 else [(4, 2, (1, 1, 1, 1), 1)])',
        )
        reports[str(m)] = {
            'cutoff': cutoff,
            'surviving_cells': cells,
            'words_tested': words,
            'integral_hits': hits,
        }
    return reports


def window_exceptions():
    require(
        2**1010 * 69**10 > 288000**10 * 101**133,
        '2 ** 1010 * 69 ** 10 > 288000 ** 10 * 101 ** 133',
    )
    require(2**10 * 101**133 > 102**133, '2 ** 10 * 101 ** 133 > 102 ** 133')
    report = {}
    for reciprocal_cutoff in (2, 4):
        exceptions = []
        for k in range(1, 101):
            n = (3**k).bit_length()
            d = (1 << n) - 3**k
            if reciprocal_cutoff * (3**k - 2**k) >= (1 << k) * d:
                exceptions.append((n, k))
                require(
                    reciprocal_cutoff * (3**k - 2**k)
                    < (1 << k) * ((1 << n + 1) - 3**k),
                    'reciprocal_cutoff * (3 ** k - 2 ** k) < (1 << k) * ((1 << n + 1) - 3 ** k)',
                )
        require(
            exceptions
            == (
                [(2, 1), (8, 5)] if reciprocal_cutoff == 2 else [(2, 1), (5, 3), (8, 5)]
            ),
            'exceptions == ([(2, 1), (8, 5)] if reciprocal_cutoff == 2 else [(2, 1), (5, 3), (8, 5)])',
        )
        report[str(reciprocal_cutoff)] = exceptions
    finite = []
    for n, k in ((2, 1), (5, 3), (8, 5)):
        for w, period in necklaces(n, k):
            d, nums, rr = rotations(w)
            require(nums[0] == sparse_rho(w), 'nums[0] == sparse_rho(w)')
            integer = nums[0] % d == 0
            require(integer == (n == 2), 'integer == (n == 2)')
            finite.append(
                {
                    'N': n,
                    'K': k,
                    'word': ''.join(map(str, w)),
                    'period': period,
                    'delta': d,
                    'rho': nums[0],
                    'integer': integer,
                    'residues': rr,
                }
            )
    require(len(finite) == 10, 'len(finite) == 10')
    report['finite_words'] = finite
    return report


def far_spacing(word):
    w = tuple(map(int, word))
    n, k = (len(w), sum(w))
    require((n, k) == (73, 46) and primitive(w), '(n, k) == (73, 46) and primitive(w)')
    d, nums, rr = rotations(w)
    require(nums[0] == sparse_rho(w), 'nums[0] == sparse_rho(w)')
    require(
        gcd(d, nums[0]) == 1 and d == 581794846086789331463,
        'gcd(d, nums[0]) == 1 and d == 581794846086789331463',
    )
    require(
        len(set(nums)) == n and min(nums) > 0, 'len(set(nums)) == n and min(nums) > 0'
    )
    low, pair = normalized_spacing(w, nums, d)
    require(
        low == Fraction(667536653470799287211, d) > 1,
        'low == Fraction(667536653470799287211, d) > 1',
    )
    max_agreement = max_odd_count = 0
    all_combined_ratios = []
    for i in range(n):
        for j in range(i):
            length = odd_count = 0
            while w[(i + length) % n] == w[(j + length) % n]:
                odd_count += w[(i + length) % n]
                length += 1
                require(length < n, 'length < n')
            forward_ratio = Fraction(abs(nums[i] - nums[j]), d * (1 << length))
            amplified_ratio = Fraction(
                abs(nums[(i + length) % n] - nums[(j + length) % n]), d * 3**odd_count
            )
            require(
                amplified_ratio == forward_ratio > 1,
                'amplified_ratio == forward_ratio > 1',
            )
            max_agreement = max(max_agreement, length)
            max_odd_count = max(max_odd_count, odd_count)
            backward = backward_odd = 0
            while w[(i - backward - 1) % n] == w[(j - backward - 1) % n]:
                backward_odd += w[(i - backward - 1) % n]
                backward += 1
                require(backward < n, 'backward < n')
            ratio = Fraction(
                abs(nums[i] - nums[j]), d * (1 << length) * 3**backward_odd
            )
            require(ratio > 1, 'ratio > 1')
            all_combined_ratios.append(ratio)
    require(len(all_combined_ratios) == 2628, 'len(all_combined_ratios) == 2628')
    require(min(all_combined_ratios) == low, 'min(all_combined_ratios) == low')
    return {
        'word': ''.join(map(str, w)),
        'N': n,
        'K': k,
        'delta': d,
        'start': str(Fraction(nums[0], d)),
        'minimum_ratio': str(low),
        'pair': pair,
        'pairs_checked': len(all_combined_ratios),
        'max_agreement': max_agreement,
        'max_agreement_odd_count': max_odd_count,
        'quarter_good': sum((4 * r < 1 << n for r in rr)),
        'half_good': sum((2 * r < 1 << n for r in rr)),
        'carries': carries(w, rr),
    }


def light_repeat_family():
    """Finite checks of the proved de Bruijn substitution family in attack.md."""
    output = []
    for order in range(1, 8):
        all_necklaces = sorted(
            (item for k in range(order + 1) for item in necklaces(order, k))
        )
        u = tuple((bit for word, period in all_necklaces for bit in word[:period]))
        size = 1 << order
        require(len(u) == size, 'len(u) == size')
        require(
            len({tuple((u[(i + j) % size] for j in range(order))) for i in range(size)})
            == size,
            'len({tuple((u[(i + j) % size] for j in range(order))) for i in range(size)}) == size',
        )
        w = tuple((bit for b in u for bit in ((1, 0) if b == 0 else (1, 1, 0))))
        n, k = (len(w), sum(w))
        require(
            (n, k) == (5 * (1 << order - 1), 3 * (1 << order - 1)),
            '(n, k) == (5 * (1 << order - 1), 3 * (1 << order - 1))',
        )
        require(primitive(w), 'primitive(w)')
        largest = 0
        for i in range(n):
            for j in range(i):
                length = odd_count = 0
                while w[(i + length) % n] == w[(j + length) % n]:
                    odd_count += w[(i + length) % n]
                    length += 1
                    require(length < n, 'length < n')
                largest = max(largest, odd_count)
        require(largest <= 2 * order + 2, 'largest <= 2 * order + 2')
        delta = (1 << n) - 3**k
        numerator = rho(w)
        require(
            delta > 0 and numerator % delta != 0, 'delta > 0 and numerator % delta != 0'
        )
        output.append(
            {
                'order': order,
                'N': n,
                'K': k,
                'maximum_agreement_odd_count': largest,
                'denominator_bits': (delta // gcd(delta, numerator)).bit_length(),
            }
        )
    require(32 * 7**3 > 22**3, '32 * 7 ** 3 > 22 ** 3')
    for seed in (3, 5):
        x = seed
        for _ in range(10):
            if x == 1:
                break
            x = (3 * x + 1) // 2 if x & 1 else x // 2
        require(x == 1, 'x == 1')
    return output
