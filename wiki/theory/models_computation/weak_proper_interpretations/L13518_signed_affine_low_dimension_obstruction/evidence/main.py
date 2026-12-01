#!/usr/bin/env python3
"""Checks for L13518 (no signed affine pair through dimension three).

T is the shortcut map: T(n) = n/2 for even n and (3n + 1)/2 for odd n, and
L(n) = floor(log2 n). A state z(n) is defined by z(1) = s and
z(2m + i) = A_i z(m) + c_i, and W(n) = L(n) + |z(n)|^2.

Checks (section numbers are those of the proof page):

1. The Setting. For random rational parameters in dimensions one, two and
   three and every m up to 300: the four-tuple q(m) and the triple delta(m)
   obey their recursions, delta takes the values 111, 112, 122, 222, and the
   two inequalities of the criterion are the two comparisons of W. The
   readout 4 L(n) + Q(z(n)) with a positive definite Q equals four times
   the value of a transformed affine state.
2. Section 1.3. For k up to 12 and prefixes P up to 40: the interval of
   2^j integers after P 2^j holds a multiple of 3^(k+1); its predecessor Y
   has the binary prefix P; X = 2^k u - 1 reaches Y by k odd steps; the
   bounds on u and on L(X).
3. Section 3. The edge from p 2^k - 1; the identity behind U(6) and U(15);
   the numeral of p 2^N - 1 - h; the two families of popcount differences;
   the interval of section 3.4.
4. Section 4.2. Family 1 for t up to 4: the integers, the steps, the period
   of 1/3^t (its length, its balance, its windows). Family 2 on sampled
   members: the steps, the lengths, the common suffix of section 5.3. The
   adverse member of section 4.5: its residues, the four ones of its high
   block, and the proportion 30003/155098 of ones at K = 59999.
5. Sections 5.2 and 5.3. The ancestor of the division test and its
   numeral; uniform remainders in the long division; the interval of the
   leading block for q = 9 and P_0 = 7 lies above the old restriction.
6. Section 5.5. The increment of two composed loops; the quadratic
   coefficient of a repeated loop in the two positions of the stable
   coordinate; the example of a reset counter.
7. Section 6. The successors of 5 and of 101 on the four controls; W = L on
   the bounded control; the two zero-map examples of dimension one.
8. Direct search for a counterexample. For all 59049 scalar tuples with
   entries in {-2, -3/2, ..., 2} the value rises at some n <= 12, and 12 is
   attained. Random rational pairs in dimensions two and three with small
   entries: each rises at some n < 200.

What the run cannot show: the claim, which is about all real parameters.
The proof takes limits that no finite run tests. The run checks the exact
identities and the integer families the proof builds on, and check 8
searches finite sets of rational parameters and nothing more. All
arithmetic is exact, in integers and rationals. The program reads no
input and writes no file. Exit status 0 means every check passed.

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence/main.py

Runtime: a few seconds.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction

from tools import Checker, evidence_parser

Vector = tuple[Fraction, ...]
Affine = tuple[tuple[Vector, ...], Vector]


class Stream:
    """A fixed pseudo-random sequence."""

    def __init__(self, seed: int) -> None:
        """Start the sequence at a seed."""
        self.state = seed

    def below(self, bound: int) -> int:
        """Return the next value, reduced modulo a bound."""
        self.state = (self.state * 6364136223846793005 + 1442695040888963407) % 2**64
        return (self.state >> 33) % bound

    def rational(self, span: int, denominator: int) -> Fraction:
        """Return a rational in [-span, span] with a given denominator."""
        return Fraction(
            self.below(2 * span * denominator + 1) - span * denominator, denominator
        )


def step(n: int) -> int:
    """Return T(n)."""
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2


def iterate(n: int, steps: int) -> int:
    """Return T^steps(n)."""
    for _ in range(steps):
        n = step(n)
    return n


def length(n: int) -> int:
    """Return L(n)."""
    return n.bit_length() - 1


def ceil_log2(n: int) -> int:
    """Return the least j with 2^j >= n."""
    return (n - 1).bit_length()


def act(affine: Affine, vector: Vector) -> Vector:
    """Return A v + c."""
    matrix, shift = affine
    return tuple(
        sum(a * v for a, v in zip(row, vector, strict=True)) + c
        for row, c in zip(matrix, shift, strict=True)
    )


def norm2(vector: Vector) -> Fraction:
    """Return the squared Euclidean norm."""
    return sum((v * v for v in vector), Fraction(0))


def random_affine(stream: Stream, size: int, span: int = 2) -> Affine:
    """Return a random rational affine map."""
    matrix = tuple(
        tuple(stream.rational(span, 2) for _ in range(size)) for _ in range(size)
    )
    return matrix, tuple(stream.rational(span, 2) for _ in range(size))


class Value:
    """The states z(n) and the value W(n) of one choice of parameters."""

    def __init__(self, start: Vector, maps: tuple[Affine, Affine]) -> None:
        """Store the parameters."""
        self.maps = maps
        self.states: dict[int, Vector] = {1: start}

    def state(self, n: int) -> Vector:
        """Return z(n)."""
        if n not in self.states:
            self.states[n] = act(self.maps[n % 2], self.state(n // 2))
        return self.states[n]

    def value(self, n: int) -> Fraction:
        """Return W(n)."""
        return length(n) + norm2(self.state(n))

    def first_rise(self, limit: int) -> int | None:
        """Return the least n >= 2 below the limit with W(n) < W(T(n))."""
        return next(
            (n for n in range(2, limit) if self.value(n) < self.value(step(n))), None
        )


def check_setting(checker: Checker) -> None:
    """Check 1: the four-tuple criterion and the change of readout."""
    stream, good, seen = Stream(3), True, set()
    for size in (1, 2, 3):
        for _ in range(6):
            maps = (random_affine(stream, size), random_affine(stream, size))
            start = tuple(stream.rational(2, 2) for _ in range(size))
            model = Value(start, maps)

            def tuple_at(m: int, model: Value = model) -> tuple[Vector, ...]:
                """Return q(m)."""
                return tuple(model.state(n) for n in (m, 3 * m, 3 * m + 1, 3 * m + 2))

            def delta(m: int) -> tuple[int, ...]:
                """Return delta(m)."""
                return tuple(length(3 * m + i) - length(m) for i in range(3))

            good &= tuple_at(1) == (
                start,
                act(maps[1], start),
                act(maps[0], act(maps[0], start)),
                act(maps[1], act(maps[0], start)),
            )
            good &= delta(1) == (1, 2, 2)
            for m in range(1, 301):
                a, b, c, e = tuple_at(m)
                u, v, w = delta(m)
                seen.add((u, v, w))
                good &= tuple_at(2 * m) == (
                    act(maps[0], a),
                    act(maps[0], b),
                    act(maps[1], b),
                    act(maps[0], c),
                )
                good &= tuple_at(2 * m + 1) == (
                    act(maps[1], a),
                    act(maps[1], c),
                    act(maps[0], e),
                    act(maps[1], e),
                )
                good &= delta(2 * m) == (u, u, v) and delta(2 * m + 1) == (v, w, w)
                good &= 1 + norm2(act(maps[0], a)) - norm2(a) == model.value(
                    2 * m
                ) - model.value(m)
                good &= 1 - w + norm2(act(maps[1], a)) - norm2(e) == model.value(
                    2 * m + 1
                ) - model.value(3 * m + 2)
    checker.check(
        'the four-tuple, its triple and the two inequalities obey the Setting on 18 random models',
        good,
    )
    checker.check(
        'the triple takes exactly the values 111, 112, 122, 222',
        seen == {(1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2)},
    )
    # the readout 4 L + |M z|^2 in dimension two, with M = [[1, 1], [0, 2]]
    change = ((Fraction(1), Fraction(1)), (Fraction(0), Fraction(2)))
    inverse = ((Fraction(1), Fraction(-1, 2)), (Fraction(0), Fraction(1, 2)))

    def times(
        left: tuple[Vector, ...], right: tuple[Vector, ...]
    ) -> tuple[Vector, ...]:
        """Return the product of two square matrices."""
        return tuple(
            tuple(sum(left[i][k] * right[k][j] for k in range(2)) for j in range(2))
            for i in range(2)
        )

    good = True
    for _ in range(5):
        maps = (random_affine(stream, 2), random_affine(stream, 2))
        start = tuple(stream.rational(2, 2) for _ in range(2))
        moved = tuple(
            (
                times(times(change, matrix), inverse),
                tuple(v / 2 for v in act((change, (Fraction(0),) * 2), shift)),
            )
            for matrix, shift in maps
        )
        first = Value(start, maps)
        second = Value(
            tuple(v / 2 for v in act((change, (Fraction(0),) * 2), start)),
            (moved[0], moved[1]),
        )
        for n in range(1, 200):
            readout = 4 * length(n) + norm2(
                act((change, (Fraction(0),) * 2), first.state(n))
            )
            good &= readout == 4 * second.value(n)
    checker.check(
        'the readout 4 L + Q(z) is four times the value of a transformed affine state',
        good,
    )


def check_growth(checker: Checker) -> None:
    """Check 2: the integers of section 1.3."""
    good = True
    for k in range(1, 13):
        j = 2 + ceil_log2(3**k)
        good &= 4 * 3**k <= 2**j < 8 * 3**k
        for prefix in range(1, 41):
            low, high = prefix * 2**j + 1, (prefix + 1) * 2**j
            multiple = -(-low // 3 ** (k + 1)) * 3 ** (k + 1)
            good &= multiple <= high
            u = multiple // 3**k
            source, target = 2**k * u - 1, 3**k * u - 1
            good &= (
                u % 3 == 0 and target >> j == prefix and iterate(source, k) == target
            )
            good &= all(iterate(source, i) % 2 == 1 for i in range(k))
            good &= source % 3 != 0 and target % 3 != 0 and target > source
            good &= u <= 8 * (prefix + 1) and length(source) <= length(prefix) + k + 4
    checker.check(
        'section 1.3: the multiple of 3^(k+1), the prefix of Y, the k odd steps from X and the two bounds',
        good,
    )


def popcount(n: int) -> int:
    """Return the number of ones of n."""
    return bin(n).count('1')


def check_dimension_one(checker: Checker) -> None:
    """Check 3: the finite facts of section 3."""
    good = True
    for p in range(2, 60):
        for k in range(1, 24):
            good &= step(p * 2**k - 1) == 3 * p * 2 ** (k - 1) - 1
            good &= bin(p * 2**k - 1) == bin(p - 1) + '1' * k
            good &= 0 <= length(3 * p * 2 ** (k - 1) - 1) - length(p * 2**k - 1) <= 1
    checker.check(
        'section 3.2: the edge from p 2^k - 1, its numerals and its gain of length',
        good,
    )
    stream, good = Stream(5), True
    for _ in range(200):
        a, b, y1 = (stream.rational(3, 4) for _ in range(3))
        c = -a * y1
        y2 = a * y1 + c
        y7 = b * b * y1
        good &= y2 == 0 and b * y2 == 0 and a * y7 + c == a * (b * b - 1) * y1
    checker.check('section 3.2: if y(2) = 0 then y(14) = a (b^2 - 1) y(1)', good)
    good = True
    for p in range(2, 12):
        for j in range(1, 8):
            for h in range(2**j):
                size = j + 5
                number = p * 2**size - 1 - h
                complement = format(2**j - 1 - h, f'0{j}b')
                good &= bin(number) == bin(p - 1) + '1' * (size - j) + complement
                good &= complement.count('0') == popcount(h)
    checker.check(
        'section 3.3: the numeral of p 2^N - 1 - h ends with the complement of h', good
    )
    good = True
    for j in range(1, 201):
        block = sum(64**i for i in range(j))
        good &= popcount(3 * block) - popcount(block) == j
        good &= popcount(33 * block) - popcount(11 * block) == -j
    checker.check(
        'section 3.3: the popcount differences are j and -j on the two families', good
    )
    good = True
    for k in range(1, 31):
        j = 1 + ceil_log2(3**k)
        good &= 2 * 3**k <= 2**j < 4 * 3**k
        for prefix in range(1, 61):
            multiple = -(-(prefix * 2**j + 1) // 3**k) * 3**k
            u = multiple // 3**k
            good &= multiple <= (prefix + 1) * 2**j and 2 <= u <= 4 * (prefix + 1)
            good &= (multiple - 1) >> j == prefix
    checker.check(
        'section 3.4: the multiple 3^k u with 2 <= u <= 4 (P + 1) and its predecessor',
        good,
    )


def period(numerator: int, modulus: int) -> str:
    """Return one period of the binary expansion of numerator / modulus, for an odd modulus."""
    digits, rest = [], numerator
    while True:
        rest *= 2
        digits.append(str(rest // modulus))
        rest %= modulus
        if rest == numerator:
            return ''.join(digits)


def check_families(checker: Checker, quick: bool) -> None:
    """Check 4: the two families of section 4.2 and the adverse member of section 4.5."""
    good = True
    for t in range(1, 5):
        q = 3**t
        word = period(1, q)
        good &= len(word) == 2 * 3 ** (t - 1) and word.count('0') == word.count('1')
        window = ceil_log2(q)
        doubled = word + word
        good &= all(
            '0' in doubled[i : i + window] and '1' in doubled[i : i + window]
            for i in range(len(word))
        )
        orbit = {pow(2, i, q) for i in range(len(word))}
        good &= orbit == {r for r in range(1, q) if r % 3}
        for multiple in range(1, 4):
            k = multiple * 2 * 3**t - 1
            c, rest = divmod(2 ** (k + 1) - 1, q)
            x = 2**t * c - 1
            good &= (
                rest == 0
                and c % 2 == 1
                and iterate(x, t) == 3**t * c - 1 == 2 ** (k + 1) - 2
            )
            good &= (
                all(iterate(x, i) % 2 == 1 for i in range(t))
                and iterate(x, t + 1) == 2**k - 1
            )
            good &= format(c, f'0{k + 1}b') == word * ((k + 1) // len(word))
    checker.check(
        'family 1: the integers, the steps to 2^k - 1 and the period of 1/3^t for t up to 4',
        good,
    )
    stream, good = Stream(9), True
    for t in (1, 2, 3):
        q = 3**t
        for big in (20, 41, 77):
            for _ in range(8):
                size = length(3**big) + 4
                a = 2**size + stream.below(2**size)
                a += (pow(2, -(big + 1), q) - a) % q
                x, rest = divmod(2**t * (a * 2 ** (big + 1) - 1), q)
                x -= 1
                y = a * 3**big - 1
                good &= rest == 0 and iterate(x, t + 1 + big) == y
                parities = ''.join(str(iterate(x, i) % 2) for i in range(t + 1 + big))
                good &= parities == '1' * t + '0' + '1' * big
                for low in (3, 8, 12):
                    good &= (x - (-1 - 2**t * pow(q, -1, 2**low))) % 2**low == 0
    checker.check(
        'family 2: the steps from x to y and the common suffix -1 - 2^t/q on 72 members',
        good,
    )
    k = 599 if quick else 59999
    a = 9 * 2 ** length(3**k) + 10
    x = 2 * (a * 2 ** (k + 1) - 1) // 3 - 1
    y = a * 3**k - 1
    facts = (
        x % 4 == 1
        and y % 4 == 1
        and x % 3 != 0
        and popcount(a // 3) == 4
        and (a * 2 ** (k + 1)) % 3 == 1
    )
    checker.check(
        f'the adverse member at K = {k}: suffix 01 at both ends, source prime to three, four ones in the high block',
        facts,
    )
    ones = Fraction(bin(x)[3:].count('1'), length(x))
    expected = Fraction(101, 517) if quick else Fraction(30003, 155098)
    checker.check(
        f'its proportion of ones is {expected}, below 1/5',
        ones == expected and ones < Fraction(1, 5),
    )
    checker.check(
        'it is joined to its target by the steps of family 2', iterate(x, k + 2) == y
    )


def check_division(checker: Checker) -> None:
    """Check 5: the division test of section 5.2 and the interval of section 5.3."""
    stream, good = Stream(13), True
    for t in (1, 2, 3):
        q = 3**t
        for _ in range(40):
            target = 2**20 + stream.below(2**20)
            if target % 3 == 0:
                target += 1
            j = next(i for i in range(1, 6 * q) if (2**i * target + 1) % (3 * q) == 0)
            source = 2**t * (2**j * target + 1) // q - 1
            good &= iterate(source, t + j) == target and source % 3 != 0
            good &= (
                ''.join(str(iterate(source, i) % 2) for i in range(t + j))
                == '1' * t + '0' * j
            )
            good &= bin(source) == bin(2**j * target // q) + '1' * t
    checker.check(
        'section 5.2: the ancestor takes t odd and j even steps and is the quotient followed by t ones',
        good,
    )
    good = True
    for q in (3, 9, 27):
        for first in (q, 5 * q):
            for bits in range(1, 7):
                for word in range(2**bits):
                    remainders = sorted(
                        ((first + i) * 2**bits + word) % q for i in range(q)
                    )
                    good &= remainders == list(range(q))
    checker.check(
        'section 5.2: the remainders are uniform when the prefix runs over q consecutive integers',
        good,
    )
    good = True
    for size in range(10, 40):
        j = size - 5  # 2^size <= 63 * 2^j < 2^(size + 1)
        good &= 2**size <= 63 * 2**j < 2 ** (size + 1)
        least = 9 * (7 * 2**j + 2**j // 4)
        good &= least >= 2 ** (size + 1)
    checker.check(
        'section 5.3: for q = 9 and P_0 = 7 the new interval lies above the old restriction',
        good,
    )


def check_loops(checker: Checker) -> None:
    """Check 6: the loop identities of section 5.5."""
    stream, good = Stream(17), True
    for _ in range(300):
        slopes = [Fraction(stream.below(7) - 3, 4) for _ in range(2)]
        fixed = [stream.rational(3, 2) for _ in range(2)]
        pulls = [stream.rational(3, 2) for _ in range(2)]
        shifts = [(1 - b) * c for b, c in zip(slopes, fixed, strict=True)]
        shears = [h * (b - 1) for h, b in zip(pulls, slopes, strict=True)]
        drifts = [-e * c for e, c in zip(shears, fixed, strict=True)]
        # each loop alone has steady increment f + e d / (1 - b) = 0
        good &= all(
            f + e * c == 0 for f, e, c in zip(drifts, shears, fixed, strict=True)
        )
        point = (slopes[1] * shifts[0] + shifts[1]) / (1 - slopes[0] * slopes[1])
        middle = slopes[0] * point + shifts[0]
        gain = shears[0] * point + drifts[0] + shears[1] * middle + drifts[1]
        good &= gain == (pulls[0] - pulls[1]) * (middle - point)
        good &= gain == (pulls[0] - pulls[1]) * (fixed[0] - fixed[1]) * (
            1 - slopes[0]
        ) * (1 - slopes[1]) / (1 - slopes[0] * slopes[1])
    checker.check('section 5.5: the increment of two composed zero-drift loops', good)
    good = True
    for _ in range(60):
        b = Fraction(stream.below(5) - 2, 4)
        plain, v, d, u, w, c, f = (stream.rational(2, 2) for _ in range(7))
        x, z, y = (stream.rational(2, 2) for _ in range(3))
        values = []
        for _ in range(64):  # the stable coordinate in the middle
            x, z, y = x + u * z + w * y + c, b * z + v * y + d, y + plain
            values.append(x)
        good &= abs(
            values[-1] - 2 * values[-2] + values[-3] - plain * (w + u * v / (1 - b))
        ) < Fraction(1, 10**12)
        x, y, z = (stream.rational(2, 2) for _ in range(3))
        values = []
        for _ in range(64):  # the stable coordinate at the bottom
            x, y, z = x + plain * y + w * z + c, y + v * z + d, b * z + f
            values.append(x)
        good &= abs(
            values[-1] - 2 * values[-2] + values[-3] - plain * (d + v * f / (1 - b))
        ) < Fraction(1, 10**12)
    checker.check(
        'section 5.5: the second difference of a repeated loop tends to the product of the two increments',
        good,
    )
    counter, total = 0, 0
    for digit in '10110' * 20 + '0' * 50:
        total += counter
        counter = 0 if digit == '1' else counter + 1
    start = 0
    counter = 0
    for digit in '10110' * 20:
        start += counter
        counter = 0 if digit == '1' else counter + 1
    checker.check(
        'section 5.5: fifty appended zeros add at least 50 * 49 / 2 to the summed reset counter',
        total - start >= 50 * 49 // 2,
    )


def check_controls(checker: Checker) -> None:
    """Check 7: the controls of section 6."""
    controls = {
        'bounded': lambda n: n - 1,
        '3x - 1': lambda n: (3 * n - 1) // 2,
        '5x + 1': lambda n: (5 * n + 1) // 2,
        'divergent': lambda n: (3 * n + 3) // 2 if n % 4 == 1 else (3 * n + 1) // 2,
    }
    checker.check(
        'T(5) = 8; the controls send 5 to 4, 7, 13, 9',
        step(5) == 8 and [f(5) for f in controls.values()] == [4, 7, 13, 9],
    )
    good = all(
        iterate(2**k * u - 1, k) == 3**k * u - 1
        for k in range(1, 30)
        for u in range(1, 40)
    )
    checker.check('T^k(2^k u - 1) = 3^k u - 1', good)
    multiples = [n for n in range(145, 161) if n % 9 == 0]
    checker.check(
        'for P = 9, k = 1: the multiple is 153, T(101) = 152, and the controls send 101 to 100, 151, 253, 153',
        multiples == [153]
        and step(101) == 152
        and [f(101) for f in controls.values()] == [100, 151, 253, 153],
    )
    good = all(
        length(2 * m) - length(m) == 1 and length(2 * m + 1) - length(2 * m) == 0
        for m in range(1, 4000)
    )
    checker.check('on the bounded control W = L has slacks 1 and 0', good)
    good = all(
        controls['divergent'](n) % 2 == 1 and controls['divergent'](n) > n
        for n in range(1, 4000, 2)
    )
    checker.check(
        'on the divergent control every odd integer goes to a larger odd one', good
    )
    zero = ((((Fraction(0),),), (Fraction(0),)),) * 2
    first, second = (
        Value((Fraction(2),), (zero[0], zero[1])),
        Value((Fraction(0),), (zero[0], zero[1])),
    )
    checker.check(
        'both maps zero, s = 2: the even slack at 2 is -3',
        first.value(2) - first.value(1) == -3,
    )
    checker.check(
        'both maps zero, s = 0: the even slack at 2 is 1 and the odd slack at 3 is -1',
        second.value(2) - second.value(1) == 1
        and second.value(3) - second.value(5) == -1,
    )


def check_search(checker: Checker, quick: bool) -> None:
    """Check 8: a direct search for a counterexample on rational parameters."""
    grid = [Fraction(i, 2) for i in range(-4, 5, 2 if quick else 1)]
    worst = 0
    for s, a, c0, b, c1 in itertools.product(grid, repeat=5):
        rise = Value((s,), ((((a,),), (c0,)), (((b,),), (c1,)))).first_rise(40)
        worst = max(worst, rise if rise is not None else 40)
    expected = 11 if quick else 12
    checker.check(
        f'all {len(grid) ** 5} scalar tuples on the grid: the value rises at some n <= {expected}, attained',
        worst == expected,
    )
    stream = Stream(23)
    for size in (2, 3):
        worst = 0
        for _ in range(60 if quick else 400):
            maps = (random_affine(stream, size, 1), random_affine(stream, size, 1))
            rise = Value(
                tuple(stream.rational(1, 2) for _ in range(size)), maps
            ).first_rise(200)
            worst = max(worst, rise if rise is not None else 200)
        checker.check(
            f'random rational pairs in dimension {size}: each rises at some n < 200 (latest {worst})',
            worst < 200,
        )


def main() -> int:
    """Run every check and return the exit status."""
    args = evidence_parser(__doc__.split('\n')[0]).parse_args()
    checker = Checker()
    check_setting(checker)
    check_growth(checker)
    check_dimension_one(checker)
    check_families(checker, args.quick)
    check_division(checker)
    check_loops(checker)
    check_controls(checker)
    check_search(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    sys.exit(main())
