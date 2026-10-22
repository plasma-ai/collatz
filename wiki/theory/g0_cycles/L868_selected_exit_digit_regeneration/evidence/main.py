#!/usr/bin/env python3
"""Exact controls for binary-run regeneration at selected cap-four exits.

The all-parameter argument is in ../_proof.md. Literal trajectory checks
use small explicit family parameters; modular checks keep enormous
witnesses in their exact parameter form. No finite screen proves the
unbounded statement. Checks remain active under python -O.
"""

from __future__ import annotations

from collections.abc import Sequence
from itertools import pairwise

from tools import Checker, evidence_parser

P = 59_049
Q = 16_384
C = 91_897
D = 42_665
TYPES = ((4, 1), (1, 1), (2, 1), (3, 1))
WORD = tuple(bit for k, e in TYPES for bit in (1,) * k + (0,) * e)
LOW_BITS = 13
LOW_RESIDUE = 4_655
CONTINUATION_TYPES = ((4, 1), (1, 1), (3, 1), (1, 1))
CONTINUATION = tuple(bit for k, e in CONTINUATION_TYPES for bit in (1,) * k + (0,) * e)


def valuation(n: int, prime: int) -> int:
    """Return an exact finite valuation, rejecting the zero exception."""
    if n == 0:
        raise ValueError('zero has no finite valuation')
    n = abs(n)
    count = 0
    while n % prime == 0:
        n //= prime
        count += 1
    return count


def free_three(n: int) -> int:
    """Remove every factor of three from a nonzero absolute integer."""
    return abs(n) // 3 ** valuation(n, 3)


