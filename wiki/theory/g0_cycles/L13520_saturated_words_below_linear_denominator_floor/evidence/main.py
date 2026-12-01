#!/usr/bin/env python3
"""Checks for L13520 (saturated words below a linear denominator floor).

A word w of n letters with K ones has Delta = 2^n - 3^K, the numerator
rho(w) = sum over its ones of 3^(ones after it) 2^(position), the reduced
denominator q = Delta / gcd(Delta, rho(w)), and the integer cycle
X_s = q rho(sigma^s w) / Delta of the map x -> x/2, x -> (3x + q)/2.
l_rep is the greatest l for which two different cyclic positions begin
with the same l letters. Both words are built here from the text of
sections 1 and 5 of the proof page; nothing else is read.

Checks on the word of clause (a), with b = 16295, k = 10281, G = 420:

1. n = bG = 6,843,900, K = kG = 4,318,020, gcd(n, K) = 420; the three
   small comparisons of section 1; the window, as 3^K < 2^n and
   2^(4n) < 2 * 3^(4K); primitivity.
2. l_rep = 3275, by ranking every cyclic factor of each length.
3. q from a greatest common divisor with the full numerator:
   2^260717 <= q < 2^260718; q = lcm(F_3, F_4, F_5, F_7), and q divides
   no lcm of three of the four; q^25 (2n)^100 < 2^n.
4. The first 3S letters of the cycle: the state after them is at least
   q 2^4799, so the word is saturated.
5. Not under --quick: the whole cycle, letter by letter. It has w as its
   word of parities and closes; 2^5941 <= x_max < 2^5942, at position
   3,921,140; 2^11 <= x_min < 2^12, at position 1,352,526.

Checks on the member G = 105, (b, k) = (5755, 3631) of the family:

6. Condition (1); n = 604,275, K = 381,255; the window; primitivity;
   l_rep = 1163 = S + 2m - 4.
7. 2^351051 <= q < 2^351052; q divides lcm(H, F_3, F_5, F_7) and does not
   divide L; gcd(H, rho) = gcd(H, L) = gcd(H, G) = 1; q / gcd(q, L) = H;
   the bound (2).
8. The state after the first 3S letters is at least q 2^(l_rep). Not
   under --quick: the whole cycle, with 2^2057 <= x_max < 2^2058.
9. Control. Exchanging the two letters at positions 528,342 and 528,343
   of that word, a pair 01, gives gcd(Delta, rho) = gcd(H, rho) = 1051.

What the run cannot show: clause (b) for the other members of the family,
and the limit of log2 q / n; these are proved on the proof page. The run
checks clause (a) completely and one member of the family. All arithmetic
is exact. The program reads no input and writes no file. Exit status 0
means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence/main.py

Runtime: about two and a half minutes; about twenty seconds with --quick.
"""

from __future__ import annotations

import sys
from fractions import Fraction
from math import gcd

import numpy as np
from flint import fmpz

from tools import Checker, evidence_parser

PREFIX = '0011110111100'
SLOT = {-1: '01100', 0: '10001', 1: '00101'}


def label(index: int, phase: str) -> str:
    """Return the label of packet index for a block with the given phase field."""
    field = phase[::-1] if index in (1, 3) else phase
    data = f'{index:03b}' + field
    return PREFIX + ''.join('10' if bit == '1' else '01' for bit in data) + '00'


def build(
    moduli: tuple[int, ...], widths: tuple[int, ...], b: int, k: int, slot: bool
) -> str:
    """Return the word of section 1 (slot False) or of section 5 (slot True)."""
    size, period = b // 5, 1
    for modulus in moduli:
        period *= modulus
    blocks = []
    for t in range(period):
        phase = ''.join(
            format(t % p, f'0{width}b') for p, width in zip(moduli, widths, strict=True)
        )
        chi = 1
        for p in moduli:
            chi *= 1 if t % p == 0 else -1 if t % p == 1 else 0
        heads = [
            label(index, phase)
            + ('00' + SLOT[chi] + '00' if slot and index == 4 else '')
            for index in range(5)
        ]
        ones_left = k - sum(head.count('1') for head in heads)
        for head in heads:
            room = size - len(head)
            ones = min(room, ones_left)
            ones_left -= ones
            blocks.append(head + '1' * ones + '0' * (room - ones))
        if ones_left:
            raise ValueError('the ones of a block do not fit its five packets')
    return ''.join(blocks)


