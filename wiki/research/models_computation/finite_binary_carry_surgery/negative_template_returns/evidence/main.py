"""Exact evidence for guarded negative-template returns.

Checks six initial block families, full residue guards, all binary block
strings of lengths 1..10, finite affine minimum certificates, and named
literal witnesses/controls. Also checks the fixed-content maximum returns,
source-carry repair, expanding families at r=0..40, exact additional-return
prefix inequalities, complete denominator censuses and all-exponent pair
separation on the listed native phases. Integers and Fraction only; no
external inputs. The evidence index states every census domain.
The written arguments, not the census, supply the infinite conditional scope.
No universal ordinary-source selection or unsearched catalogue is checked.
Normally a few minutes. --quick retains the same full input domain.
From the repository root:
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py
"""

from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser
from util.closed_returns import run as check_closed_returns


# name, chart slope, reference, common following prefix, source/output pairs,
# exact full guard residues/moduli, positive census size, eligible census size,
# minimum threshold for that census, three-block minimum lower bound.
FAMILIES = (
    ('short', F(1, 2), -4, '0',
     (('011', '101'), ('01011', '11100')),
     ((6, 16), (50, 64)), 1359, 1349, F(23, 5), 11),
    ('expanding', F(9, 8), -17, '111',
     (('11110111000', '11110111000'), ('1110110110100', '0111111100010')),
     ((16367, 16384), (49831, 65536)), 1910, 1910, F(0), 11),
    ('reciprocal', F(2, 3), -91, '',
     (('10001111011', '10001111011'), ('0011101101101101', '1111101101011000')),
     ((6053, 6144), (43676, 196608)), 1579, 1579, F(0), 11),
    ('winding', F(1, 2), -37, '1',
     (('11011100011', '11011100011'), ('11000111' * 3, '111100111111011011010000')),
     ((4059, 4096), (30973379, 33554432)), 1857, 1857, F(0), 11),
    ('prefix', F(3, 8), -10, '011',
     (('011', '011'), ('011101011011011011010011101', '111101011110111001010101001')),
     ((54, 64), (963563662, 1073741824)), 136, 136, F(0), 11),
    ('endpoint', F(1, 2), -1, '1',
     (('1', '1'), ('1010000001101', '0001110110000')),
     ((3, 4), (8817, 16384)), 2026, 17, F(7, 5), 3),
)


def affine(word: str, multiplier: int = 3) -> tuple[int, int, int]:
    a, c, d = 1, 0, 1
    for bit in word:
        if bit == '1':
            a, c = multiplier * a, multiplier * c + d
        elif bit != '0':
            raise ValueError('nonbinary word')
        d *= 2
    return a, c, d


def prefixes(word: str) -> list[tuple[F, F]]:
    a, c, d = 1, 0, 1
    result = [(F(1), F(0))]
    for bit in word:
        if bit == '1':
            a, c = 3 * a, 3 * c + d
        d *= 2
        result.append((F(a, d), F(c, d)))
    return result


