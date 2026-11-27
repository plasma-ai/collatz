"""Exact finite cyclotomic-content checks; run from the repository root.

Command: uv run --no-sync python followed by this file's repository path.
The full deterministic domain is 128 squared ordered pairs of three-run
pieces, with proper powers excluded, and all complementary half-words of
lengths 2 through 6. Integer arithmetic only; standard library plus tools.
Runtime is seconds, with no file output. Infinite occurrence and all-H2
coverage are not checked. See the owning page for the mathematical scope.
"""

from collections import Counter
from itertools import product
from math import gcd

from tools import Checker, evidence_parser


def data(word):
    time = odd = deposit = 0
    for depth in word:
        deposit = 3**depth * deposit + 2 ** (time + depth)
        time += depth + 1
        odd += depth
    defect = 3**odd - 2**time
    return time, odd, deposit, defect, gcd(defect, deposit)


def nonpower(word):
    return not any(
        len(word) % period == 0
        and word[:period] * (len(word) // period) == word
        for period in range(1, len(word))
    )


def symbolic_phi4(word, odd_base, time_base):
    total = sum(word)
    odd = time = 0
    coefficients = Counter()
    for depth in word:
        quotient, remainder = divmod(total - odd - depth, 2 * odd_base)
        coefficients[remainder, time + depth + 2 * time_base * quotient] += (
            (-1) ** quotient
        )
        odd += depth
        time += depth + 1
    return not any(coefficients.values())


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    pieces = [
        (a,) * m + (b,) * n + (a,) * p
        for m, n, p in product(range(1, 5), repeat=3)
        for a, b in ((2, 3), (3, 2))
    ]
    words = set()
    positive_words = set()
    numerical_words = set()
    symbolic_words = set()
    rows = positive = numerical = symbolic = 0
    for left, right in product(pieces, repeat=2):
        word = left + right
        if not nonpower(word):
            continue
        rows += 1
        words.add(word)
        time, odd, deposit, defect, content = data(word)
        is_positive = abs(defect) + abs(deposit) < 2**time * content
        multiple = gcd(time, odd)
        has_factor = has_symbolic = False
        if multiple % 4 == 0:
            odd_base, time_base = odd // multiple, time // multiple
            divisor = 3 ** (2 * odd_base) + 2 ** (2 * time_base)
            has_factor = deposit % divisor == 0
            has_symbolic = symbolic_phi4(word, odd_base, time_base)
        positive += is_positive
        numerical += has_factor
        symbolic += has_symbolic
        if is_positive:
            positive_words.add(word)
        if has_factor:
            numerical_words.add(word)
        if has_symbolic:
            symbolic_words.add(word)
    checker.check('domain rows and distinct words', (rows, len(words)) == (16000, 11616))
    checker.check('positive census', (positive, len(positive_words)) == (48, 48))
    checker.check('numerical census', (numerical, len(numerical_words)) == (6, 6))
    checker.check('symbolic census', (symbolic, len(symbolic_words)) == (6, 6))
    checker.check('same six words', numerical_words == symbolic_words)
    checker.check('six positive and forty-two residual', numerical_words < positive_words)
    checker.check('residual count', len(positive_words - numerical_words) == 42)

    for digits, expected in (
        ('2323332223', (25, 35, 5, 115)),
        ('23223233', (20, 28, 4, 371)),
        ('32332222322', (26, 37, 1, 3017)),
    ):
        word = tuple(map(int, digits))
        time, odd, _, _, content = data(word)
        checker.check(f'witness data {digits}', (odd, time, gcd(odd, time), content) == expected)
        checker.check(f'witness classification {digits}', word in positive_words - numerical_words)
    for digits in ('3333223322223322', '3322333322332222', '3322223322333322'):
        word = tuple(map(int, digits))
        time, odd, deposit, _, content = data(word)
        checker.check(f'symbolic example {digits}', (odd, time, content) == (40, 56, 377165))
        checker.check(f'full factor {digits}', deposit % 75433 == 0 and symbolic_phi4(word, 5, 7))

    expected_calibration = {
        2: {1: 4},
        3: {1: 6, 44329: 2},
        4: {1: 16},
        5: {1: 30, 2376410641: 2},
        6: {1: 60, 2787761041: 4},
    }
    for length, expected in expected_calibration.items():
        divisor = (243**length - 128**length) // 115
        quotients = Counter()
        remainders = set()
        for half in product((0, 1), repeat=length):
            bits = half + tuple(1 - bit for bit in half)
            word = tuple(d for bit in bits for d in ((2, 3) if bit == 0 else (3, 2)))
            content = data(word)[-1]
            quotient, remainder = divmod(content, divisor)
            remainders.add(remainder)
            quotients[quotient] += 1
        checker.check(f'complement divisor length {length}', remainders == {0})
        checker.check(f'full content length {length}', dict(quotients) == expected)

    phi14 = sum((-1) ** i * 243 ** (6 - i) * 128**i for i in range(7))
    residue = 128 * pow(243, -1, 7) % 7
    checker.check('order exception', phi14 % 7 == 0 and residue == 6 and pow(residue, 2, 7) == 1)
    defect, deposit = 3**10 - 2**10, 55
    checker.check('product inference counterexample',
                  defect == 58025 and gcd(defect, deposit) == 55
                  and defect % 5 == 0 and defect % 55 == 0
                  and deposit % 5 == 0 and deposit % 55 == 0
                  and deposit % (5 * 55) != 0)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
