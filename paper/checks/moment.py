"""Rebuild and check the twelfth correlation moment certificate.

Run with Python 3.9 or later. Only the standard library is needed.
The iteration proposes positive integers. The verifier computes both
matrix products afresh and tests every inequality with Python integers.
"""

from __future__ import annotations


def _propose(depth: int) -> list[list[int]]:
    """Iterate the normalized operator, lifting both indices at each level."""
    weight = 41 / 25
    square = weight**2
    vector = [[1.0] * 16 for _ in range(8)]
    for d in range(4, depth + 1):
        height = 2 ** (d - 1)
        width = 2**d
        if d > 4:
            vector = [row * 2 for row in vector] * 2

        # reduce the powers at double the width before halving
        powers = [pow(3, r, 2 * width) for r in range(height)]
        steps = 50 if 7 <= d <= 10 else 70
        for _ in range(steps):
            updated = []
            for r, row in enumerate(vector):
                previous = vector[r - 1]
                following = vector[(r + 1) % height]
                shift = (powers[r] - 1) // 2
                offset = (1 - powers[r - 1]) // 2

                # use both halves of the quotient range for the two branches
                even = [
                    (row[q] + square * row[(3 * q - shift) % width]) ** 12
                    for q in range(width)
                ]
                odd = [
                    (
                        weight
                        * (following[(3 * q + 2) % width] + previous[(q + offset) % width])
                    ) ** 12
                    for q in range(width)
                ]
                result = [0.0] * width
                result[::2] = [
                    (even[q] + even[q + height]) ** (1 / 12) for q in range(height)
                ]
                result[1::2] = [
                    (odd[q] + odd[q + height]) ** (1 / 12) for q in range(height)
                ]
                updated.append(result)

            # normalize the whole array by its largest entry
            maximum = max(map(max, updated))
            vector = [[value / maximum for value in row] for row in updated]

    return [[round(10**9 * value) for value in row] for row in vector]


def _verify(
    vector: list[list[int]], depth: int, numerator: int, denominator: int
) -> None:
    """Check the array and the integer inequality for each pair of residues."""
    height = 2 ** (depth - 1)
    width = 2**depth
    if len(vector) != height or any(len(row) != width for row in vector):
        raise ValueError('The array has the wrong dimensions.')
    for row in vector:
        if any(type(value) is not int or value <= 0 for value in row):
            raise ValueError('The array must contain positive integers.')

    # evaluate 625 times each branch directly from the residue formulas
    factor = denominator**12
    for r in range(height):
        shift = (pow(3, r, 2 * width) - 1) // 2
        offset = (1 - pow(3, r - 1, 2 * width)) // 2
        for w in range(width):
            total = 0
            for c in (0, 1):
                q = w // 2 + c * height
                if w % 2 == 0:
                    first = vector[r][q]
                    second = vector[r][(3 * q - shift) % width]
                    branch = 25**2 * first + 41**2 * second
                else:
                    first = vector[(r + 1) % height][(3 * q + 2) % width]
                    second = vector[(r - 1) % height][(q + offset) % width]
                    branch = 25 * 41 * (first + second)
                total += branch**12
            if factor * total > (numerator * vector[r][w]) ** 12:
                raise ArithmeticError(f'The inequality fails at ({r}, {w}).')


def main() -> None:
    """Check the stated bound at level eleven."""
    vector = _propose(11)
    _verify(vector, 11, 2307770049, 10**6)
    print('Verified all 2,097,152 integer inequalities.')


if __name__ == '__main__':
    main()
