"""Exact calibration and literal replays for L4523 and L4524.

Run from the repository root with uv run --no-sync python <this path>.
All arithmetic is integral or rational. Infinite claims use the written
proofs; the three long controlled futures are finite ordinary fixtures.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise

from tools import Checker, evidence_parser

LONG_WORD = '11111111111111010010010001010000001110100110010101111010100110110'
SHORT_WORD = '111111010100110'


def require(condition: bool, message: str) -> None:
    """Keep every mathematical failure active under Python optimization."""
    if not condition:
        raise ValueError(message)


def step(n: int, multiplier: int = 3, carry: int = 1) -> int:
    """Evaluate one literal shortcut step, including the cousin controls."""
    return (multiplier * n + carry) // 2 if n % 2 else n // 2


def depth_core(n: int) -> tuple[int, int]:
    """Decompose n+1 into its power of two and positive odd part."""
    z = n + 1
    depth = (z & -z).bit_length() - 1
    return depth, z >> depth


def height(n: int, power: int = 9) -> int:
    """Evaluate the weighted integer height."""
    depth, core = depth_core(n)
    return (1 << depth) * core**power


def coefficients(word: str) -> tuple[int, int, int]:
    """Compose the exact numerator and denominator of an affine word."""
    odd, carry = 0, 0
    for i, bit in enumerate(map(int, word)):
        if bit:
            carry = 3 * carry + (1 << i)
            odd += 1
    return 3**odd, carry, 1 << len(word)


def replay(n: int, word: str) -> int:
    """Reject any nonliteral bit or nonpositive intermediate state."""
    x = n
    for i, bit in enumerate(map(int, word)):
        require(x > 0 and x % 2 == bit, f'illegal word at step {i}, source {n}')
        x = step(x)
    return x


def residue(word: str) -> int:
    """Compute the unique original binary residue for a word."""
    multiplier, carry, modulus = coefficients(word)
    return (-carry * pow(multiplier, -1, modulus)) % modulus


def full_envelope(n: int) -> tuple[int, int, int]:
    """An exact tail bound certifies that the attained maximum is global."""
    x, best, at, endpoint, time = n, 0, 0, n, 0
    p27, p32 = 1, 1
    bound = (n + 1) ** 3
    while True:
        score = 3 * depth_core(x)[0] - 2 * time
        if score > best:
            best, at, endpoint = score, time, x
        if bound * p27 <= (1 << best) * p32:
            return best, at, endpoint
        x = step(x)
        time += 1
        p27 *= 27
        p32 *= 32


def phase_b(x: int) -> int:
    """Evaluate B using actual iterates rather than its phase formula."""
    values = [x]
    for _ in range(5):
        values.append(step(values[-1]))
    return values[0] + values[1] + values[2] - values[4] - values[5]


def polynomial_checks() -> None:
    """Check complete rational identities and strict integer inequalities."""
    require(coefficients('111110') == (243, 211, 64), 'input depth-five prefix')
    require(
        Fraction(17 * 211 - 75 * 64, 32 * 64) == Fraction(-1213, 2048), 'B entry offset'
    )
    require(3**27 < 2**43, 'p=9 threshold')
    require(3**24 > 2**38, 'p=8 threshold control')
    require(128 * 136**9 < 243**9, 'short height factor')
    require(2**13 * 11**9 < 30**9, 'long height factor')
    require(30 * 179 < 11 * 493, 'long constant core ratio')
    require(30 * 17 * 2**42 < 11 * 3**30, 'long leading core ratio')

    a, c, modulus = coefficients(SHORT_WORD)
    require((a, c, modulus) == (3**10, 82409, 2**15), 'short coefficients')
    require(Fraction(a * 272, 243 * modulus) == Fraction(4131, 2048), 'short slope')
    require(
        Fraction(-a * 419 + c * 243, 243 * modulus) == Fraction(-1213, 2048),
        'short offset',
    )
    a, c, modulus = coefficients(LONG_WORD)
    require(
        (a, c, modulus) == (3**37, 112824469927487018099, 2**65), 'long coefficients'
    )
    source_a, source_c, denominator = 17 * 2**51, -52285751440947385, 3**30
    require(
        Fraction(a * source_a, denominator * modulus) == Fraction(37179, 16384),
        'long slope',
    )
    require(
        Fraction(a * source_c + denominator * c, denominator * modulus)
        == Fraction(-677, 16384),
        'long offset',
    )


def guarded_sources() -> None:
    """Replay both uniform guards at five original sources each."""
    for k in (0, 1, 2, 7, 53):
        n = 15775 + 2**14 * 3**30 * k
        m = 2932735 + 17 * 2**65 * k
        y = (37179 * n - 677) // 2**14
        x = replay(n, '111110110')
        require(y == phase_b(x) == replay(m, LONG_WORD), f'long replay {k}')
        require(depth_core(n) == (5, 493 + 2**9 * 3**30 * k), f'long source core {k}')
        require(depth_core(m) == (14, 179 + 17 * 2**51 * k), f'long output core {k}')
        require(m > n and 16 * height(m) < height(n), f'long descent {k}')

        n = 71071 + 2048 * 243 * k
        m = (272 * n - 419) // 243
        require(243 * m == 272 * n - 419, f'short integrality {k}')
        replay(n, '11111011011')
        y = (4131 * n - 1213) // 2048
        x = replay(n, '111110')
        require(y == phase_b(x) == replay(m, SHORT_WORD), f'short replay {k}')
        require(depth_core(n)[0] == 5 and depth_core(m)[0] == 6, f'short depths {k}')
        require(m > n and 64 * height(m) < height(n), f'short descent {k}')


def minimum_checks() -> None:
    """Calibrate the minimum argument against certified full envelopes."""
    nonpd = 0
    for n in range(1, 2001):
        require(height(n) >= n + 1, f'coercivity at {n}')
        envelope, time, x = full_envelope(n)
        if envelope > 3 * depth_core(n)[0]:
            require(time > 0 and height(x) < height(n), f'pd improvement at {n}')
            nonpd += 1
        if n % 2 == 0:
            require(height(step(n)) < height(n), f'even improvement at {n}')
        if n % 4 == 1 and n > 1:
            y = step(step(n))
            while y % 2 == 0:
                y //= 2
            require(y < n and height(y) < height(n), f'depth-one improvement at {n}')
        if n % 3 == 2:
            m = (2 * n - 1) // 3
            require(step(m) == n, f'odd predecessor at {n}')
            require(3**9 * height(m) == 2 * height(n), f'predecessor height at {n}')
    require(nonpd == 837, 'declared non-pd fixture count')


def controlled_future(depths: list[int]) -> int:
    """Replay one ordinary input and its companion with enough lookahead."""
    word = '111110' + ''.join('1' * d + '0' for d in depths)
    modulus = 1 << len(word)
    r = residue(word)
    k = ((115 - r) * pow(modulus, -1, 243)) % 243
    n = r + modulus * k
    require(n > 0 and n % 2048 == 1439 and n % 243 == 115, 'original CRT guard')
    replay(n, word)
    m = (272 * n - 419) // 243
    require(243 * m == 272 * n - 419, 'fixture integrality')
    x = replay(n, '111110')
    y = replay(m, SHORT_WORD)
    require(y == phase_b(x), 'fixture entry')
    output_words = {(2, 2): '110', (2, 3): '011', (3, 2): '1110', (3, 3): '1011'}
    # B at the next endpoint reads beyond its own return. Reserve lookahead.
    for depth, next_depth in pairwise(depths[:-1]):
        x = replay(x, '1' * depth + '0')
        y = replay(y, output_words[depth, next_depth])
        require(y == phase_b(x), 'literal controlled continuation')
    require(m > n and 64 * height(m) < height(n), 'fixture original-source height')
    return n.bit_length()


def future_checks() -> None:
    """Test three different controlled future patterns at fixed sources."""
    lengths = [
        controlled_future([2] * 64),
        controlled_future([2, 3] * 32),
        controlled_future([2 + i.bit_count() % 2 for i in range(64)]),
    ]
    require(lengths == [206, 236, 238], 'ordinary fixture sizes')


def controls() -> None:
    """Check the signed positive cycle and the quinary failures."""
    for n in (5, 7, 10):
        values = [n]
        for _ in range(5):
            values.append(step(values[-1], 3, -1))
        require(
            values[0] + values[1] + values[2] - values[4] - values[5] == n,
            'signed B is identity on the positive cycle',
        )
    require(5**27 > 2**43, 'quinary weighted-pd threshold fails')
    # At depth two with two following odd steps: 1 + 5/2 + 25/4 - 125/16 - 625/32.
    quinary_b = (
        1 + Fraction(5, 2) + Fraction(25, 4) - Fraction(125, 16) - Fraction(625, 32)
    )
    require(quinary_b == Fraction(-563, 32), 'quinary B loses positivity')


def main() -> int:
    """Run every declared leg and propagate any mathematical failure."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker()
    for name, check in (
        ('exact symbolic word identities and height bounds', polynomial_checks),
        (
            'five original sources per guard, literal words and exact depths',
            guarded_sources,
        ),
        ('certified full maxima and minimum inequalities through 2000', minimum_checks),
        (
            'three fixed ordinary sources with 64 controlled input returns',
            future_checks,
        ),
        ('signed positive cycle and quinary coefficient controls', controls),
    ):
        try:
            check()
        except (ArithmeticError, ValueError) as error:
            checker.check(name, False, str(error))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