def numerator(word: str) -> fmpz:
    """Return rho(word), by composing pieces of 4096 letters."""
    pieces = []
    for start in range(0, len(word), 4096):
        chunk = word[start : start + 4096]
        rho = 0
        for position, letter in enumerate(chunk):
            if letter == '1':
                rho = 3 * rho + (1 << position)
        pieces.append((fmpz(rho), len(chunk), chunk.count('1')))
    while len(pieces) > 1:
        merged = []
        for i in range(0, len(pieces) - 1, 2):
            (rho_u, len_u, _), (rho_v, len_v, ones_v) = pieces[i], pieces[i + 1]
            ones_u = pieces[i][2]
            merged.append(
                (
                    fmpz(3) ** ones_v * rho_u + fmpz(2) ** len_u * rho_v,
                    len_u + len_v,
                    ones_u + ones_v,
                )
            )
        if len(pieces) % 2:
            merged.append(pieces[-1])
        pieces = merged
    return pieces[0][0]


def longest_repeat(word: str) -> int:
    """Return l_rep, by ranking the cyclic factors of each length."""
    n = len(word)
    bits = np.frombuffer(word.encode(), dtype=np.uint8) - 48
    key = np.zeros(n, dtype=np.uint64)
    for shift in range(64):
        key = (key << np.uint64(1)) | np.roll(bits, -shift).astype(np.uint64)
    _, rank = np.unique(key, return_inverse=True)

    def longer(rank_a: np.ndarray, a: int, size: int) -> tuple[np.ndarray, int]:
        """Rank the factors of the given size, a <= size <= 2a, from those of length a."""
        base = np.uint64(int(rank_a.max()) + 1)
        pair = rank_a.astype(np.uint64) * base + np.roll(rank_a, -(size - a)).astype(
            np.uint64
        )
        values, inverse = np.unique(pair, return_inverse=True)
        return inverse, len(values)

    a = 64
    while True:
        new_rank, count = longer(rank, a, 2 * a)
        if count == n:
            break
        rank, a = new_rank, 2 * a
    low, high = a, 2 * a  # some factor of length low repeats; none of length high does
    while high - low > 1:
        middle = (low + high) // 2
        if longer(rank, a, middle)[1] < n:
            low = middle
        else:
            high = middle
    return low


def lcm(values: list[fmpz]) -> fmpz:
    """Return the least common multiple."""
    result = fmpz(1)
    for value in values:
        result = result.lcm(value)
    return result


def reduce(word: str) -> tuple[fmpz, fmpz, fmpz, fmpz]:
    """Return (Delta, rho, q, X_0) of a word."""
    delta = fmpz(2) ** len(word) - fmpz(3) ** word.count('1')
    rho = numerator(word)
    common = delta.gcd(rho)
    return delta, rho, delta // common, rho // common


def walk(
    word: str, q: int, start: int, steps: int
) -> tuple[int, bool, int, int, int, int]:
    """Follow the cycle for a number of letters; return the end, the parity test and the extrema."""
    state, parities = start, True
    largest = least = state
    where_largest = where_least = 0
    for position in range(steps):
        odd = word[position] == '1'
        parities = parities and (state & 1) == odd
        if state > largest:
            largest, where_largest = state, position
        if state < least:
            least, where_least = state, position
        state = (3 * state + q) >> 1 if odd else state >> 1
    return state, parities, largest, where_largest, least, where_least


