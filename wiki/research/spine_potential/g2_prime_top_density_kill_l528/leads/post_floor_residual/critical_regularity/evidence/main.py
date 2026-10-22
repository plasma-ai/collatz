"""Exact finite controls for the critical-regularity exploration.

From the repository root:
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/critical_regularity/evidence/main.py

Checks full two-cut polynomial identities on actual qualified cuts of five
terminating sources, exact shifted/global rational ledgers, and literal
(1110)^M completions with their entire known tails. The completion controls
test low-digit convergence to -8/11 and arbitrarily high odd carries at
depth-three qualified starts. All inputs are the explicit constants below;
arithmetic is integer and Fraction, with no floating-point acceptance.
Dependencies: standard-library fractions and the repository tools harness.
Expected runtime: a few seconds; memory below 0.5 GiB. No output files.

These finite checks do not prove complex convergence, an asymptotic scaling
limit, mantissa density, or a residual exclusion. Those arguments and their
remaining gaps are in analytic_details.md. Failure exits nonzero even with
python -O. This is author evidence, not independent verification.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def trim(poly):
    poly = list(poly)
    while poly and poly[-1] == 0:
        poly.pop()
    return poly


def add(left, right):
    out = [0] * max(len(left), len(right))
    for i, value in enumerate(left):
        out[i] += value
    for i, value in enumerate(right):
        out[i] += value
    return trim(out)


def scale(poly, value):
    return trim([value * coefficient for coefficient in poly])


def shift(poly, places):
    return [0] * places + list(poly) if poly else []


def multiply(left, right):
    out = [0] * (len(left) + len(right))
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


def evaluate(poly, z):
    value = 0
    for coefficient in reversed(poly):
        value = value * z + coefficient
    return value


def bits(value):
    return [int(bit) for bit in reversed(bin(value)[2:])]


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def depth(x):
    y = x + 1
    return (y & -y).bit_length() - 1


def normalize(raw):
    if any(c < 0 for c in raw):
        raise ValueError('normalization requires nonnegative coefficients')
    work = list(raw)
    carries = []
    i = 0
    while i < len(work):
        carry, work[i] = divmod(work[i], 2)
        carries.append(carry)
        if carry:
            if i + 1 == len(work):
                work.append(0)
            work[i + 1] += carry
        i += 1
    return trim(work), trim(carries)


def carry_row(x):
    source = bits(x + 1)
    raw = multiply(source, [1, 1]) if x % 2 else add(source, [1])
    normal, carries = normalize(raw)
    return source, raw, normal, carries


def terminating_path(seed):
    path = [seed]
    for _ in range(10000):
        if path[-1] == 1:
            return path
        path.append(step(path[-1]))
    raise ValueError('control did not reach its required terminal value')


def pd_flags(path, later_max):
    """Exact suffix test when later_max bounds the proved infinite tail."""
    flags = [False] * len(path)
    for t in reversed(range(len(path))):
        score = 3 * depth(path[t]) - 2 * t
        later_max = max(later_max, score)
        flags[t] = score == later_max
    return flags


def interval_polynomials(path, a, b):
    """Direct sums in the cleared two-cut identity, not a telescope."""
    prefix = [0]
    for x in path:
        prefix.append(prefix[-1] + x % 2)
    q = prefix[b] - prefix[a]
    powers = [[1]]
    for _ in range(q):
        powers.append(multiply(powers[-1], [1, 1]))
    source = multiply(bits(path[a] + 1), powers[q])
    insertion = []
    carry = []
    for t in range(a, b):
        remaining = prefix[b] - prefix[t + 1]
        factor = powers[remaining]
        if path[t] % 2 == 0:
            insertion = add(insertion, shift(factor, t - a))
        carries = carry_row(path[t])[3]
        carry = add(carry, shift(multiply(carries, factor), t - a))
    terminal = shift(bits(path[b] + 1), b - a)
    return source, insertion, carry, terminal


def rational_interval(path, a, b, z):
    ones = 0
    insertion = Fraction(0)
    carry = Fraction(0)
    for s, x in enumerate(path[a:b]):
        ones += x % 2
        weight = z**s / (1 + z)**ones
        if not x % 2:
            insertion += weight
        carry += weight * evaluate(carry_row(x)[3], z)
    terminal = evaluate(bits(path[b] + 1), z) * z**(b - a) / (1 + z)**ones
    return insertion, carry, terminal


def completion(blocks, exponent):
    a = 11 * 2**exponent + 19
    if a % 27**blocks:
        raise ValueError('terminal exponent violates ternary integrality')
    numerator, remainder = divmod(16**blocks * a, 27**blocks)
    y, mod11 = divmod(numerator - 8, 11)
    if remainder or mod11 or y <= 1:
        raise ValueError('nonintegral or nonpositive completion')
    path = [y - 1]
    for _ in range(4 * blocks):
        path.append(step(path[-1]))
    return path


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    row_ok = even_ok = pair_ok = rational_ok = factor_ok = True
    row_count = pair_count = 0
    for seed in [3, 5, 13, 27, 151]:
        path = terminating_path(seed)
        # The value 1 is reached literally. Its future is 2,1,2,1,...,
        # whose maximal score is already bounded by the score at that 1.
        flags = pd_flags(path, 3 - 2 * (len(path) - 1))
        qualified = [t for t in range(min(21, len(path)))
                     if flags[t] and depth(path[t]) <= 3]
        for x in path[:-1]:
            p, raw, normal, carries = carry_row(x)
            row_ok &= (
                normal == shift(bits(step(x) + 1), 1)
                and normal == add(raw, multiply([-2, 1], carries))
                and all(c in (0, 1) for c in carries)
                and (carries[0] if carries else 0) == 1 - x % 2
            )
            if not x % 2:
                even_ok &= carries == [1] * (depth(step(x)) + 1)
            row_count += 1
        for a, b in zip(qualified, qualified[1:]):
            source, insertion, carries, terminal = interval_polynomials(path, a, b)
            pair_ok &= terminal == add(add(source, insertion), multiply([-2, 1], carries))
            for z in [Fraction(3, 2), Fraction(7, 4), Fraction(2)]:
                bank, cost, end = rational_interval(path, a, b, z)
                rational_ok &= end == evaluate(bits(path[a] + 1), z) + bank - (2 - z) * cost
                ba, ka, ea = rational_interval(path, 0, a, z)
                bb, kb, eb = rational_interval(path, 0, b, z)
                global_factor = z**a / (1 + z)**sum(x % 2 for x in path[:a])
                factor_ok &= (
                    global_factor * bank == bb - ba
                    and global_factor * cost == kb - ka
                    and global_factor * end == eb
                    and global_factor * evaluate(bits(path[a] + 1), z) == ea
                )
            pair_count += 1
    checker.check('all carries and literal terminal polynomials on the five controls',
                  row_ok and row_count == 98)
    checker.check('every even carry is the exact full bottom train', even_ok)
    checker.check('cleared two-cut identities coefficientwise on qualified pairs',
                  pair_ok and pair_count == 31)
    checker.check('shifted rational identities at three exact parameters', rational_ok)
    checker.check('all absolute-cut factors reproduce global subtraction', factor_ok)

    path = terminating_path(151)
    flags = pd_flags(path, 3 - 2 * (len(path) - 1))
    source, insertion, carries, terminal = interval_polynomials(path, 1, 4)
    z = Fraction(3, 2)
    bank, cost, end = rational_interval(path, 1, 4, z)
    ba, ka, _ = rational_interval(path, 0, 1, z)
    bb, kb, eb = rational_interval(path, 0, 4, z)
    checker.check('named nonzero source cut and terminal cut are both full-pd',
                  flags[1] and flags[4] and path[1] == 227 and path[4] == 256)
    checker.check('dropping the even insertion breaks the polynomial identity',
                  bool(insertion) and terminal != add(source, multiply([-2, 1], carries)))
    checker.check('dropping the absolute-cut multiplier is detected',
                  bank != bb - ba and cost != kb - ka and end != eb)
    p, raw, normal, c = carry_row(151)
    checker.check('omitting an upper carry or the source boundary is detected',
                  normal != add(raw, multiply([-2, 1], c[:-1]))
                  and end != evaluate(bits(152), z) + bank - (2 - z) * cost)
    path12 = terminating_path(12)
    checker.check('a one-hop cone check cannot replace full qualification',
                  3 * depth(step(12)) - 2 <= 3 * depth(12)
                  and not pd_flags(path12, 3 - 2 * (len(path12) - 1))[0])

    family_ok = low_ok = upper_ok = negative_ok = True
    family_counts = []
    fixtures = [(1, 8), (1, 26), (1, 44), (1, 62), (2, 278), (3, 11942)]
    digit_positions = {3, 5, 6, 7, 9}
    for blocks, exponent in fixtures:
        prefix = completion(blocks, exponent)
        family_ok &= prefix[-1] == 2**exponent
        family_ok &= [x % 2 for x in prefix[:-1]] == [1, 1, 1, 0] * blocks
        family_ok &= [depth(x) for x in prefix[:-1]] == [3, 2, 1, 0] * blocks
        # From x=2^k all subsequent values are powers of two through 1,
        # followed by the literal 1,2 cycle. The only positive depth in
        # that tail is one, first occurring at time 4M+k. Include the
        # first following even state as well to bound every omitted score.
        tail_max = max(-2 * (4 * blocks + 1), 3 - 2 * (4 * blocks + exponent))
        flags = pd_flags(prefix, tail_max)
        required = [4 * j + i for j in range(blocks) for i in (0, 1)]
        high = 0
        records = []
        for t, x in enumerate(prefix):
            if flags[t] and depth(x) <= 3 and x > high:
                records.append(t)
                high = x
        family_ok &= records[:2 * blocks] == required
        y = prefix[0] + 1
        width = 4 * blocks
        expected = sum(1 << i for i in range(width) if i % 10 in digit_positions)
        low_ok &= (11 * y + 8) % 2**width == 0
        low_ok &= y % 2**width == expected
        low_ok &= (11 * expected + 8) % 2**width == 0
        if blocks == 1:
            c = carry_row(prefix[0])[3]
            upper_ok &= flags[0] and flags[1] and depth(prefix[0]) == 3
            upper_ok &= len(c) > exponent - 3 and c[exponent - 3] == 1
            upper_ok &= 5 * evaluate(c, 2) > y
        try:
            completion(blocks, exponent + 1)
            negative_ok = False
        except ValueError:
            pass
        family_counts.append((blocks, exponent, len(records)))
    checker.check('six completions have literal endpoints and entire-future pd records', family_ok)
    checker.check('low bits agree with the displayed rational 2-adic germ', low_ok)
    checker.check('qualified depth-three sources have the specified high odd carries', upper_ok)
    checker.check('mutated terminal exponents fail the ternary source guard', negative_ok)

    numerator = sum(2**i for i in digit_positions)
    checker.check('continued rational germ has the exact negative value at two',
                  numerator == 744 and Fraction(numerator, 1 - 2**10) == Fraction(-8, 11))
    rational_y = [Fraction(-8, 11), Fraction(-12, 11), Fraction(-18, 11), Fraction(-27, 11)]
    checker.check('limiting carrier has the four stated exact affine transitions',
                  all(rational_y[i + 1] == 3 * rational_y[i] / 2 for i in range(3))
                  and (rational_y[3] + 1) / 2 == rational_y[0])
    print(f'Coverage: {row_count} complete rows; {pair_count} qualified two-cut intervals.')
    print(f'Completion fixtures (M, k, prefix record count): {family_counts}.')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
