#!/usr/bin/env python3
"""Exact finite evidence for L13776, descent on words with a copied stretch.

Run from the repository root with .venv/bin/python -O followed by this file's
path. Both modes use the shared Checker and take a few seconds or less.
The default mode adds binary cubes at k = 2 and at entrance time 25,
more small tape changes, and more evaluations of the parameter bounds.
Both modes replay complete native integer windows, count multisets, check a
full octal cube, and require the count to fail on the 9/17 rational cycle.
All comparisons use integers or Fraction. The finite runs illustrate the
height proof and check its constants. The proof treats arbitrary words and t.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import chain, product
from math import comb
from random import Random

from tools.core.harness import Checker, evidence_parser

Word = tuple[int, ...]


def require(condition: bool, detail: str) -> None:
    if not condition:
        raise ValueError(detail)


def deposit(word: Word) -> int:
    """Append a letter using D(w e) = 9 D(w) + 8^len(w) e."""
    value = 0
    for j, digit in enumerate(word):
        value = 9 * value + (digit << (3 * j))
    return value


def lift(word: Word, q: int = 1) -> int:
    """Solve for the entrance modulo 8^n. The actual orbit is replayed separately."""
    modulus = 8 ** len(word)
    residue = q * deposit(word) * pow(9, -len(word), modulus) % modulus
    return residue if residue >= 14 * q else residue + modulus


def follow(start: int | Fraction, word: Word, q: int = 1) -> int | Fraction:
    """Read a prescribed word, checking the native digit at each step."""
    value = start
    inverse = pow(q, -1, 8)
    for j, digit in enumerate(word):
        if isinstance(value, int):
            actual = inverse * (value % 8) % 8
            value += (value - q * actual) // 8
        else:
            actual = inverse * value.numerator * pow(value.denominator, -1, 8) % 8
            value = (9 * value - q * actual) / 8
        require(
            actual == digit, f'position {j}: native digit {actual}, expected {digit}'
        )
    return value


def sample_blocks(
    m: int, p: int, a: int, b: int, count: int, top: int, seed: int
) -> list[Word]:
    """Reproducible words, with a fresh prefix, initial tape and tail in each block."""
    rng = Random(seed)

    def word(length: int) -> Word:
        return tuple(rng.randrange(top + 1) for _ in range(length))

    blocks = []
    for _ in range(count):
        tape = word(b)
        stretch = (tape * ((a + b - 1) // b))[:a]
        blocks.append(word(p) + stretch + word(m - p - a))
    return blocks


def descend(
    start: int | Fraction,
    blocks: list[Word],
    p: int,
    a: int,
    b: int,
    top: int = 1,
    q: int = 1,
) -> tuple[list[int], list[int]]:
    """Compute Y from observed endpoints. Check both divisions and each transition."""
    m = len(blocks[0])
    s = m - a
    A, B, G = 9**m, 8**m, 9**b - 8**b
    value = start
    quotients: list[int] = []
    forcings: list[int] = []
    last_tail: Word = ()
    last_right = 0
    for i, block in enumerate(blocks):
        require(len(block) == m, f'block {i} has the wrong length')
        require(
            all(0 <= e <= top for e in block), f'block {i} has an inadmissible digit'
        )
        prefix, stretch, tail = block[:p], block[p : p + a], block[p + a :]
        tape = stretch[:b]
        require(stretch[b:] == stretch[:-b], f'block {i} is off the tape')
        turn = a % b
        left = deposit(tape)
        right = deposit(tape[turn:] + tape[:turn])
        require(0 <= left <= top * G and 0 <= right <= top * G, 'tape range')
        require(9**a * left - 8**a * right == G * deposit(stretch), 'tape endpoints')

        head = follow(value, prefix, q)
        end = follow(head, stretch, q)
        y, rem = divmod(G * end - q * right, 9**a)
        require(rem == 0 and 8**a * y == G * head - q * left, f'division at block {i}')
        if isinstance(start, int):
            require(0 < y < end, f'quotient at block {i} is outside (0, W)')
        if quotients:
            gap = last_tail + prefix
            forcing = G * deposit(gap) + 8**s * left - 9**s * last_right
            require(abs(forcing) <= top * G * 9**s, f'forcing at block {i}')
            require(
                B * y == A * quotients[-1] - q * forcing, f'transition at block {i}'
            )
            forcings.append(forcing)
        quotients.append(y)
        value = follow(end, tail, q)
        last_tail, last_right = tail, right
    return quotients, forcings


def count_sums(values: list[int], mass: int) -> int:
    """Visit each multiplicity vector of total mass, counting distinct integers."""
    sums: set[int] = set()

    def visit(j: int, left: int, partial: int) -> None:
        if j == len(values) - 1:
            sums.add(partial + left * values[j])
            return
        for copies in range(left + 1):
            visit(j + 1, left - copies, partial + copies * values[j])

    visit(0, mass, 0)
    return len(sums)


def check_height(
    start: int,
    ys: list[int],
    m: int,
    a: int,
    b: int,
    d: int,
    top: int,
    sample_mass: int | None = None,
) -> int:
    """Check the full budget in (3) and count at the specified admissible mass."""
    A, B, G = 9**m, 8**m, 9**b - 8**b
    K = (B - 1) // (2 * top * G * 9 ** (m - a))
    mass = K if sample_mass is None else sample_mass
    require(len(ys) >= 19 * d + 25 and 1 <= mass <= K, 'packing hypotheses')
    expected = comb(mass + d, d)
    actual = count_sums(ys[: d + 1], mass)
    require(
        actual == expected, f'mass {mass}, d = {d}: {actual} sums, expected {expected}'
    )
    require(
        9**a * max(ys[: d + 1]) * B ** (d + 1) <= G * start * A ** (d + 1),
        'an observed quotient exceeds the counting interval',
    )
    require(
        start * G * K * A ** (d + 1) >= 9**a * comb(K + d, d) * B ** (d + 1),
        'the full-budget entrance bound (3) failed',
    )
    if d == 1:
        # The complete set at mass K is an arithmetic progression of this step.
        require(ys[1] != ys[0], 'the K + 1 two-state sums coincide')
    return actual


def small_tapes(quick: bool) -> str:
    """Exhaust both phases at b = 2, including a gap that crosses a block boundary."""
    tapes = tuple(product(range(2), repeat=2))
    forcings = set()
    count = 0
    for length in (3,) if quick else (3, 4):
        for first, second in product(tapes, repeat=2):
            for gap in product(range(2), repeat=2):
                for p in (0, 1, 2):
                    # The two unused end pieces are zero. The actual gap is 'gap'.
                    blocks = [
                        (0,) * p + (first * 2)[:length] + gap[: 2 - p],
                        gap[2 - p :] + (second * 2)[:length] + (0,) * (2 - p),
                    ]
                    _, forcing = descend(
                        lift(blocks[0] + blocks[1]), blocks, p, length, 2
                    )
                    forcings.update(forcing)
                    count += 1
    bound = (9**2 - 8**2) * 9**2
    require(
        min(forcings) == -bound and max(forcings) == bound, 'missing width endpoints'
    )
    return f'{count} binary tape changes, both signed width endpoints attained'


def packing(quick: bool) -> str:
    """Count at the largest admissible mass on cubes, squares and borders."""
    cases = [(16, 13, 3, 1), (9, 7, 2, 1), (9, 0, 9, 8)]
    if not quick:
        cases.append((32, 26, 6, 2))
    counts = []
    d = 2
    for m, p, a, b in cases:
        blocks = sample_blocks(m, p, a, b, 19 * d + 25, 1, m + p)
        start = lift(tuple(chain.from_iterable(blocks)))
        ys, _ = descend(start, blocks, p, a, b)
        counts.append(check_height(start, ys, m, a, b, d, 1))
    return f'full-budget counts on integer followers {counts}'


def fixed_suffix_and_deposit() -> str:
    fixed = (1, 0)
    m, s, d = 6, 4, 2
    prefixes = sample_blocks(s, 0, s, s, 19 * d + 24, 1, 109)
    blocks = [u + fixed for u in prefixes]
    start = lift(tuple(chain.from_iterable(blocks)))
    values = [start]
    for u, block in zip(prefixes, blocks, strict=True):
        nxt = follow(values[-1], block)
        require(
            9**m * values[-1] - 8**m * nxt == 8**s * deposit(fixed) + 9**2 * deposit(u),
            'fixed-suffix split',
        )
        values.append(nxt)
    K = (8**m - 1) // (9**s - 8**s)
    rows = comb(K + d, d)
    require(count_sums(values[: d + 1], K) == rows, 'fixed-suffix packing')
    require(start * K * 9 ** (m * d) >= rows * 8 ** (m * d), 'fixed-suffix height')

    q = 17
    blocks = sample_blocks(16, 13, 3, 1, 19 * d + 25, 1, 37)
    start = lift(tuple(chain.from_iterable(blocks)), q)
    ys, forcings = descend(start, blocks, 13, 3, 1, q=q)
    require(any(forcings), 'the changed deposit was never used')
    scaled_rows = check_height(start, ys, 16, 3, 1, d, 1)
    return f'fixed suffix {rows} distinct sums, odd deposit 17 gives {scaled_rows}'


def cube_window(t: int, top: int) -> tuple[int, int, int]:
    """Run the actual schedule including the t octal digits before the window."""
    k = ((t + 2) ** 4 - 1).bit_length()
    d = (t + k - 1) // k
    m, p, a = 16 * k, 13 * k, 3 * k
    block_count = 19 * d + 25
    if top == 7:

        def octal_word(i: int, length: int) -> Word:
            return tuple((j + i + (j // 8) * (1 + i // 8)) % 8 for j in range(length))

        blocks = [
            octal_word(i + 1, p) + octal_word(i, k) * 3 for i in range(block_count)
        ]
        require(
            len({w[p : p + k] for w in blocks}) == block_count, 'duplicate octal tapes'
        )
        for fixed in range(2, 8):
            require(follow(fixed, (fixed,)) == fixed, f'expected fixed start {fixed}')
    else:
        blocks = sample_blocks(m, p, a, k, block_count, top, 13776 + t)
    prefix = tuple((3 + j) % 8 for j in range(t))
    start = lift(prefix + tuple(chain.from_iterable(blocks)))
    entrance = follow(start, prefix)
    if top == 7:
        require(
            set(chain.from_iterable(block[:p] for block in blocks)) == set(range(8))
            and set(chain.from_iterable(block[p : p + k] for block in blocks))
            == set(range(8)),
            'the octal example did not use all eight digits in u and in v',
        )
    ys, _ = descend(entrance, blocks, p, a, k, top)
    check_height(entrance, ys, m, a, k, d, top, sample_mass=7)
    K = (8**m - 1) // (2 * top * (9**k - 8**k) * 9**p)
    require((K * 8**m) ** 3 >= 2**k * (d * 9**m) ** 3, 'cube gain per factor')
    require(entrance**3 * 2 ** (156 * k + 3) >= 2**t, 'cube entrance inequality')
    require(2**t < start**12 * 2 ** (12 * (52 * k + 1)), 'cube time inequality')
    return k, d, len(blocks)


def rational_control() -> str:
    t, k, d = 2, 8, 1
    start = Fraction(9, 17)
    require(follow(start, (1,)) == Fraction(8, 17), 'first step of the rational cycle')
    entrance = follow(start, (1, 0))
    require(entrance == start and 2**k == (t + 2) ** 4, 'rational window entrance')
    block = (1, 0) * (8 * k)
    ys, forcings = descend(entrance, [block] * (19 * d + 25), 13 * k, 3 * k, k)
    require(all(y == 0 for y in ys) and not any(forcings), 'nonzero rational descent')
    distinct = count_sums(ys[: d + 1], 7)
    require(
        distinct == 1 < comb(7 + d, d), 'the rational control did not lose the count'
    )
    return '9/17 gives 44 zero quotients and one value for eight multisets'


def log_bounds(x: Fraction) -> tuple[Fraction, Fraction]:
    """Bound log((1+x)/(1-x)) by a series and a geometric tail."""
    n = 24
    lower = 2 * sum(x**j / j for j in range(1, 2 * n, 2))
    tail = 2 * x ** (2 * n + 1) / ((2 * n + 1) * (1 - x * x))
    return lower, lower + tail


def constants(quick: bool) -> str:
    require(9**18 > 8**19 and 9**6 > 2 * 8**6, 'packing horizon')
    require(9**4 < min(2 * 8**4, 2**13), 'growth and boundary cost')
    require(64**160 > 2**9 * 9**300 and 8**16 >= 4 * 9**14, 'cube constants')
    require((8**16) ** 16 >= 28 * (9**14) ** 16, 'octal cube budget')
    require(64**81 > 2 * 9**153 and (8**9) ** 144 >= 4 * (9**8) ** 144, 'border gain')
    cube_margin = Fraction(9, 10) - Fraction(1, 4) - Fraction(1, 3)
    require(
        7 * cube_margin >= 2 and 16 * cube_margin >= 5 and 28 < 2**5, 'cube cutoffs'
    )
    border_margin = Fraction(1, 9) - Fraction(1, 24) - Fraction(1, 18)
    require(144 * border_margin >= 2, 'square and border cutoff')
    lo, hi = log_bounds(Fraction(17, 145))  # log(81/64)
    lo3, hi3 = log_bounds(Fraction(1, 2))  # log(3)
    require(
        Fraction(107210739, 10**9) < lo / (2 * hi3)
        and hi / (2 * lo3) < Fraction(107210740, 10**9),
        'the nine displayed digits of the threshold',
    )
    require(64**9 > 9**17 and 64**10 < 9**19, 'one ninth and one tenth')
    for t in (2**8, 2**20) if quick else (2**8, 2**12, 2**16, 2**20):
        k = ((t + 2) ** 4 - 1).bit_length()
        d = (t + k - 1) // k
        if t == 2**20:
            require(
                (k, d, 16 * k * (19 * d + 25)) == (81, 12946, 318814704), 'cube length'
            )
        for top in (1, 7):
            K = (8 ** (16 * k) - 1) // (2 * top * (9**k - 8**k) * 9 ** (13 * k))
            require(
                (K * 8 ** (16 * k)) ** 3 >= 2**k * (d * 9 ** (16 * k)) ** 3,
                'cube schedule',
            )
        k = max(144, ((t + 2) ** 24 - 1).bit_length())
        d = (6 * t + k - 1) // k
        for s, b in ((7 * k, k), (0, 8 * k)):
            K = (8 ** (9 * k) - 1) // (2 * (9**b - 8**b) * 9**s)
            require(
                (K * 8 ** (9 * k)) ** 18 >= 2**k * (d * 9 ** (9 * k)) ** 18,
                'square or border',
            )
        require(9 * k * (19 * d + 25) <= 1026 * t + 396 * k, 'square and border length')
    return 'time bounds, factor gains and the copied fraction 0.107210739...'


def main(argv: list[str] | None = None) -> int:
    args = evidence_parser(
        'Check L13776, descent on words with a copied stretch.'
    ).parse_args(argv)
    quick = args.quick
    checks = Checker()
    print(
        f'L13776 {"quick" if quick else "full"} evidence, exact integers and fractions'
    )
    for name, run in (
        ('Changing reference', lambda: small_tapes(quick)),
        ('Packing', lambda: packing(quick)),
        ('Fixed suffix and scaled macro', fixed_suffix_and_deposit),
        ('Constants', lambda: constants(quick)),
        ('Rational control', rational_control),
    ):
        try:
            detail = run()
        except ValueError as error:
            checks.check(name, False, str(error))
        else:
            checks.check(f'{name} | {detail}', True)
    cases = [(1, 1), (12, 7)]
    if not quick:
        cases.insert(1, (25, 1))
    for t, top in cases:
        name = f'{"Octal" if top == 7 else "Binary"} cube at t = {t}'
        try:
            k, d, count = cube_window(t, top)
        except ValueError as error:
            checks.check(name, False, str(error))
        else:
            checks.check(f'{name} | k = {k}, d = {d}, {count} blocks', True)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
