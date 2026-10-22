"""Exact finite controls for L925; full and --quick have the same scope.

Run from the repository root with uv run --no-sync python and this path.
Uses stdlib and tools, writes no files, and normally finishes in seconds.
Checks 314928 signed exponent tuples and all their nonempty subsums;
2047 binary bridge words of lengths 0..10; 11440 mechanical rotations
through length 32; and 17640 positively realized concatenations of two
repeated words and their actual separators. No ineffective source constant,
asymptotic threshold, event inventory or divergent orbit is computed.
"""

from __future__ import annotations

from itertools import product

from tools import Checker, evidence_parser


def valuation(value: int, prime: int = 2) -> int:
    """Return the valuation of a nonzero signed integer."""
    if value == 0:
        raise ValueError('zero has no finite valuation')
    value, result = abs(value), 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def carry(word: tuple[int, ...]) -> int:
    """Compose the shortcut affine branches in their specified order."""
    result = 0
    for i, bit in enumerate(word):
        result = 3**bit * result + bit * (1 << i)
    return result


def orbit(seed: int, steps: int) -> list[int]:
    """Follow the actual positive map, retaining both endpoints."""
    values = [seed]
    for _ in range(steps):
        value = values[-1]
        values.append((3 * value + 1) // 2 if value % 2 else value // 2)
    return values


def mechanical(length: int, weight: int) -> tuple[int, ...]:
    """The mechanical word specified by the claim's one positions."""
    positions = {i * length // weight for i in range(weight)}
    return tuple(int(i in positions) for i in range(length))


def nondegenerate(terms: tuple[int, ...]) -> bool:
    """Test every nonempty subsum, including the whole sum."""
    return all(
        sum(term for i, term in enumerate(terms) if mask & (1 << i)) != 0
        for mask in range(1, 1 << len(terms))
    )


def four_terms(
    a: int, k: int, b: int, n: int, r: int, s: int,
    length: int, weight: int, y: int, z: int,
) -> tuple[int, int, int, int]:
    """Expand the exact signed bridge, without choosing representatives."""
    e, f = length + s * b, weight + r * k
    return (
        z * (1 << (e + a)),
        -z * (1 << e) * 3**k,
        -y * (1 << b) * 3**f,
        y * 3 ** (f + n),
    )


def check_valuation_grid(checks: Checker) -> None:
    """Test nondegeneracy, including both signs and zero-weight limits."""
    count = 0
    ordered = sums = residue = True
    for bound in (1, 3, 5):
        lifts = tuple(i for i in range(-bound, bound + 1) if i)
        for a, b, k, n, r, s in product(
            range(1, 4), range(1, 5), range(3), range(3),
            range(1, 4), range(2, 4),
        ):
            if (1 << b) <= bound:
                continue
            for length in range(3):
                for weight in range(length + 1):
                    for y, z in product(lifts, repeat=2):
                        terms = four_terms(a, k, b, n, r, s, length, weight, y, z)
                        vals = [valuation(term) for term in reversed(terms)]
                        ordered &= all(x < yv for x, yv in zip(vals, vals[1:]))
                        sums &= nondegenerate(terms)
                        total = sum(terms)
                        residue &= total != 0 and valuation(total) == valuation(y)
                        count += 1
    checks.check('declared signed exponent domain', count == 314928, str(count))
    checks.check('strict four-term two-adic valuation ladder', ordered)
    checks.check('every nonempty subsum is nonzero on that domain', sums)
    checks.check('bridge has exactly the original first lift valuation', residue)

    one_copy = four_terms(1, 1, 1, 1, 1, 1, 0, 0, 1, -1)
    boundary = four_terms(1, 1, 1, 1, 1, 2, 0, 0, -2, 1)
    checks.check(
        'negative control: dropping s>=2 permits a vanishing pair',
        one_copy[1] + one_copy[2] == 0 and not nondegenerate(one_copy),
    )
    checks.check(
        'negative control: 2^B=C does not give the strict ladder',
        boundary[1] + boundary[2] == 0 and not nondegenerate(boundary),
    )


def check_carry_bounds(checks: Checker) -> None:
    """Check the fixed-weight maximum and the rotated prefix inequality."""
    words = 0
    bridge = sharp = True
    for length in range(11):
        for word in product((0, 1), repeat=length):
            weight = sum(word)
            maximum = (1 << (length - weight)) * (3**weight - (1 << weight))
            bridge &= carry(word) <= maximum
            sorted_word = (0,) * (length - weight) + (1,) * weight
            sharp &= carry(sorted_word) == maximum
            words += 1
    checks.check('all 2047 arbitrary bridge words obey the sharp maximum',
                 words == 2047 and bridge and sharp)

    rotations = 0
    balance = mechanical_bound = True
    for length in range(1, 33):
        for weight in range(1, length + 1):
            word = mechanical(length, weight)
            for shift in range(length):
                rotated = word[shift:] + word[:shift]
                ones = 0
                for i, bit in enumerate(rotated):
                    balance &= abs(length * ones - i * weight) < length
                    ones += bit
                mechanical_bound &= carry(rotated) <= length * max(1 << length, 3**weight)
                rotations += 1
    checks.check('declared 11440 rotations retain prefix balance',
                 rotations == 11440 and balance)
    checks.check('mechanical carry bound used in the separator comparison',
                 mechanical_bound)


def check_actual_bridges(checks: Checker) -> None:
    """Compare the formula with literal positive realizers of whole words."""
    periods = [word for a in range(1, 4) for word in product((0, 1), repeat=a)]
    separators = [word for size in range(4) for word in product((0, 1), repeat=size)]
    count = applicable = 0
    actual = integral = identity = height = bound = guarded = True
    for u, v, r, s, h in product(periods, periods, range(1, 4), range(2, 4), separators):
        a, k, b, n = len(u), sum(u), len(v), sum(v)
        length, weight = len(h), sum(h)
        word = u * r + h + v * s
        modulus = 1 << len(word)
        seed = (-carry(word) * pow(3 ** sum(word), -1, modulus)) % modulus or modulus
        values = orbit(seed, len(word))
        actual &= tuple(value % 2 for value in values[:-1]) == word
        start_v = r * a + length
        du, dv = (1 << a) - 3**k, (1 << b) - 3**n
        cu, cv, ch = carry(u), carry(v), carry(h)
        y, rem_y = divmod(du * seed - cu, 1 << (r * a))
        z, rem_z = divmod(dv * values[start_v] - cv, 1 << (s * b))
        integral &= rem_y == rem_z == 0
        terms = four_terms(a, k, b, n, r, s, length, weight, y, z)
        defect = dv * 3**weight * cu + du * dv * ch - du * (1 << length) * cv
        identity &= sum(terms) == defect
        pu, pv = max(1 << a, 3**k), max(1 << b, 3**n)
        rhs = (a + b + 1) * pu * pv * (1 << (length - weight)) * 3**weight
        # All binary periods of length <=3 are mechanical rotations or all-zero.
        bound &= abs(defect) <= rhs
        expected_height = max(abs(z) * (1 << (length + s * b)) * pu,
                              abs(y) * 3 ** (weight + r * k) * pv)
        height &= max(map(abs, terms)) == expected_height
        lift_bound = max(abs(y), abs(z))
        if y and z and (1 << b) > lift_bound:
            guarded &= nondegenerate(terms)
            applicable += 1
        count += 1
    checks.check('all 17640 whole concatenations are positively and literally realized',
                 count == 17640 and actual, str(count))
    checks.check('both original signed lifts are integers', integral)
    checks.check('actual bridge identity retains all three carry terms', identity)
    checks.check('actual four-term height and separator carry bound', height and bound)
    checks.check('the source predicate is only applied where both lift guards hold',
                 applicable > 0 and guarded, f'{applicable} applicable pairs')


def main() -> int:
    """Check the finite algebra behind the source-dependent theorem."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    check_valuation_grid(checks)
    check_carry_bounds(checks)
    check_actual_bridges(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
