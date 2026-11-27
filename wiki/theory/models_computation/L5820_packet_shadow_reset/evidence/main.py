"""Replay the packet reset, its guards, growing tails and delayed stems.

From the repository root:
  uv run --no-sync python wiki/theory/models_computation/L5820_packet_shadow_reset/evidence/main.py

Checks the forward cylinder on all residues modulo 1024, one hundred
affine lifts, packet exponents through 96 with three ternary valuations
and three unit lifts, the q=60 progression through exponent 500, and
delayed stems through exponent 64. Exact integers and Fractions only;
no external inputs. Expected runtime is seconds. The written algebra,
not this finite replay, proves the infinite parameter assertions.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def require(ok: bool, message: str) -> None:
    if not ok:
        raise ValueError(message)


def step(n: int) -> int:
    return (3 * n + 1) // 2 if n % 2 else (3 * n // 4 if n % 4 == 0 else (n - 2) // 4)


def branch(n: int) -> str:
    return 'o' if n % 2 else ('u' if n % 4 == 0 else 'p')


def inverse(n: int, letter: str) -> int:
    if letter == 'P':
        result = 4 * n + 2
    elif letter == 'U':
        require(n % 3 == 0, 'U guard failed')
        result = 4 * n // 3
    else:
        require(letter == 'V' and n % 3 == 2, 'V guard failed')
        result = (2 * n - 1) // 3
    require(result >= 0 and step(result) == n, 'Inverse is not a literal integer edge')
    return result


def advance(n: int, count: int) -> int:
    for _ in range(count):
        n = step(n)
    return n


def valuation(n: int, prime: int) -> int:
    require(n > 0, 'Valuation needs a positive argument')
    count = 0
    while n % prime == 0:
        n //= prime
        count += 1
    return count


def certificate(r: int, k: int, unit: int) -> tuple[int, int]:
    q = 4 * 3**k * unit
    n = q * 8**r - 3
    x = n
    for j in range(r):
        require(x % 8 == 5, 'Packet guard failed')
        x = step(step(x))
        require(x == q * 9 ** (j + 1) * 8 ** (r - j - 1) - 3, 'Packet formula failed')
    require(x % 1024 == 953, 'Reset guard absent')
    for letter in 'opoupu':
        require(branch(x) == letter, 'Reset forward branch failed')
        x = step(x)
    merge = x
    for letter in 'PVPVU':
        x = inverse(x, letter)
    exponent = 2 * r + k + 1
    require(x == 3**exponent * unit - 1, 'Reset offset failed')
    for j in range(exponent):
        x = inverse(x, 'V')
        require(
            x == 2 ** (j + 1) * 3 ** (exponent - j - 1) * unit - 1,
            'Tail formula failed',
        )
    require(0 <= x < n, 'Endpoint did not pay the original index')
    require(advance(x, exponent + 5) == merge, 'Common future replay failed')
    return n, x


def native_minimum(n: int, multiplier: int, constant: int) -> int:
    values: list[int] = []
    seen: dict[int, int] = {}
    while n not in seen:
        require(len(values) < 1000, 'Unresolved native orbit; no basin label assigned')
        seen[n] = len(values)
        values.append(n)
        n = n // 2 if n % 2 == 0 else (multiplier * n + constant) // 2
    return min(values[seen[n] :])


def main() -> int:
    evidence_parser(__doc__ or '', quick=False).parse_args()
    checker = Checker(quiet=True)
    allowed = []
    for n in range(1024):
        x = n
        for letter in 'opoupu':
            if branch(x) != letter:
                break
            x = step(x)
        else:
            allowed.append(n)
    checker.check('exact binary guard', allowed == [953])
    for lift in range(100):
        x = 953 + 1024 * lift
        merge = advance(x, 6)
        y = merge
        for letter in 'PVPVU':
            y = inverse(y, letter)
        checker.check(
            f'affine reset {lift}', y == (3 * x + 5) // 4 and advance(y, 5) == merge
        )
    checker.check(
        'q=60 guard period',
        [r for r in range(32) if (60 * pow(9, r, 1024) - 3) % 1024 == 953] == [20],
    )
    for r in range(1, 97):
        for k in (0, 1, 4):
            residue = (239 * pow(3**k * pow(9, r, 256), -1, 256)) % 256
            units = [residue + 256 * j for j in range(5) if (residue + 256 * j) % 3][:3]
            require(len(units) == 3, 'Missing three unit lifts')
            for unit in units:
                n, m = certificate(r, k, unit)
                checker.check(
                    f'packet r={r} k={k} u={unit}',
                    Fraction(m + 1, n + 3) <= Fraction(1, 4),
                )
    for r in range(20, 501, 32):
        n, m = certificate(r, 1, 5)
        checker.check(f'fixed q family {r}', n == 60 * 8**r - 3 and m == 20 * 4**r - 1)
    for r in range(1, 65):
        q2 = (956 * pow(pow(9, r, 1024), -1, 1024)) % 1024
        q3 = (210 * pow(pow(8, r, 243), -1, 243)) % 243
        q = q2 + 1024 * (((q3 - q2) * pow(1024, -1, 243)) % 243)
        require(q > 0 and q % 12 == 0 and valuation(q, 3) == 1, 'Stem CRT failed')
        n, m = certificate(r, 1, q // 12)
        require((64 * n - 45) % 81 == 0, 'Stem was not integral')
        a = (64 * n - 45) // 81
        checker.check(
            f'delayed stem {r}',
            a > m
            and advance(a, 4) == n
            and (valuation(a + 1, 2), valuation(a, 3), valuation(a + 3, 2))
            == (2, 0, 1),
        )
    checker.check(
        'minus control basins',
        (native_minimum(20, 3, -1), native_minimum(17, 3, -1)) == (5, 17),
    )
    checker.check(
        'multiplier five control basins',
        (native_minimum(20, 5, 1), native_minimum(17, 5, 1)) == (13, 17),
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
