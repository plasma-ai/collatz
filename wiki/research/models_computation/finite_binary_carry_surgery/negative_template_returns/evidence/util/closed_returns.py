"""Exact checks for fixed-content, source-carry and expanding returns.

All words and rational witnesses are literal inputs from the owning pages.
No discovery output is read. The finite parameter checks
supplement, and do not replace, the proofs for all parameters and all cycles.
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker


NATIVE_PHASES = (-1, -5, -7, -10, -17, -25, -37, -55, -82,
                 -41, -61, -91, -136, -68, -34)
SEEDS_551 = (120665, 132977, 141305, 146489, 151345, 199345, 212665)
SEEDS_30809 = (5034919, 5751719, 7553447, 7611943, 8339879, 8667559, 11748839)


def affine(w: str) -> tuple[int, int, int]:
    a, c, d = 1, 0, 1
    for bit in w:
        if bit == '1':
            a, c = 3 * a, 3 * c + d
        elif bit != '0':
            raise ValueError('nonbinary word')
        d *= 2
    return a, c, d


def prefixes(w: str) -> list[tuple[F, F]]:
    return [(F(a, d), F(c, d)) for a, c, d in
            (affine(w[:j]) for j in range(len(w) + 1))]


def residue(w: str) -> int:
    a, c, d = affine(w)
    return -c * pow(a, -1, d) % d


def step(n: int, q: int = 1) -> int:
    return (3 * n + q) // 2 if n % 2 else n // 2


def path(n: int, length: int, q: int = 1) -> list[int]:
    if q % 2 != 1:
        raise ValueError('offset must be odd')
    rows = [n]
    for _ in range(length):
        n = step(n, q)
        rows.append(n)
    return rows


def word(rows: list[int]) -> str:
    return ''.join(str(n % 2) for n in rows[:-1])


def orbit(n: int, q: int) -> tuple[list[int], int]:
    rows, seen = [], {}
    while n not in seen:
        if len(rows) >= 100000 or abs(n).bit_length() >= 500:
            raise RuntimeError(f'unresolved exact orbit at offset {q}')
        seen[n] = len(rows)
        rows.append(n)
        n = step(n, q)
    return rows, seen[n]


def point(w: str) -> F:
    a, c, d = affine(w)
    return F(c, d - a)


def check_return(checker: Checker, w: str, u: str, rho: F, e: F,
                 guard: int, modulus: int) -> None:
    a, c, d = affine(w)
    aa, cc, dd = affine(u)
    checker.check('complete equal-type affine return',
                  (a, d) == (aa, dd) and F(cc) == rho * c + e * (d - a))
    checker.check('full residue increments preserve all output bits',
                  modulus % d == 0 and rho * modulus % dd == 0)
    for lift in (0, 1, 17):
        t = guard + lift * modulus
        y = rho * t + e
        if not checker.check('ordinary source pays the full chart', y.denominator == 1):
            continue
        xs, ys = path(t, len(w)), path(y.numerator, len(u))
        checker.check('physical source, output and endpoint',
                      word(xs) == w and word(ys) == u and ys[-1] == rho * xs[-1] + e)


def check_height(checker: Checker, w: str, u: str, rho: F, e: F,
                 peak: int, expected: F) -> None:
    sa, sb = prefixes(w)[peak]
    thresholds = []
    for a, b in prefixes(u):
        oa, ob = a * rho, a * e + b
        if checker.check('each output prefix slope is below the source comparator', sa > oa):
            thresholds.append((ob - sb) / (sa - oa))
    checker.check('complete prefix threshold list', len(thresholds) == len(u) + 1)
    checker.check('exact largest whole-height threshold',
                  bool(thresholds) and max(thresholds) == expected)


def rational_pair(checker: Checker, w: str, u: str, rho: F, e: F) -> tuple[F, F, list[int], list[int]]:
    x = point(w)
    y = rho * x + e
    xs = path(x.numerator, len(w), x.denominator)
    ys = path(y.numerator, len(u), y.denominator)
    checker.check('literal rational paths close at their original denominators',
                  x > 0 and y > 0 and xs[0] == xs[-1] and ys[0] == ys[-1]
                  and word(xs) == w and word(ys) == u)
    return x, y, xs, ys


def prime_content(checker: Checker) -> None:
    data = (
        (-136, F(53, 256), '00011110',
         '00011110111',
         '00011110010101111111011001011011111111110111011111010101000010100',
         '11110111000111110111010010111111010011110111100110000011111010001',
         ((524152, 524288), (8296280862827253299832, 9444732965739290427392)),
         50, F(-17949273569711860061009368, 628898172935414583980331),
         (F(120665, 551), F(181986766, 551), F(146489, 551), F(11674708, 551))),
        (-91, F(1349, 1458), '1',
         '10001111011',
         '11101101111101101011110000110100011010110001101011101101111111001',
         '01011010100101101111011111111010011010111111101100001001100111110',
         ((2985893, 2985984), (31337235092157520613543, 53790705718937052512256)),
         22, F(21145684200734743, 782885362684689),
         (F(132977, 551), F(50155216, 551), F(7055, 29), F(1577104, 29))),
    )
    for v, rho, tail, n, p, u, guards, peak, threshold, extrema in data:
        e = (1 - rho) * v
        for (w, out), (g, modulus) in zip(((n, n), (p, u)), guards, strict=True):
            check_return(checker, w, out, rho, e, g, modulus)
            checker.check('following prefix comes from every source block',
                          n.startswith(tail) and p.startswith(tail)
                          and g % (2 ** (len(w) + len(tail))) == residue(w + tail))
            a, c, d = affine(w)
            if v == -91:
                checker.check('actual predecessor pays six powers of three',
                              a % 729 == 0 and (c - v * d) % 729 == 0
                              and g % 729 == v % 729 and modulus == 2 * d * 729)
            else:
                checker.check('dyadic guard has the exact full modulus', modulus == d * 256)
        checker.check('native negative rows give strict pointwise comparisons',
                      all((1 - rho) * (a * v + b) < 0 for a, b in prefixes(n)))
        check_height(checker, p, u, rho, e, peak, threshold)
        checker.check('ordinary P guard exceeds the height threshold', guards[1][0] > threshold)
        x, y, xs, ys = rational_pair(checker, p, u, rho, e)
        checker.check('named calibration fixes both extrema',
                      (F(min(xs), x.denominator), F(max(xs), x.denominator),
                       F(min(ys), y.denominator), F(max(ys), y.denominator)) == extrema)
        checker.check('guarded rational denominator follows the exact gcd law',
                      y.denominator == x.denominator // gcd(rho.numerator, x.denominator))
        positive = decreases = 0
        for size in range(1, 8):
            for letters in product(range(2), repeat=size):
                w = ''.join((n, p)[j] for j in letters)
                out = ''.join((n, u)[j] for j in letters)
                a, _, d = affine(w)
                if a >= d:
                    continue
                positive += 1
                x, y, xs, ys = rational_pair(checker, w, out, rho, e)
                checker.check('mixed cyclic rational maximum descent',
                              F(max(ys), y.denominator) < F(max(xs), x.denominator))
                decreases += y.denominator < x.denominator
        checker.check('complete binary census through seven blocks',
                      positive == 14 and decreases == (7 if v == -91 else 0))


def source_carry(checker: Checker) -> None:
    n, p, u = '11011100011', '011100011', '011010101'
    rho, e, v = F(721, 729), F(-296, 729), -37
    checker.check('source and selected output carry data',
                  affine(n) == (2187, 5143, 2048)
                  and affine(p) == (243, 982, 512)
                  and affine(u) == (243, 862, 512))
    for (w, out), (g, modulus) in zip(((n, n), (p, u)),
                                    ((1492955, 1492992), (101294, 373248)), strict=True):
        check_return(checker, w, out, rho, e, g, modulus)
        checker.check('source residue and odd guard have exact CRT modulus',
                      g % 729 == v % 729 and g % (2 ** len(w)) == residue(w)
                      and modulus == 729 * 2 ** len(w))
    for first, second in product((n, p), repeat=2):
        a, c, d = affine(first + second)
        checker.check('every actual two-block predecessor pays the whole odd divisor',
                      a % (3 ** 10) == 0 and (c + (a - d) * v) % 729 == 0)
    checker.check('native negative prefix height',
                  all((1 - rho) * (a * v + b) < 0 for a, b in prefixes(n)))
    checker.check('changed output is the claimed contracting tail', u == '011' + '01' * 3)
    # Exact affine coefficients of the strict P height difference.
    checker.check('source peak pays every output P row',
                  F(27, 16) - F(9, 8) * rho == F(6705, 11664)
                  and F(38, 16) - (9 * e + 10) / 8 == F(18450, 11664)
                  and (9 * (rho * 2 + e) + 10) / 8 > 2)
    for count_n in range(8):
        for count_p in range(8):
            if count_n + count_p:
                det = 2 ** (11 * count_n + 9 * count_p) - 3 ** (7 * count_n + 5 * count_p)
                checker.check('prime-five guard obstruction at even total block count',
                              (det % 5 == 0) == ((count_n + count_p) % 2 == 0))


def expanding(checker: Checker) -> None:
    rho, e = F(5, 4), F(1, 4)
    check_return(checker, '1', '1', rho, e, 7, 8)
    small_guards = []
    for r in range(41):
        q, s = 4 ** r, 3 ** r
        for kind, w, u, source_data, output_data in (
            ('A', '11000' + '10' * r + '0', '00' + '10' * r + '1100',
             (9 * s, 32 * q - 27 * s, 64 * q), (9 * s, 56 * q - 36 * s, 64 * q)),
            ('B', '11' + '01' * (r + 1) + '00', '01' + '10' * r + '1100',
             (27 * s, 32 * q - 9 * s, 64 * q), (27 * s, 56 * q - 18 * s, 64 * q)),
        ):
            checker.check('exact family formula at retained parameter',
                          affine(w) == source_data and affine(u) == output_data)
            g, modulus = residue(w + '11'), 2 ** (len(w) + 2)
            check_return(checker, w, u, rho, e, g, modulus)
            checker.check('full guard pays the family height domain',
                          g >= 3 if kind == 'A' else g > 11 and g % 32 == 11)
            for t in (g, g + modulus):
                ys = path((5 * t + 1) // 4, len(u))
                checker.check('complete family output below the actual two-odd peak',
                              max(ys) < F(9 * t + 5, 4))
            if r < 2:
                small_guards.append((kind, r, g, modulus))
    checker.check('small family residue pins', small_guards == [
        ('A', 0, 163, 256), ('B', 0, 139, 256),
        ('A', 1, 899, 1024), ('B', 1, 299, 1024)])
    extras = (
        ('110011000100', '000111100100', 7059, 16384,
         (243, 887, 4096), (243, 2072, 4096), 2, F(169, 83)),
        ('11011011010000111100', '01001111010011110100', 3871739, 4194304,
         (177147, 1370087, 1048576), (177147, 1930466, 1048576), 8, F(149689, 50139)),
    )
    for w, u, g, modulus, source_data, output_data, peak, threshold in extras:
        check_return(checker, w, u, rho, e, g, modulus)
        checker.check('additional-return affine data and guard',
                      affine(w) == source_data and affine(u) == output_data
                      and g == residue(w + '11'))
        check_height(checker, w, u, rho, e, peak, threshold)
        checker.check('ordinary height threshold paid by first two ones', threshold < 3)
    j, out_j = extras[1][:2]
    x, y, xs, ys = rational_pair(checker, '1111' + j, '1111' + out_j, rho, e)
    xr, xi = orbit(x.numerator, x.denominator)
    yr, yi = orbit(y.numerator, y.denominator)
    checker.check('full R calibration permits a smaller primitive output period',
                  x == F(179, 13) and y == F(227, 13) and xi == yi == 0
                  and len(xr) == 24 and len(yr) == 8
                  and (min(xs), max(xs), min(ys), max(ys)) == (131, 2786, 227, 1202))
    original = '111100111111011011010000'
    checker.check('R is exactly a rotation of four native blocks and J',
                  len(original) == len('1111' + j) and original in ('1111' + j) * 2)
    for counts in ((4,), (5, 4), (5, 5, 5, 5, 5, 4)):
        w = ''.join('1' * count + '110000' for count in counts)
        u = ''.join('1' * count + '001100' for count in counts)
        x, y, xs, ys = rational_pair(checker, w, u, rho, e)
        checker.check('closed expanding-buffer calibration has smaller whole maximum',
                      F(max(ys), y.denominator) < F(max(xs), x.denominator))


def longer_union(checker: Checker) -> None:
    blocks = (('1', '1', 3, 4),
              ('1010000001101', '0001110110000', 8817, 16384),
              ('10100000001101', '00011101000100', 10353, 32768))
    for w, u, g, modulus in blocks:
        check_return(checker, w, u, F(1, 2), F(-1, 2), g, modulus)
        checker.check('P6/P7 full guard from actual following one', g == residue(w + '1'))
    for i, threshold in ((1, F(343, 71)), (2, F(277, 101))):
        w, u, _, _ = blocks[i]
        check_height(checker, w, u, F(1, 2), F(-1, 2), 0, threshold)
        valley = 9 if i == 1 else 10
        source = prefixes(w)
        a, b = source[valley]
        checker.check('marked row is the source block minimum for every t>=1',
                      all(c >= a and c + d >= a + b for c, d in source))
    for count, i in ((8, 1), (9, 2), (10, 2)):
        w, u = '1' * count + blocks[i][0], '1' * count + blocks[i][1]
        x, y, xs, ys = rational_pair(checker, w, u, F(1, 2), F(-1, 2))
        checker.check('targeted union control above the required minimum threshold',
                      F(min(xs), x.denominator) > F(7, 5)
                      and F(min(ys), y.denominator) < F(min(xs), x.denominator)
                      and F(max(ys), y.denominator) < F(max(xs), x.denominator))
    for w, u, expected in (
        ('01011', '11100', (2, 1)),
        ('1110110110100', '0111111100010', (4, 2)),
        ('1010000001101', '0001110110000', (3, 2)),
    ):
        runs = tuple(sum(s[i] == '1' and s[i - 1] == '0' for i in range(len(s))) for s in (w, u))
        checker.check('literal cyclic run-count witness', runs == expected and point(w) > 0)


def failure_controls(checker: Checker) -> None:
    w, u, rho, e = '0101', '1001', F(146, 147), F(-61, 147)
    a, c, d = affine(w)
    aa, cc, dd = affine(u)
    checker.check('cyclic closure alone does not pay a shared odd divisor',
                  (a, d) == (aa, dd) and cc == rho * c + e * (d - a)
                  and point(w) == 2 and rho * 2 + e == F(11, 7)
                  and point(u) == F(11, 7) and gcd(147, d - a) == 7)
    xs, _ = orbit(43, 1)
    ys, _ = orbit(54, 1)
    checker.check('ordinary first-excursion maximum does not bound the whole output',
                  xs[:6] == [43, 65, 98, 49, 74, 37] and max(xs[:6]) == 98
                  and max(ys) == 4616)
    checker.check('immediate terminal recovery fails',
                  path(3, 2) == [3, 5, 8] and path(4, 2) == [4, 2, 1])
    n, p, u = '11110111000', '11111000', '01111010'
    x, y, xs, ys = rational_pair(checker, n + p + p, n + u + u, F(25, 16), F(153, 16))
    checker.check('expanding-minus-seventeen NPP maximum counterexample',
                  x == F(355164659, 5077565) and y == F(120699799, 1015513)
                  and F(max(xs), x.denominator) == F(3081028888, 5077565)
                  and F(max(ys), y.denominator) == F(1040508272, 1015513)
                  and F(max(ys), y.denominator) > F(max(xs), x.denominator))
    expected = ((13, 131, 10, 5), (13, 211, 4, 0)) + tuple(
        (551, s, paid, 0) for s, paid in zip(SEEDS_551, (26, 25, 28, 28, 25, 25, 27), strict=True))
    for q, seed, expected_paid, expected_periodic in expected:
        rows, start = orbit(seed, q)
        checker.check('starter control is a literal source cycle', start == 0 and min(rows) == seed)
        paid = periodic = 0
        for x in rows:
            if (5 * x + q) % 4:
                continue
            paid += 1
            ys, start_y = orbit((5 * x + q) // 4, q)
            if start_y == 0:
                periodic += 1
                checker.check('periodic starter retains ratio, allowing primitive repetitions',
                              len(ys) == 8 and sum(y % 2 for y in ys) == 5
                              and len(rows) == 24 and sum(t % 2 for t in rows) == 15)
        checker.check('all paid chart phases classified by actual eventual repetition',
                      (paid, periodic) == (expected_paid, expected_periodic))
    checker.check('multiplier-five native-one commutation discrepancy is nonzero', F(5 - 3, 8) == F(1, 4))


def core(n: int) -> int:
    if n <= 0:
        raise ValueError('positive core input required')
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def separated(checker: Checker, q: int, seeds: tuple[int, ...], length: int, odds: int) -> None:
    cycles = []
    for seed in seeds:
        rows, start = orbit(seed, q)
        checker.check('full pair-test cycle and type', start == 0 and min(rows) == seed
                      and len(rows) == length and sum(n % 2 for n in rows) == odds)
        cycles.append(rows)
    for v in NATIVE_PHASES:
        seen: set[int] = set()
        for rows in cycles:
            values = {core(n - v * q) for n in rows}
            checker.check('distinct listed cycles have no common smooth-core phase', seen.isdisjoint(values))
            seen |= values


def census(q: int, bound: int) -> tuple[list[tuple[int, int, int, int]], int, int]:
    cycles = []
    longest = biggest = 0
    for seed in range(1, bound + 1):
        n, steps, seen = seed, 0, set()
        while True:
            n = step(n, q)
            steps += 1
            biggest = max(biggest, n)
            if n < seed:
                break
            if n == seed:
                rows, start = orbit(seed, q)
                if start != 0 or min(rows) != seed:
                    raise RuntimeError('invalid minimum certificate')
                cycles.append((seed, len(rows), sum(x % 2 for x in rows), gcd(seed, q)))
                break
            if n in seen:
                break
            if steps >= 100000 or n.bit_length() >= 200:
                raise RuntimeError(f'unresolved minimum at offset {q}: {seed}')
            seen.add(n)
        longest = max(longest, steps)
    return cycles, longest, biggest


def supplier_controls(checker: Checker) -> None:
    cycles, longest, biggest = census(551, 165300)
    expected = [
        (19, 5, 1, 19), (37, 44, 20, 1), (59, 44, 20, 1), (101, 22, 10, 1),
        (145, 11, 5, 29), (209, 17, 9, 19), (551, 2, 1, 551),
        (72409, 65, 41, 19), (120665, 65, 41, 1), (132977, 65, 41, 1),
        (134045, 65, 41, 19), (141305, 65, 41, 1), (146489, 65, 41, 1), (151345, 65, 41, 1),
    ]
    checker.check('complete offset-551 minimum certificate, with no period bound',
                  cycles == expected and longest == 142 and biggest == 1154117014)
    separated(checker, 551, SEEDS_551, 65, 41)
    checker.check('the proposed type 84/53 cannot support a positive fixed point', 2 ** 84 - 3 ** 53 < 0)
    checker.check('the repaired type has the stated positive denominator divisor',
                  2 ** 149 - 3 ** 94 > 0 and (2 ** 149 - 3 ** 94) % 30809 == 0)
    cycles, longest, _ = census(30809, 12323600)
    expected = [(217, 1450, 708, gcd(217, 30809)), (30809, 2, 1, 30809)]
    expected += [(s, 149, 94, gcd(s, 30809)) for s in SEEDS_30809]
    checker.check('complete repaired denominator census through 400 times the offset',
                  cycles == expected and longest == 3143)
    separated(checker, 30809, SEEDS_30809, 149, 94)
    w = '11110010'
    checker.check('guard spacing is unit-specific on the named finite prefix',
                  residue(w) == 79 and 79 > F(259, 13)
                  and 11 <= F(6153, 551) <= F(259, 13)
                  and word(path(6153, len(w), 551)) == w)


def run(checker: Checker) -> None:
    prime_content(checker)
    source_carry(checker)
    expanding(checker)
    longer_union(checker)
    failure_controls(checker)
    print('Checked fixed-content returns, source-carry guards, expanding families and counterexamples.', flush=True)
    supplier_controls(checker)
    print('Checked complete denominator censuses and all-exponent separation for the listed native phases.', flush=True)