def bits_above(value: int, q: int) -> int:
    """Return the e with q 2^e <= value < q 2^(e+1)."""
    e = value.bit_length() - q.bit_length()
    while (q << e) > value:
        e -= 1
    while (q << (e + 1)) <= value:
        e += 1
    return e


def check_word(checker: Checker, quick: bool) -> None:
    """Checks 1 to 5: the word of clause (a)."""
    b, k, period = 16295, 10281, 420
    size = b // 5
    word = build((3, 4, 5, 7), (2, 2, 3, 3), b, k, slot=False)
    n, ones = len(word), word.count('1')
    checker.check(
        'clause (a): n = bG = 6,843,900, K = kG = 4,318,020 and gcd(n, K) = 420',
        (n, ones) == (b * period, k * period) == (6843900, 4318020)
        and gcd(n, ones) == 420,
    )
    x, y = fmpz(2) ** b, fmpz(3) ** k
    small = (
        y < x and 2500 * x < 2501 * y and fmpz(2501) ** 1680 < 2 * fmpz(2500) ** 1680
    )
    checker.check('the three small comparisons of section 1', small)
    two_n, three_k = fmpz(2) ** n, fmpz(3) ** ones
    checker.check(
        'the word is in the window: 3^K < 2^n and 2^(4n) < 2 * 3^(4K)',
        three_k < two_n and two_n**4 < 2 * three_k**4,
    )
    checker.check('the word is primitive', (word + word).find(word, 1) == n)
    repeat = longest_repeat(word)
    checker.check('l_rep = 3275', repeat == 3275)
    _, _, q, start = reduce(word)
    q_bits = int(q).bit_length()
    checker.check(
        '2^260717 <= q < 2^260718, q is prime to 6 and to X_0',
        q_bits == 260718 and int(q % 2) == 1 and int(q % 3) != 0 and start.gcd(q) == 1,
    )
    cells = {d: x**d - y**d for d in (3, 4, 5, 7)}
    whole = q == lcm(list(cells.values()))
    partial = any(
        lcm([value for d, value in cells.items() if d != out]) % q == 0 for out in cells
    )
    checker.check(
        'q = lcm(F_3, F_4, F_5, F_7), and q divides no lcm of three of them',
        whole and not partial,
    )
    checker.check(
        'log2 q < n/25 - 4 log2(2n): q^25 (2n)^100 < 2^n',
        q**25 * fmpz(2 * n) ** 100 < two_n,
    )
    q_int, start_int = int(q), int(start)
    state, parities, *_ = walk(word, q_int, start_int, 3 * size)
    checker.check(
        'after the first 3S letters the state is at least q 2^4799, above q 2^(l_rep)',
        parities and state >= (q_int << 4799) and repeat < 4799,
    )
    if quick:
        return
    state, parities, largest, where_largest, least, where_least = walk(
        word, q_int, start_int, n
    )
    checker.check(
        'the whole cycle has w as its word of parities and closes',
        parities and state == start_int,
    )
    checker.check(
        '2^5941 <= x_max < 2^5942, at position 3,921,140',
        bits_above(largest, q_int) == 5941 and where_largest == 3921140,
    )
    checker.check(
        '2^11 <= x_min < 2^12, at position 1,352,526',
        bits_above(least, q_int) == 11 and where_least == 1352526,
    )


def cyclotomic(primes: tuple[int, ...], x: fmpz, y: fmpz) -> fmpz:
    """Return Phi_G(X, Y) for G the product of the primes, by the Moebius product."""
    top, bottom = fmpz(1), fmpz(1)
    for mask in range(1 << len(primes)):
        d, omitted = 1, 0
        for i, p in enumerate(primes):
            if mask >> i & 1:
                d *= p
            else:
                omitted += 1
        if omitted % 2 == 0:
            top *= x**d - y**d
        else:
            bottom *= x**d - y**d
    quotient, rest = divmod(top, bottom)
    if rest:
        raise ValueError('the Moebius product is not an exact quotient')
    return quotient


