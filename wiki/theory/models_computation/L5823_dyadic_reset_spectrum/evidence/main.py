"""Check exact dyadic spectra, extrema, and two integer packet certificates.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5823_dyadic_reset_spectrum/evidence/main.py

The inverse recurrence is compared with independent Fraction forward
enumeration on every candidate dyadic through denominator exponent 12.
Forward extrema are checked through exponent 18. All witnesses are embedded;
arithmetic is exact and runtime is seconds. The written denominator induction,
not this finite enumeration, proves the recurrence for arbitrary input.
"""

from __future__ import annotations

from fractions import Fraction
from functools import cache

from tools import Checker, evidence_parser


def require(ok: bool, message: str) -> None:
    """Fail on a broken guard or unverified endpoint, also under python -O."""
    if not ok:
        raise ValueError(message)


def normalize(a: int, b: int) -> tuple[int, int]:
    """Reduce a dyadic pair to its odd numerator, or an integer."""
    while b and a % 2 == 0:
        a //= 2
        b -= 1
    return a, b


def parents(a: int, b: int) -> list[tuple[str, tuple[int, int], int]]:
    """List every dyadic inverse branch with its U/V cost."""
    den = 1 << b
    result = [('P', normalize(4 * a + 2 * den, b), 0)]
    if a % 3 == 0:
        result.append(('U', normalize(4 * a // 3, b), 1))
    if (2 * a - den) % 3 == 0:
        result.append(('V', normalize((2 * a - den) // 3, b), 1))
    return result


@cache
def spectrum(a: int, b: int) -> int:
    """Return a bit mask of all first-integer head weights."""
    if b == 0:
        return int(a == -1)
    if b == 1 or 4 * a < -3 * (1 << b) or a > 3 ** (b - 2) - (1 << b):
        return 0
    result = 0
    for _, (child_a, child_b), weight in parents(a, b):
        require(child_b < b, 'Denominator rank did not decrease')
        result |= spectrum(child_a, child_b) << weight
    return result


def forward_images(bound: int) -> list[dict[Fraction, int]]:
    """Independently enumerate all forward images and weights from -1."""
    levels: list[dict[Fraction, int]] = [{} for _ in range(bound + 1)]
    levels[2][Fraction(-3, 4)] = 3
    for b in range(2, bound + 1):
        for z, mask in levels[b].items():
            for child, bits, weight in (
                ((3 * z + 1) / 2, 1, 1),
                (3 * z / 4, 2, 1),
                ((z - 2) / 4, 2, 0),
            ):
                require(child.denominator == 1 << (b + bits), 'Forward binary cost')
                if b + bits <= bound:
                    old = levels[b + bits].get(child, 0)
                    levels[b + bits][child] = old | (mask << weight)
    return levels


def dyadic_word(z: Fraction, word: str) -> tuple[Fraction, int]:
    """Replay one head with every guard and first-integer condition."""
    weight = 0
    for letter in word:
        require(z.denominator > 1, 'Head continued after first integer')
        if letter == 'P':
            z = 4 * z + 2
        elif letter == 'U':
            require(z.numerator % 3 == 0, 'Missing dyadic U guard')
            z = 4 * z / 3
            weight += 1
        elif letter == 'V':
            require(
                (2 * z.numerator - z.denominator) % 3 == 0, 'Missing dyadic V guard'
            )
            z = (2 * z - 1) / 3
            weight += 1
        else:
            raise ValueError('Unknown inverse letter')
    return z, weight


def step(n: int) -> int:
    """Apply the literal section map to a nonnegative integer."""
    return (3 * n + 1) // 2 if n % 2 else (3 * n // 4 if n % 4 == 0 else (n - 2) // 4)


def branch(n: int) -> str:
    """Name the branch selected by the integer, without an assumed itinerary."""
    return 'o' if n % 2 else ('u' if n % 4 == 0 else 'p')


def inverse(n: int, letter: str) -> int:
    """Replay a literal inverse letter and its forward identity."""
    if letter == 'P':
        result = 4 * n + 2
    elif letter == 'U':
        require(n % 3 == 0, 'Missing integer U guard')
        result = 4 * n // 3
    elif letter == 'V':
        require(n % 3 == 2, 'Missing integer V guard')
        result = (2 * n - 1) // 3
    else:
        raise ValueError('Unknown inverse letter')
    require(result >= 0 and step(result) == n, 'False integer inverse identity')
    return result


def packet_certificate(r: int, forward: str, head: str, tail: int) -> bool:
    """Replay a fixed original through its packet, reset head, and growing tail."""
    original = 12 * 8**r - 3
    x = original
    for _ in range(2 * r):
        x = step(x)
    require(x == 12 * 9**r - 3, 'Incorrect packet exit')
    reference = Fraction(-3)
    for letter in forward:
        require(branch(x) == letter, 'Forward word lacks its integer guard')
        x = step(x)
        if letter == 'o':
            reference = (3 * reference + 1) / 2
        elif letter == 'u':
            reference = 3 * reference / 4
        else:
            reference = (reference - 2) / 4
    require(dyadic_word(reference, head)[0] == -1, 'Head does not reset reference')
    merge = x
    for letter in head:
        x = inverse(x, letter)
    require(x == 3**tail - 1, 'Wrong actual reset value')
    for _ in range(tail):
        x = inverse(x, 'V')
    require(x == 2**tail - 1 and x < original, 'Owner fails original threshold')
    for _ in range(len(head) + tail):
        x = step(x)
    return x == merge


def native_minimum(n: int, multiplier: int, constant: int) -> int:
    """Assign a cycle label only after finishing the native trajectory."""
    seen: dict[int, int] = {}
    values: list[int] = []
    while n not in seen:
        require(len(values) < 1000, 'Unresolved native trajectory; no label')
        seen[n] = len(values)
        values.append(n)
        n = n // 2 if n % 2 == 0 else (multiplier * n + constant) // 2
    return min(values[seen[n] :])


def main() -> int:
    """Check the precise finite domains and the retained individual witnesses."""
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    levels = forward_images(18)
    checker.check('integer root', spectrum(-1, 0) == 1)
    for a in (-4, -3, -2, 0, 1):
        checker.check(f'other integer {a}', spectrum(a, 0) == 0)
    for b in range(2, 13):
        for a in range(-(1 << b) + 1, 3 ** (b - 2) - (1 << b) + 1, 2):
            expected = levels[b].get(Fraction(a, 1 << b), 0)
            checker.check(f'complete spectrum {a}/{1 << b}', spectrum(a, b) == expected)
    for b in range(2, 19):
        checker.check(
            f'minimum at binary cost {b}',
            min(levels[b]) == -Fraction(2, 3) - Fraction((-1) ** b, 3 * (1 << b)),
        )
        maxima: dict[int, int] = {}
        for z, mask in levels[b].items():
            d = z.numerator + (1 << b)
            for j in range(b):
                if mask & (1 << j):
                    maxima[j] = max(maxima.get(j, 0), d)
        checker.check(f'zero weight parity {b}', (0 in maxima) == (b % 2 == 0))
        for j, actual in maxima.items():
            expected = (
                ((1 << b) - 1) // 3 if j == 0 else 3 ** (j - 1) * (2 ** (b - j) - 1)
            )
            checker.check(f'exact maximum at {b},{j}', actual == expected)
    hole = Fraction(-8193, 16384)
    hole_mask = sum(1 << j for j in (1, 2, 5, 6))
    checker.check('complete noninterval spectrum', spectrum(-8193, 14) == hole_mask)
    checker.check('independent noninterval spectrum', levels[14].get(hole) == hole_mask)
    for weight, word in (
        (1, 'UPPPPPP'),
        (2, 'UPPPPPU'),
        (5, 'PVVPUVVPP'),
        (6, 'PVVPUVVPU'),
    ):
        checker.check(
            f'gap witness weight {weight}', dyadic_word(hole, word) == (-1, weight)
        )
    z = hole
    for t in range(17):
        checker.check(
            f'forced P lift {t}',
            spectrum(z.numerator, z.denominator.bit_length() - 1) == hole_mask,
        )
        z = (z - 2) / 4
    checker.check('greedy dyadic failure', spectrum(-7, 3) == 0)
    for weight, word in ((1, 'PVP'), (2, 'PVU')):
        checker.check(
            f'greedy repair {word}',
            dyadic_word(Fraction(-21, 32), word) == (-1, weight),
        )
    for r, forward, head, tail in (
        (63, 'opoooooooououpooopopopooo', 'PPUPPVVPVVVVUUPPUU', 136),
        (1023, 'opoooooooooooouoppooppupou', 'PVVUPPUUPVVUPVPPPUU', 2056),
    ):
        checker.check(
            f'literal packet witness {r}', packet_certificate(r, forward, head, tail)
        )
    checker.check('plus UV identity', inverse(inverse(6, 'U'), 'V') == 5)
    checker.check(
        'native minus control basins',
        (native_minimum(20, 3, -1), native_minimum(17, 3, -1)) == (5, 17),
    )
    checker.check(
        'native five control basins',
        (native_minimum(20, 5, 1), native_minimum(17, 5, 1)) == (13, 17),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