def step(n: int) -> int:
    """Apply the shortcut Collatz map, including signed controls."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def affine(word: Sequence[int]) -> tuple[int, int, int]:
    """Compose the literal affine maps without using the family formula."""
    p, q, c = 1, 1, 0
    for bit in word:
        if bit:
            p, c = 3 * p, 3 * c + q
        q *= 2
    return p, q, c


def literal(word: Sequence[int], x: int) -> tuple[int, int] | None:
    """Check every prescribed parity and the odd endpoint; return its minimum."""
    minimum: int | None = None
    for bit in word:
        if x % 2 != bit:
            return None
        x = step(x)
        minimum = x if minimum is None else min(minimum, x)
    if x % 2 == 0 or minimum is None:
        return None
    return x, minimum


def raw_type(x: int) -> tuple[int, int]:
    """Determine the next complete raw type at a positive odd anchor."""
    if x <= 0 or x % 2 == 0:
        raise ValueError('a raw type needs a positive odd anchor')
    k = valuation(x + 1, 2)
    top = 3**k * ((x + 1) >> k) - 1
    return k, valuation(top, 2)


def profile(x: int, bit: str = '1') -> list[tuple[int, int]]:
    """List maximal runs by decreasing length and least-significant position."""
    digits = bin(x)[2:][::-1]
    result: list[tuple[int, int]] = []
    start = 0
    while start < len(digits):
        if digits[start] != bit:
            start += 1
            continue
        end = start + 1
        while end < len(digits) and digits[end] == bit:
            end += 1
        result.append((end - start, start))
        start = end
    return sorted(result, reverse=True)


def selected(x: int) -> tuple[tuple[int, ...], int]:
    """Construct the first complete raw-run word reaching the input height."""
    h = x.bit_length()
    word: list[int] = []
    y = x
    while len(word) < h:
        for parity in (1, 0):
            while y % 2 == parity:
                word.append(parity)
                y = step(y)
                if len(word) > 100_000:
                    raise RuntimeError('selected-word guard exhausted')
    return tuple(word), y


def compressed_selection(x: int) -> tuple[tuple[int, ...], int, int]:
    """Try the shortest expanding prefix whose maximal copies reach the height.

    Search only through the first height-selected raw boundary; if no
    prefix qualifies, use that complete word. This local repair supplies
    no cross-word rank. A selected zero is rejected explicitly.
    """
    h = x.bit_length()
    word: list[int] = []
    y = x
    while len(word) < h:
        for parity in (1, 0):
            while y % 2 == parity:
                word.append(parity)
                y = step(y)
                if len(word) > 100_000:
                    raise RuntimeError('compressed-selection guard exhausted')
        p, q, c = affine(word)
        if p <= q and len(word) < h:
            continue
        coordinate = (p - q) * x + c
        if coordinate == 0:
            raise ArithmeticError('selected positive zero requires separate treatment')
        copies = (valuation(coordinate, 2) - 1) // len(word)
        if p > q and copies * len(word) >= h:
            break
    actual = literal(word * copies, x)
    if actual is None:
        raise ArithmeticError('compressed copy count is not literal')
    return tuple(word), copies, actual[0]


def constants(checker: Checker) -> None:
    """Recompute the finite algebraic constants used by the symbolic proof."""
    checker.check('word constants', affine(WORD) == (P, Q, C))
    checker.check('word counts', len(WORD) == 14 and sum(WORD) == 10)
    checker.check('positive slope', D == P - Q and P > 3 * Q)
    checker.check('height brackets', D < 2 * 41_472 and D > 41_472)
    checker.check('height lower margin', (2 * 41_472 - D) * 4 > C)
    checker.check('integral height period', pow(2, 1_716, D) == 1)
    checker.check('integral first height', 81 * pow(2, 1_045, D) % D == C % D)
    checker.check('height increments', 14 * 858 == 7 * 1_716)
    checker.check('run-size constant', D + C < 2**18 and C % D != 0)
    checker.check('fixed low raw class', D * 47 + C == 2**21)
    checker.check('raw coordinate switch', 65 * D - 49 * C == -27 * 64 * 1_001)
    checker.check('exponent multiplier depth', pow(3, 8_580, 32) == 17)
    checker.check('exit low class', (D * LOW_RESIDUE + C) % 2**13 == 512)
    checker.check('even repetitions', 74 % 2 == 0 and 858 % 2 == 0)
    boundary = 0
    prefix_depths = []
    for k, e in TYPES:
        boundary += k + e
        p, q, c = affine(WORD[:boundary])
        checker.check(f'expanding prefix at {boundary}', p > q and c > 0)
        if boundary < len(WORD):
            prefix_depths.append(valuation((p - q) * 47 + c, 2))
    checker.check('shorter compressed prefixes', prefix_depths == [6, 9, 13])
    checker.check('trivial positive cycle control', literal((1, 0), 1) == (1, 1))
    checker.check('negative cycle control', literal((1, 1, 0), -5) == (-5, -10))


def family(checker: Checker, t: int) -> None:
    """Reconstruct a complete selected exit and its following raw switch."""
    r = 74 + 858 * t
    h = 14 * r
    numerator = 81 * 2 ** (h + 9) - C
    x, remainder = divmod(numerator, D)
    y_numerator = 81 * 512 * P**r - C
    y, y_remainder = divmod(y_numerator, D)
    word = WORD * r
    checker.check(f'family {t}: inputs', remainder == y_remainder == 0 and x > 1)
    checker.check(f'family {t}: height', x.bit_length() == h)
    checker.check(f'family {t}: growth', y > 3**r * x)
    actual = literal(word, x)
    checker.check(f'family {t}: literal exit and floor', actual is not None)
    if actual is not None:
        checker.check(f'family {t}: exact exit', actual[0] == y and actual[1] > x)
    checker.check(f'family {t}: exact word selection', selected(x) == (word, y))
    p, q, c = affine(word)
    checker.check(f'family {t}: composed affine', (p, q) == (P**r, Q**r))
    checker.check(f'family {t}: affine endpoint', p * x + c == q * y)
    coordinate = (p - q) * x + c
    checker.check(f'family {t}: selected valuation', valuation(coordinate, 2) == h + 9)
    checker.check(
        f'family {t}: selected copies', (valuation(coordinate, 2) - 1) // h == 1
    )
    checker.check(f'family {t}: next selected copy fails', literal(word, y) is None)
    checker.check(
        f'family {t}: exact primitive copies', (valuation(D * x + C, 2) - 1) // 14 == r
    )
    checker.check(f'family {t}: next primitive copy fails', literal(WORD, y) is None)
    for label, z in (('input', x), ('exit', y)):
        checker.check(f'family {t}: {label} raw type', raw_type(z) == (4, 1))
        checker.check(
            f'family {t}: {label} raw valuations',
            (valuation(49 * z + 65, 2), valuation(49 * z + 65, 3)) == (6, 3),
        )
        checker.check(f'family {t}: {label} three-unit', z % 3 == 1)
    checker.check(
        f'family {t}: input digit runs',
        max(profile(x)[0][0], profile(x, '0')[0][0]) <= 17,
    )
    checker.check(f'family {t}: exit residue', y % 2**13 == LOW_RESIDUE)
    checker.check(
        f'family {t}: primitive decrease',
        (free_three(D * x + C), free_three(D * y + C)) == (2 ** (h + 9), 512),
    )
    following = literal((1, 1, 1, 1, 0), y)
    checker.check(f'family {t}: following raw step', following is not None)
    if following is not None:
        z, minimum = following
        checker.check(f'family {t}: following floor', minimum > y)
        checker.check(
            f'family {t}: following switch cost',
            free_three(D * z + C) == 2 * (8 * 3 ** (10 * r + 5) - 1_001) > 512,
        )
    if t == 1:
        checker.check(
            'retained large ordinal witness',
            (x.bit_length(), y.bit_length(), profile(x)[0][0], profile(y)[0][0])
            == (13_048, 14_772, 10, 15),
        )
    checker.check(
        f'family {t}: compressed local repair',
        compressed_selection(x) == (WORD, r, y),
    )


def exit_residue(t: int, bits: int) -> int:
    """Compute an exit residue without materializing its enormous integer."""
    modulus = 1 << bits
    return (
        (81 * 512 * pow(P, 74 + 858 * t, modulus) - C) * pow(D, -1, modulus) % modulus
    )


def parameter_for_residue(target: int, bits: int) -> int:
    """Lift the unique parameter class one bit at a time, failing if absent."""
    if bits < LOW_BITS or target % 2**LOW_BITS != LOW_RESIDUE:
        raise ValueError('target is outside the exit residue class')
    t = 0
    for bit in range(bits - LOW_BITS):
        precision = LOW_BITS + bit + 1
        if exit_residue(t, precision) != target % 2**precision:
            t += 1 << bit
        if exit_residue(t, precision) != target % 2**precision:
            raise ArithmeticError('exit residue lift failed')
    return t


def modular_controls(checker: Checker, max_bits: int) -> None:
    """Check finite bijections and a symbolic long-run witness by modular powers."""
    for b in range(1, max_bits + 1):
        residues = {exit_residue(t, LOW_BITS + b) for t in range(1 << b)}
        expected = {LOW_RESIDUE + (j << LOW_BITS) for j in range(1 << b)}
        checker.check(f'exit residue bijection at {b}', residues == expected)
    for s, t in ((0, 1), (0, 2), (3, 11), (1, 65), (5, 1_029)):
        difference = (exit_residue(t, 32) - exit_residue(s, 32)) % 2**32
        checker.check(
            f'isometry control {s},{t}',
            valuation(difference, 2) == 13 + valuation(t - s, 2),
        )
    length = 18
    target = LOW_RESIDUE + ((1 << length) - 1) * 2**LOW_BITS
    t = parameter_for_residue(target, LOW_BITS + length)
    checker.check('symbolic long-run parameter', t == 206_324)
    checker.check('symbolic long-run output', exit_residue(t, 31) == target)
    checker.check('symbolic long-run height', 14 * (74 + 858 * t) == 2_478_364_924)
    checker.check('long-run class recurs', exit_residue(t + 2**length, 31) == target)


def continuation_controls(checker: Checker) -> None:
    """Check the finite-prefix continuation used in the associated route account."""
    prefix_p, prefix_q, prefix_c = affine(CONTINUATION)
    prefix_anchor = (
        (prefix_q - prefix_c) * pow(prefix_p, -1, 2 * prefix_q) % (2 * prefix_q)
    )
    checker.check(
        'fixed exit parity prefix',
        prefix_anchor % 2**LOW_BITS == LOW_RESIDUE
        and literal(CONTINUATION, prefix_anchor) is not None,
    )
    checker.check('fixed prefix length', len(CONTINUATION) == LOW_BITS)
    boundary = 0
    for k, e in CONTINUATION_TYPES:
        boundary += k + e
        p, q, c = affine(CONTINUATION[:boundary])
        checker.check(f'continuation slope at {boundary}', p > q and c > 0)
    for repeats in (1, 2, 8, 16):
        word = CONTINUATION + (1, 1, 0) * repeats
        p, q, c = affine(word)
        precision = len(word) + 1
        cylinder = (q - c) * pow(p, -1, 2 * q) % (2 * q)
        checker.check(
            f'continuation {repeats}: cylinder', cylinder % 2**LOW_BITS == LOW_RESIDUE
        )
        target = cylinder + ((1 << 18) - 1) * 2**precision
        bits = precision + 18
        t = parameter_for_residue(target, bits)
        checker.check(
            f'continuation {repeats}: family intersection',
            exit_residue(t, bits) == target,
        )
        actual = literal(word, target)
        checker.check(
            f'continuation {repeats}: parities and floor',
            actual is not None and actual[1] > target,
        )
        checker.check(
            f'continuation {repeats}: high run',
            (target >> precision) & ((1 << 18) - 1) == (1 << 18) - 1,
        )


def finite_rank_witnesses(checker: Checker) -> None:
    """Replay the complete finite rank failures with their original floors."""
    for original, chain, cap in (
        (47, (47, 91, 175, 167), 4),
        (827_503, (827_503, 9_554_395, 6_128_635), 5),
    ):
        observed = raw_type(original)[0]
        observed_values = [observed]
        for x, y in pairwise(chain):
            word, endpoint = selected(x)
            p, q, c = affine(word)
            coordinate = (p - q) * x + c
            copies = (valuation(coordinate, 2) - 1) // len(word)
            actual = literal(word * copies, x)
            checker.check(
                f'small exit {x}',
                endpoint == y
                and copies == 1
                and actual is not None
                and actual[0] == y
                and actual[1] > original,
            )
            climbs = [len(run) for run in ''.join(map(str, word)).split('0')]
            observed = max(observed, max(climbs), raw_type(y)[0])
            observed_values.append(observed)
            checker.check(f'small exit {x}: cap', observed <= cap)
        if original == 827_503:
            checker.check(
                'ordinal increases with fixed observed cap',
                profile(6_128_635) > profile(9_554_395)
                and observed_values == [4, 5, 5],
            )
        else:
            checker.check(
                'suffix witness keeps observed cap', observed_values == [4, 4, 4, 4]
            )
    checker.check('suffix witness', bin(175)[2:] == '10' + bin(47)[2:])
    checker.check(
        'compensated rank at 47', max((47).bit_length(), 2 * profile(47)[0][0]) == 8
    )
    checker.check(
        'compensated rank at 175',
        max((175).bit_length(), 2 * profile(175)[0][0]) == 8
        and profile(175) > profile(47),
    )
    checker.check(
        'frozen-word selected switch',
        free_three(D * 175 + C) == 128 and free_three(D * 167 + C) == 7_216_952,
    )
    ranks, exit_ranks = [], []
    for x, expected in ((31, 121), (121, 175), (175, 167)):
        word, copies, y = compressed_selection(x)
        p, q, c = affine(word)
        ranks.append(free_three((p - q) * x + c))
        exit_ranks.append(free_three((p - q) * y + c))
        checker.check(f'compressed small control {x}', copies == 1 and y == expected)
    checker.check('compressed moving-coordinate failure', ranks == [640, 1024, 2048])
    checker.check('compressed residual-coordinate failure', exit_ranks == [10, 2, 8])


def main() -> int:
    """Run exact symbolic constants, literal witnesses and modular controls."""
    args = evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    constants(checker)
    for t in (0, 1) if args.quick else (0, 1, 2, 3):
        family(checker, t)
    modular_controls(checker, 8 if args.quick else 12)
    continuation_controls(checker)
    finite_rank_witnesses(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