def check_member(checker: Checker, quick: bool) -> None:
    """Checks 6 to 9: one member of the family of clause (b)."""
    primes, widths, b, k = (3, 5, 7), (2, 3, 3), 5755, 3631
    period, size, m = 105, b // 5, sum(widths)
    tau = 15 + 2 * (3 + m)
    word = build(primes, widths, b, k, slot=True)
    n, ones = len(word), word.count('1')
    x, y = fmpz(2) ** b, fmpz(3) ** k
    condition = (
        b % 5 == 0
        and gcd(b, k) == 1
        and size >= 8 * tau
        and 3 * size <= k
        and 3 * k <= 10 * size
    )
    condition = condition and 0 < 8 * period * (x - y) < y
    checker.check(
        'clause (b), G = 105, (b, k) = (5755, 3631): condition (1) holds', condition
    )
    two_n, three_k = fmpz(2) ** n, fmpz(3) ** ones
    shape = (n, ones) == (b * period, k * period) == (604275, 381255)
    shape = (
        shape
        and three_k < two_n
        and two_n**4 < 2 * three_k**4
        and (word + word).find(word, 1) == n
    )
    checker.check(
        'n = 604,275, K = 381,255, the word is in the window and primitive', shape
    )
    repeat = longest_repeat(word)
    checker.check('l_rep = 1163 = S + 2m - 4', repeat == 1163 == size + 2 * m - 4)
    delta, rho, q, start = reduce(word)
    q_bits = int(q).bit_length()
    checker.check('2^351051 <= q < 2^351052', q_bits == 351052 and q > 1)
    big = cyclotomic(primes, x, y)
    proper = lcm([x**d - y**d for d in (1, 3, 5, 7, 15, 21, 35)])
    allowed = lcm([big] + [x**p - y**p for p in primes])
    checker.check(
        'q divides lcm(H, F_3, F_5, F_7) and does not divide L',
        allowed % q == 0 and proper % q != 0,
    )
    units = big.gcd(rho) == 1 and big.gcd(proper) == 1 and big.gcd(fmpz(period)) == 1
    checker.check(
        'gcd(H, rho) = gcd(H, L) = gcd(H, G) = 1, and q / gcd(q, L) = H',
        units and q // q.gcd(proper) == big,
    )
    euler = Fraction(1)
    for p in primes:
        euler *= Fraction(p - 1, p)
    bound = (1 + Fraction(1, b)) * euler + Fraction(sum(primes), period)
    checker.check(
        'the bound (2): log2 q < n ((1 + 1/b) phi(G)/G + (3 + 5 + 7)/G)',
        q_bits <= n * bound,
    )
    q_int, start_int = int(q), int(start)
    state, parities, *_ = walk(word, q_int, start_int, 3 * size)
    checker.check(
        'after the first 3S letters the state is at least q 2^(l_rep)',
        parities and state >= (q_int << repeat),
    )
    position = 528342
    swapped = word[:position] + '10' + word[position + 2 :]
    changed, changed_rho, _, _ = reduce(swapped)
    control = word[position : position + 2] == '01' and changed == delta
    control = (
        control and changed.gcd(changed_rho) == 1051 and big.gcd(changed_rho) == 1051
    )
    checker.check(
        'control: exchanging the letters at 528,342 and 528,343 gives gcd(Delta, rho) = gcd(H, rho) = 1051',
        control,
    )
    if quick:
        return
    state, parities, largest, _, least, _ = walk(word, q_int, start_int, n)
    checker.check(
        'the whole cycle closes with w as its word of parities; 2^2057 <= x_max < 2^2058 and 2^10 <= x_min < 2^11',
        parities
        and state == start_int
        and bits_above(largest, q_int) == 2057
        and bits_above(least, q_int) == 10,
    )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_word(checker, args.quick)
    check_member(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
