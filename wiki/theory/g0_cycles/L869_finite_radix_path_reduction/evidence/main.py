"""Exact author controls for the finite rational-base path reduction."""

from __future__ import annotations

from fractions import Fraction
from itertools import product

from tools import Checker, evidence_parser


def value(word: str) -> Fraction:
    """Evaluate a word by the affine digit recurrence."""
    result = Fraction(0)
    for digit in word:
        result = (3 * result + int(digit)) / 2
    return result


def representation(n: int) -> str:
    """Construct the canonical finite word of a nonnegative integer."""
    if n < 0:
        raise ValueError('nonnegative integer required')
    result: list[str] = []
    while n:
        n, digit = divmod(2 * n, 3)
        result.append(str(digit))
    return ''.join(reversed(result))


def halve(word: str) -> tuple[str, int]:
    """Return the trimmed output and carry; accept only a zero carry."""
    carry = 0
    output: list[str] = []
    for digit in reversed(word):
        source = int(digit)
        target = (2 * source - carry) % 3
        carry = (2 * carry + 2 * target - source) // 3
        output.append(str(target))
    return ''.join(reversed(output)).lstrip('0'), carry


def fractional_credit(word: str) -> int:
    """Subtract the exact denominator exponent from the word length."""
    denominator = value(word).denominator
    if denominator == 1:
        raise ValueError('fractional credit requires a noninteger value')
    if denominator & (denominator - 1):
        raise ValueError('word value is not dyadic')
    return len(word) - (denominator.bit_length() - 1)


def word_controls(check: Checker, limit: int) -> None:
    """Compare carry arithmetic and fractional ranks on a finite word domain."""
    expected = (
        ((0, 0), (2, 1), (1, 0)),
        ((2, 2), (1, 1), (0, 0)),
        ((1, 2), (0, 1), (2, 2)),
    )
    for carry, row in enumerate(expected):
        for source, pair in enumerate(row):
            target = (2 * source - carry) % 3
            next_carry = (2 * carry + 2 * target - source) // 3
            check.check('complete carry table', ((target, next_carry)) == (pair))
    seen: dict[Fraction, str] = {}
    for length in range(1, limit + 1):
        for first, tail in product('12', product('012', repeat=length - 1)):
            word = first + ''.join(tail)
            x = value(word)
            check.check(f'distinct word value: {word}', x not in seen)
            seen[x] = word
            check.check('dyadic denominator bound', (2**length * x).denominator == 1)
            appended = word + '1'
            check.check('append arithmetic', (value(appended)) == ((3 * x + 1) / 2))
            output, carry = halve(word)
            check.check('terminal carry range', carry in (0, 1, 2))
            check.check(
                'terminal carry identity',
                (x) == (2 * value(output) - carry * Fraction(3, 2) ** length),
            )
            if carry == 0:
                check.check(
                    'trimmed positive output', bool(output) and len(output) <= length
                )
                check.check('accepted halving arithmetic', (value(output)) == (x / 2))
            if x.denominator == 1:
                continue
            credit = fractional_credit(word)
            check.check('fractional credit nonnegative', 0 <= credit < length)
            check.check(
                'append preserves credit', (fractional_credit(appended)) == (credit)
            )
            if carry == 0:
                new_credit = fractional_credit(output)
                removed = length - len(output)
                check.check(
                    'halving spends credit', (new_credit) == (credit - removed - 1)
                )
            for cap in range(5):
                for used in range(cap + 1):
                    rank = (cap + 1) * credit + cap - used
                    if used < cap:
                        next_rank = (
                            (cap + 1) * fractional_credit(appended) + cap - used - 1
                        )
                        check.check('append rank drop', (next_rank) == (rank - 1))
                    if carry == 0:
                        next_rank = (cap + 1) * fractional_credit(output) + cap
                        check.check('halving rank drop', 0 <= next_rank < rank)
    for x, word in seen.items():
        _, carry = halve(word)
        candidate = seen.get(x / 2)
        check.check(
            'halving domain agrees with independent value lookup',
            (carry == 0) == (candidate is not None and len(candidate) <= len(word)),
        )
    check.check('nonzero carry rejection witness', (halve('1')) == (('2', 1)))
    check.check('unguarded output is wrong', value('2') != value('1') / 2)
    check.check('regular threshold cutoff', Fraction(1, 2) * Fraction(3, 2) ** 5 > 3)


def integer_controls(check: Checker, limit: int) -> None:
    """Replay both actual integer branches and their canonical encodings."""
    previous_length = 0
    for n in range(1, limit + 1):
        word = representation(n)
        check.check('integer encoding', (value(word)) == (Fraction(n)))
        check.check('canonical leading digit', word.startswith('2'))
        check.check('monotone integer encoding length', len(word) >= previous_length)
        previous_length = len(word)
        if n % 2:
            check.check(
                'actual odd branch', (word + '1') == (representation((3 * n + 1) // 2))
            )
        else:
            output, carry = halve(word)
            check.check('actual even branch accepted', (carry) == (0))
            check.check('actual even branch', (output) == (representation(n // 2)))
    check.check('trivial cycle first word', (representation(1)) == ('2'))
    check.check('trivial cycle second word', (representation(2)) == ('21'))
    check.check('trivial cycle halving', (halve('21')) == (('2', 0)))


def main() -> int:
    """Run exact author controls and propagate the shared failure status."""
    args = evidence_parser(__doc__).parse_args()
    check = Checker()
    word_controls(check, 4 if args.quick else 7)
    integer_controls(check, 256 if args.quick else 4096)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
