"""Exact bounded-height joins of two parity-cylinder prefixes.

This is finite arithmetic, not a cofinal separation theorem. All endpoints,
inverse residues, interval queries and forward checks use integers.
"""

from __future__ import annotations

from bisect import bisect_left, bisect_right
from dataclasses import dataclass


@dataclass(frozen=True)
class Cylinder:
    """An address, its least nonnegative numerator, and terminal numerator."""

    word: str
    modulus: int
    residue: int
    terminal: int


def cylinders(d: int, B: int, length: int) -> list[Cylinder]:
    """Construct all finite cylinders, using an affine prefix recursion."""
    D = 3**d
    a = D.bit_length() - 3
    F = D - (1 << d)
    Dj = D**length
    inverse = pow(Dj, -1, 1 << ((a + 1) * length))
    answer: list[Cylinder] = []

    def visit(word: str, T: int, N: int) -> None:
        if len(word) == length:
            R = (-B * F * T * inverse) % N
            numerator = Dj * R + B * F * T
            if numerator % N:
                raise ArithmeticError('cylinder endpoint is not integral')
            answer.append(Cylinder(word, N, R, numerator // N))
            return
        next_T = D * T + N
        visit(word + '0', next_T, N << a)
        visit(word + '1', next_T, N << (a + 1))

    visit('', 0, 1)
    return answer


def bounded_prefixes(d: int, B: int, length: int, H: int) -> list[tuple[int, str]]:
    """List every (Y, word) with |Y|<=H satisfying this finite prefix.

    The shortest cylinder must have modulus greater than 2H, so a word
    contains at most one such signed numerator. Both signs and both final
    gap choices are retained. Different words may give the same Y.
    """
    D = 3**d
    a = D.bit_length() - 3
    if H < 0 or length < 1 or (1 << (a * length)) <= 2 * H:
        raise ValueError('need length>=1, H>=0, and 2^(a length)>2H')
    u = length // 2
    v = length - u
    left = cylinders(d, B, u)
    right = cylinders(d, B, v)
    Du = D**u
    answer: list[tuple[int, str]] = []

    for count in range(v + 1):
        Nv = 1 << (a * v + count)
        inverse = pow(Du, -1, Nv)
        table = sorted(
            ((row.residue * inverse) % Nv, row.word)
            for row in right
            if row.word.count('1') == count
        )
        residues = [z for z, _ in table]
        for row in left:
            # Y=R_u+N_u h; after the left block Y_u=K_u+D^u h.
            low = -((H + row.residue) // row.modulus)
            high = (H - row.residue) // row.modulus
            if low > high:
                continue
            A = (row.terminal * inverse) % Nv
            lo, hi = (A + low) % Nv, (A + high) % Nv
            intervals = [(lo, hi)] if lo <= hi else [(lo, Nv - 1), (0, hi)]
            for start, stop in intervals:
                first = bisect_left(residues, start)
                last = bisect_right(residues, stop)
                for z, word in table[first:last]:
                    h = low + (z - A - low) % Nv
                    if not low <= h <= high:
                        raise ArithmeticError('cyclic interval join failed')
                    Y = row.residue + row.modulus * h
                    if abs(Y) > H:
                        raise ArithmeticError('height interval join failed')
                    answer.append((Y, row.word + word))
    return sorted(answer)


def forced_prefix(d: int, B: int, Y: int, length: int) -> tuple[str, int, str]:
    """Continue an integer numerator through the allowed runs, or name failure.

    Internal gaps must be exact: the next anchor is odd. Only the final
    gap is permitted to end at an even numerator, as in the raw cylinder.
    The returned word has one bit for every successfully checked run.
    """
    D = 3**d
    a = D.bit_length() - 3
    F = D - (1 << d)
    word = ''
    for index in range(length):
        dividend = D * Y + B * F
        if dividend % (1 << a):
            return word, Y, 'not_divisible_by_2^a'
        if index == length - 1:
            return word + '0', dividend >> a, 'complete'
        if dividend == 0:
            return word, Y, 'zero_terminal_before_last_run'
        valuation = (abs(dividend) & -abs(dividend)).bit_length() - 1
        if valuation not in (a, a + 1):
            return word, Y, 'gap_longer_than_allowed'
        bit = valuation - a
        word += str(bit)
        Y = dividend >> valuation
    return word, Y, 'complete'


def height_test(n: int, B: int, exponent: int) -> dict:
    """Test all numerators |Y|<=2^exponent for an M=2^n raw plateau."""
    M, d = 1 << n, n + 6
    a = (3**d).bit_length() - 3
    H = 1 << exponent
    length = ((2 * H).bit_length() + a - 1) // a
    if not 1 <= length <= M:
        raise ValueError('height requires a prefix longer than the plateau')
    candidates = bounded_prefixes(d, B, length, H)
    outcomes = []
    short_target = (4 * M + a - 1) // a
    short_survivors = []
    for Y in sorted({Y for Y, _ in candidates}):
        word, terminal, reason = forced_prefix(d, B, Y, M)
        outcomes.append({
            'Y': Y, 'word': word, 'runs_checked': len(word),
            'terminal': terminal, 'reason': reason,
        })
        short_word, _, short_reason = forced_prefix(d, B, Y, short_target)
        if short_reason == 'complete':
            short_survivors.append({'Y': Y, 'word': short_word})
    return {
        'n': n, 'M': M, 'd': d, 'B': B, 'a': a, 'exponent': exponent,
        'prefix_length': length,
        'left_rows': 1 << (length // 2),
        'right_rows': 1 << (length - length // 2),
        'short_target': short_target,
        'candidates': [{'Y': Y, 'word': word} for Y, word in candidates],
        'outcomes': outcomes,
        'survivors': [row for row in outcomes if row['reason'] == 'complete'],
        'short_survivors': short_survivors,
    }
