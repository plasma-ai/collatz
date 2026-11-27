"""Check the sharp height witness, carry identities, and native cycles exactly."""

from fractions import Fraction
import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def numerators(word):
    result = []
    for i in range(len(word)):
        total = 0
        exponent = 0
        for j in range(len(word)):
            total += 3 ** (len(word) - 1 - j) * 2**exponent
            exponent += word[(i + j) % len(word)]
        result.append(total)
    return result


def residues(xs, modulus):
    result = []
    for x in xs:
        value = x.numerator * pow(x.denominator, -1, modulus) % modulus
        if value % 2 == 0:
            value += modulus
        result.append(value)
    return result


def digit(e, k, base=3):
    return (-k * pow(2**e, -1, base)) % base


def update(word, row, base=3):
    digits = [digit(e, k, base) for e, k in zip(word, row, strict=True)]
    result = []
    for i, e in enumerate(word):
        numerator = row[i] + 2**e * digits[i]
        require(numerator % base == 0, 'digit division exact')
        result.append(numerator // base - digits[i - 1])
    return result


def carry_rows(xs, word, depth, base=3, offset=1):
    result = []
    for t in range(depth + 1):
        modulus = base**t
        reps = residues(xs, modulus)
        row = []
        for i, e in enumerate(word):
            numerator = 2**e * reps[(i + 1) % len(word)] - base * reps[i] - offset
            require(numerator % (2 * modulus) == 0, 'carry quotient exact')
            row.append(numerator // (2 * modulus))
        if result:
            require(update(word, result[-1], base) == row, 'synchronized recurrence')
        result.append(row)
    return result


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    data = json.loads((Path(__file__).parent / 'assets/height_word.json').read_text())
    require(data['blocks'] == [2, 2, 3, 2, 2, 3, 2], 'specified block itinerary')
    word = [e for count in data['blocks'] for e in [1] + [2] * count]
    require(
        all(word != word[j:] + word[:j] for j in range(1, len(word))), 'primitive word'
    )
    denominator = 2 ** sum(word) - 3 ** len(word)
    require(
        (len(word), sum(word), denominator) == (23, 39, 455612635061),
        'word and conductor',
    )
    nums = numerators(word)
    xs = [Fraction(n, denominator) for n in nums]
    require(min(nums) == 1378135377575 and max(nums) == 2724889695541, 'exact extrema')
    require(3 < min(xs) and max(xs) < 6, 'physical cutoff is one')
    rows = carry_rows(xs, word, 2)
    require(rows[0] == [2 ** (e - 1) - 2 for e in word], 'prescribed initial row')
    expected = [k for count in data['blocks'] for k in [1, -2] + [0] * (count - 1)]
    require(rows[1] == expected, 'exact first carry row')
    for t, row in enumerate(rows):
        reps = residues(xs, 3**t)
        tails = [(x - r) / (2 * 3**t) for x, r in zip(xs, reps, strict=True)]
        for i, e in enumerate(word):
            require(
                2**e * xs[(i + 1) % len(word)] == 3 * xs[i] + 1, 'literal unit equation'
            )
            require(
                row[i] == 3 * tails[i] - 2**e * tails[(i + 1) % len(word)],
                'tail conjugacy',
            )
            require(-2 <= row[i] < 2**e, 'carry bounds')
        weights = []
        exponent = 0
        for j, e in enumerate(word):
            weights.append(3 ** (len(word) - 1 - j) * 2**exponent)
            exponent += e
        require(
            sum(a * k for a, k in zip(weights, row, strict=True))
            == -denominator * tails[0],
            'exact weighted identity',
        )
        if t == 1:
            require(min(tails) > 0, 'all tails positive at physical height')
        if t == 2:
            require(min(tails) < 0, 'negative tail after one extra digit')

    require(update([3], [5]) == [5], 'zero-class formal row outside domain is fixed')
    require(update([2], [-1]) == [0], 'same-class positive tail contracts')
    require(
        update([1, 2, 2], [1, -1, -1]) == [0, 0, 0], 'wrong initial row can collide'
    )
    controls = [
        (3, -1, [5, 7], [1, 2], -1, 2),
        (3, -1, [17, 25, 37, 55, 41, 61, 91], [1, 1, 1, 2, 1, 1, 4], -139, 4),
        (5, 1, [13, 33, 83], [1, 1, 5], 3, 3),
        (5, 1, [17, 43, 27], [1, 3, 3], 3, 2),
    ]
    for base, offset, values, exponents, conductor, depth in controls:
        require(
            2 ** sum(exponents) - base ** len(exponents) == conductor,
            'native conductor',
        )
        for i, e in enumerate(exponents):
            require(
                2**e * values[(i + 1) % len(values)] == base * values[i] + offset,
                'native literal edge',
            )
        rr = carry_rows(list(map(Fraction, values)), exponents, depth, base, offset)
        require(
            rr[0] == [(2**e - base - offset) // 2 for e in exponents],
            'native initial carries',
        )
        require(
            all(any(k != 0 for k in row) for row in rr[:-1]),
            'native first zero not earlier',
        )
        require(all(k == 0 for k in rr[-1]), 'native control reaches zero')
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