def residue(word: str) -> int:
    # Extend the same source residue one physical parity at a time.
    z = 0
    a, c, d = 1, 0, 1
    for bit in word:
        if ((a * z + c) // d) % 2 != int(bit):
            z += d
        if bit == '1':
            a, c = 3 * a, 3 * c + d
        d *= 2
    return z


def path(x: int, length: int, offset: int = 1, multiplier: int = 3) -> list[int]:
    rows = [x]
    for _ in range(length):
        numerator = multiplier * x + offset if x % 2 else x
        if numerator % 2:
            raise ValueError('nonintegral physical step')
        x = numerator // 2
        rows.append(x)
    return rows


def word_of(rows: list[int]) -> str:
    return ''.join(str(x % 2) for x in rows[:-1])


def point(word: str) -> F:
    a, c, d = affine(word)
    return F(c, d - a)


def infeasible(constraints: list[tuple[F, F]]) -> tuple[bool, F | None, F | None]:
    lower = upper = None
    for a, b in constraints:
        if a == 0:
            if b < 0:
                return True, None, None
        elif a > 0:
            bound = -b / a
            lower = bound if lower is None else max(lower, bound)
        else:
            bound = -b / a
            upper = bound if upper is None else min(upper, bound)
    return lower is not None and upper is not None and lower > upper, lower, upper


def minimum_windows(checker: Checker, family: tuple, lower: int) -> tuple[int, int, int]:
    name, rho, v, tail, blocks, *_ = family
    count = real_closed = integer_closed = 0
    for letters in product(range(2), repeat=3):
        w = ''.join(blocks[j][0] for j in letters)
        u = ''.join(blocks[j][1] for j in letters)
        source = prefixes(w)
        output = [(a * rho, a * (1 - rho) * v + b) for a, b in prefixes(u)]
        begin = len(blocks[letters[0]][0])
        end = begin + len(blocks[letters[1]][0])
        for mark in range(begin, end):
            count += 1
            ma, mb = source[mark]
            constraints = [(ma, mb - lower)]
            constraints += [(a - ma, b - mb) for a, b in source + output]
            closed, lo, hi = infeasible(constraints)
            if closed:
                real_closed += 1
                continue
            # Append the following source guard before intersecting integers.
            guarded = w + tail
            z, modulus = residue(guarded), 2 ** len(guarded)
            odd_denominator = rho.denominator
            while odd_denominator % 2 == 0:
                odd_denominator //= 2
            for lift in range(odd_denominator):
                if (z + lift * modulus - v) % odd_denominator == 0:
                    z += lift * modulus
                    modulus *= odd_denominator
                    break
            if lo is None or hi is None:
                checker.check(f'{name} bounded remaining minimum interval', False)
                continue
            shift = (lo - z) / modulus
            first = z + (-(-shift.numerator // shift.denominator)) * modulus
            if checker.check(f'{name} original-source residue excludes window {letters}/{mark}',
                             first >= lo and first > hi):
                integer_closed += 1
    checker.check(f'{name} complete minimum windows at {lower}',
                  count == real_closed + integer_closed)
    return count, real_closed, integer_closed


def check_family(checker: Checker, family: tuple) -> None:
    name, rho, v, tail, blocks, guards, expected_positive, expected_eligible, threshold, lower = family
    for (w, u), (z, modulus) in zip(blocks, guards, strict=True):
        a, c, d = affine(w)
        ap, cp, dp = affine(u)
        checker.check(f'{name} exact type and chart identity {w}',
                      (a, d) == (ap, dp)
                      and F(cp) == rho * c + (1 - rho) * v * (d - a))
        source_modulus = 2 ** (len(w) + len(tail))
        checker.check(f'{name} original-source guard {w}',
                      z % source_modulus == residue(w + tail)
                      and modulus % source_modulus == 0
                      and F(modulus) * rho % (2 ** len(u)) == 0)
        if name == 'reciprocal':
            checker.check('reciprocal guard paid by actual odd predecessor',
                          all(pair[0].endswith('1') for pair in blocks)
                          and z % 3 == 2 and modulus == 3 * source_modulus)
        else:
            checker.check(f'{name} following prefix supplied by every block',
                          all(pair[0].startswith(tail) for pair in blocks)
                          and modulus == source_modulus)
        for lift in (0, 1, 10):
            x = z + lift * modulus
            y = rho * x + (1 - rho) * v
            if not checker.check(f'{name} integral chart at lift {lift}', y.denominator == 1):
                continue
            xs, ys = path(x, len(w)), path(y.numerator, len(u))
            checker.check(f'{name} physical source/output words at lift {lift}',
                          word_of(xs) == w and word_of(ys) == u
                          and ys[-1] == rho * xs[-1] + (1 - rho) * v)

    tested = positive = eligible = lower_nondescents = 0
    for length in range(1, 11):
        for letters in product(range(2), repeat=length):
            tested += 1
            w = ''.join(blocks[j][0] for j in letters)
            u = ''.join(blocks[j][1] for j in letters)
            x = point(w)
            if x <= 0:
                continue
            positive += 1
            q = x.denominator
            xs = path(x.numerator, len(w), q)
            y = rho * x.numerator + (1 - rho) * v * q
            if not checker.check(f'{name} rational guard {length}/{letters}', y.denominator == 1):
                continue
            ys = path(y.numerator, len(u), q)
            checker.check(f'{name} native closed paths {length}/{letters}',
                          word_of(xs) == w and xs[-1] == xs[0]
                          and word_of(ys) == u and ys[-1] == ys[0]
                          and min(ys) > 0 and gcd(ys[0], q) == 1)
            minimum = F(min(xs), q)
            if minimum > threshold:
                eligible += 1
                checker.check(f'{name} finite minimum descent {length}/{letters}', min(ys) < min(xs))
                if name == 'endpoint':
                    checker.check(f'{name} finite maximum descent {length}/{letters}', max(ys) < max(xs))
            elif min(ys) >= min(xs):
                lower_nondescents += 1
            if name == 'prefix':
                position = 0
                for j in letters:
                    size = len(blocks[j][0])
                    checker.check('native -5 block-start comparison',
                                  ys[position] < min(xs[position:position + size]))
                    position += size
    checker.check(f'{name} exact census coverage',
                  (tested, positive, eligible) == (2046, expected_positive, expected_eligible))
    if name == 'endpoint':
        checker.check('native -1 retained low-minimum failures', lower_nondescents == 407)
    expected_cases = 4 * sum(len(w) for w, _ in blocks)
    counts = minimum_windows(checker, family, lower)
    checker.check(f'{name} all real cases close at stated minimum', counts == (expected_cases, expected_cases, 0))


def check_prefixes_and_witnesses(checker: Checker) -> None:
    _, _, _, _, blocks, *_ = FAMILIES[5]
    w, u = blocks[1]
    source = prefixes(w)
    ma, mb = F(9, 512), F(7, 512)
    checker.check('native -1 valley is minimum for every t>=1',
                  source[9] == (ma, mb)
                  and all(a >= ma and a + b >= ma + mb for a, b in source))
    checker.check('native -1 endpoint suffix', affine('1101') == (27, 23, 16))
    thresholds = []
    for a, b in prefixes(u):
        if checker.check('native -1 prefix height slope', a / 2 < 1):
            thresholds.append((b - a / 2) / (1 - a / 2))
    checker.check('native -1 exact height threshold and phase',
                  len(thresholds) == 14 and max(thresholds) == thresholds[9] == F(343, 71))
    checker.check('native -1 low-threshold integer cases',
                  minimum_windows(checker, FAMILIES[5], 1) == (56, 54, 2))
    for source_word, _ in FAMILIES[4][4]:
        checker.check('native -5 sufficient prefix inequality',
                      all(a >= F(3, 8) and b >= 0 for a, b in prefixes(source_word)))
    checker.check('native -5 exact least prefix multiplier',
                  min(a for a, _ in prefixes(FAMILIES[4][4][1][0])) == F(1594323, 4194304))

    alternative = '1010000100011'
    replacement = '0001111010000'
    window = '1' + alternative + '1'
    output = '1' + replacement + '1'
    xs = path(42827, len(window) + 1)
    ys = path((42827 - 1) // 2, len(output))
    checker.check('alternative return full following-one guard and literal window',
                  word_of(xs) == window + '1' and word_of(ys) == output
                  and ys[-1] == F(xs[-2] - 1, 2)
                  and min(xs) == 847 and min(ys) == 953)

    p7, u7 = '10100000001101', '00011101000100'
    checker.check('longer native -1 exact return identity',
                  affine(p7) == (243, 23741, 16384)
                  and affine(u7) == (243, 3800, 16384)
                  and 2 * 3800 == 23741 - (16384 - 243))
    x = point(p7)
    xs, ys = path(x.numerator, len(p7), x.denominator), path((x.numerator - x.denominator) // 2, len(u7), x.denominator)
    checker.check('longer native -1 rational first test',
                  word_of(xs) == p7 and word_of(ys) == u7 and xs[-1] == xs[0]
                  and ys[-1] == ys[0] and F(min(xs), x.denominator) == F(319, 16141)
                  and F(min(ys), x.denominator) == F(475, 16141))

    xs, ys, vs = path(4079, 11), path(2031, 11), path(-17, 11)
    checker.check('literal 4079 mean path and defect',
                  all(2 * y == x + v for x, y, v in zip(xs, ys, vs, strict=True))
                  and xs[-1] == 4357 and ys[-1] == 2170 and ys[-1] - ys[0] == 139)
    xx, yy = path(4357, 11), path(2170, 11)
    a, c, d = affine(word_of(xx))
    ap, cp, dp = affine(word_of(yy))
    checker.check('eleven-step changed-word continuation is a class identity',
                  xx[-1] == 173 and yy[-1] == 86 and (a, d) == (ap, dp)
                  and -17 * a + 2 * cp == c - d)


def check_minimum_guards(checker: Checker) -> None:
    r = '111100111111011011010000'
    checker.check('obstruction word ordinary residue', residue(r) == 15486671)
    a, c, d = affine(r)
    checker.check('obstruction word cannot start at an ordinary global minimum',
                  F(c, d - a) == F(131, 13) < residue(r))
    excluded = []
    survivors = 0
    for i, bit in enumerate(r):
        w = r[:i] + str(1 - int(bit))
        upper = [b / (1 - a) for a, b in prefixes(w) if a < 1]
        z, modulus = residue(w), 2 ** len(w)
        first = z + max(0, (11 - z + modulus - 1) // modulus) * modulus
        if upper and first > min(upper):
            excluded.append(w)
        else:
            survivors += 1
            checker.check(f'unbounded first-exit class {w}', not upper)
    checker.check('all first-exit minimum guards',
                  excluded == ['0', '10', '1111000', '11110010'] and survivors == 20)
    for n in (3, 5, 7, 9):
        checker.check(f'ordinary nonterminal minimum excludes {n}', min(path(n, 20)) < n)


def check_controls(checker: Checker) -> None:
    controls = (
        (-1, 3, [5, 7, 10]),
        (-1, 3, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (1, 5, [13, 33, 83, 208, 104, 52, 26]),
        (1, 5, [17, 43, 108, 54, 27, 68, 34]),
        (5, 3, [19, 31, 49, 76, 38]),
        (7, 3, [5, 11, 20, 10]),
    )
    for offset, multiplier, rows in controls:
        checker.check(f'native control {rows[0]} offset {offset} multiplier {multiplier}',
                      path(rows[0], len(rows), offset, multiplier) == rows + rows[:1])
    checker.check('terminal repeats have zero excess', 2 * sum(x % 2 for x in [1, 2] * 4) == 8)
    for family in FAMILIES[1:]:
        name, rho, v, _, blocks, *_ = family
        n = -v
        rows = path(n, len(blocks[0][0]), -1)
        checker.check(f'{name} signed native template remains fixed',
                      rows[-1] == n and rho * n - (1 - rho) * v == n)
        a, c, d = affine(blocks[0][0], multiplier=5)
        checker.check(f'{name} multiplier-five commutation fails',
                      F(c) != rho * c + (1 - rho) * v * (d - a))
    for family in FAMILIES[:2]:
        _, rho, v, _, blocks, *_ = family
        w = ''.join(pair[0] for pair in blocks)
        u = ''.join(pair[1] for pair in blocks)
        x = point(w)
        for scale in (1, 5):
            q = scale * x.denominator
            n = scale * x.numerator
            chart = rho * n + (1 - rho) * v * q
            if not checker.check('scaled offset chart remains integral', chart.denominator == 1):
                continue
            xs, ys = path(n, len(w), q), path(chart.numerator, len(u), q)
            checker.check('scaling retains the scaled offset and physical words',
                          word_of(xs) == w and word_of(ys) == u
                          and xs[-1] == n and ys[-1] == chart)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    for family in FAMILIES:
        check_family(checker, family)
        print(f'Checked {family[0]}: all 2046 block strings, full guards and minimum windows.')
    check_prefixes_and_witnesses(checker)
    check_minimum_guards(checker)
    check_controls(checker)
    check_closed_returns(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
