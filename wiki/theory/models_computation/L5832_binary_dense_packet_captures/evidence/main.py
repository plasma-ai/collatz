"""Check the exact two-family captures and their binary cylinder intersections.

Run from the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5832_binary_dense_packet_captures/evidence/main.py

Inputs are embedded; arithmetic is integer or Fraction. Runtime is seconds.
Guard failures raise under python -O. The written proof supplies the
infinite implications; no universal original or exponent coverage is tested.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def step(x: int) -> int:
    return (3 * x + 1) // 2 if x % 2 else 3 * x // 4 if x % 4 == 0 else (x - 2) // 4


def inverse(x: int, word: str) -> int:
    for letter in word:
        before = x
        if letter == 'P':
            x = 4 * x + 2
        elif letter == 'U':
            require(x % 3 == 0, 'U guard')
            x = 4 * x // 3
        else:
            require(letter == 'V' and x % 3 == 2, 'V guard')
            x = (2 * x - 1) // 3
        require(step(x) == before, 'inverse edge')
    return x


def affine(word: str) -> tuple[Fraction, Fraction]:
    slope, offset = Fraction(1), Fraction(0)
    for letter in word:
        if letter == 'P':
            slope *= 4
            offset = 4 * offset + 2
        elif letter == 'U':
            slope *= Fraction(4, 3)
            offset *= Fraction(4, 3)
        else:
            require(letter == 'V', 'affine letter')
            slope *= Fraction(2, 3)
            offset = (2 * offset - 1) / 3
    return slope, offset


def native_minimum(x: int, a: int, b: int) -> int:
    seen: dict[int, int] = {}
    path: list[int] = []
    while x not in seen:
        require(len(path) < 10000, 'unresolved native trajectory')
        seen[x] = len(path)
        path.append(x)
        x = x // 2 if x % 2 == 0 else (a * x + b) // 2
    return min(path[seen[x] :])


def crt_exponent(c: int, h: int, base: int, period: int) -> int:
    modulus = 2**h
    require((base - c) % 2 == 0, 'incompatible parity')
    k = ((base - c) // 2) * pow(modulus // 2, -1, period // 2) % (period // 2)
    r = c + modulus * k
    require(r % modulus == c and (r - base) % period == 0, 'CRT result')
    return r


def readable_exit(q: int, r: int, word: str) -> bool:
    bits = sum(1 if letter == 'o' else 2 for letter in word)
    x = (q * pow(9, r, 2**bits) - 3) % (2**bits)
    for letter in word:
        actual = 'o' if x % 2 else 'u' if x % 4 == 0 else 'p'
        if actual != letter:
            return False
        x = step(x)
    return True


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    check = Checker(quiet=True)
    specs = [
        (12, 13, 162, 0, 'PVP', 6, 707, 2048, -843, 2187),
        (60, 33404, 39366, 3, 'PVPPPVVVVUU', 11, 72835, 524288, 162831, 531441),
    ]
    for q, base, period, packets, head, extra, unit, aa, bb, den in specs:
        reserve = 2 * packets + 1
        binary = sum(1 if letter == 'V' else 2 for letter in head)
        shadow = inverse(-3, head)
        v = -shadow - 1
        check.check(
            f'head counts {q}', sum(letter != 'P' for letter in head) == reserve
        )
        check.check(
            f'base guard {q}',
            (q // 3) * pow(8, base - packets, 3**extra) % (3**extra) == unit,
        )
        check.check(f'period guard {q}', pow(8, period, 3**extra) == 1)
        check.check(f'actual extra guard {q}', (2**binary * unit - v) % (3**extra) == 0)
        check.check(f'first extra shadow guard fails {q}', shadow % 3 != 2)
        slope, offset = affine(head + 'V' * extra)
        packet_slope = Fraction(9, 8) ** packets
        check.check(
            f'affine formula {q}',
            (slope * packet_slope, slope * (3 * packet_slope - 3) + offset)
            == (Fraction(aa, den), Fraction(bb, den)),
        )
        for r in [base, base + period]:
            n = q * 8**r - 3
            x = n
            for _ in range(packets):
                require(x % 2 == 1, 'packet o guard')
                x = step(x)
                require(x % 4 == 0, 'packet u guard')
                x = step(x)
            word = head + 'V' * extra
            m = inverse(x, word)
            check.check(
                f'actual smaller endpoint {q},{r}',
                0 <= m < n and den * m == aa * n + bb,
            )
            y = m
            for _ in word:
                y = step(y)
            check.check(f'common future {q},{r}', y == x)
        for h in range(1, 13):
            for c in range(base % 2, 2**h, 2):
                r = crt_exponent(c, h, base, period)
                check.check(
                    f'binary exponent CRT {q},{h},{c}',
                    r % (2**h) == c and (r - base) % period == 0,
                )
    cylinders = [
        (12, 175, 'opoooo'),
        (12, 13783, 'opoooo' + 'ou' * 2),
        (12, 863959, 'opoooo' + 'ou' * 4),
        (60, 584528, 'opouuu'),
        (60, 12551792, 'opouuu' + 'ou' * 2),
        (60, 1020321392, 'opouuu' + 'ou' * 4),
    ]
    for q, r, word in cylinders:
        base, period = (13, 162) if q == 12 else (33404, 39366)
        check.check(
            f'prescribed prefix {q},{r}',
            (r - base) % period == 0 and readable_exit(q, r, word),
        )
    check.check(
        'native controls',
        (
            native_minimum(20, 3, -1),
            native_minimum(17, 3, -1),
            native_minimum(20, 5, 1),
            native_minimum(17, 5, 1),
        )
        == (5, 17, 13, 17),
    )
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
