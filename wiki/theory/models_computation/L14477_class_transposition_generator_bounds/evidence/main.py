"""Check the odd component for the fourteen generators in L14477.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/L14477_class_transposition_generator_bounds/evidence/main.py

Both modes check all unit groups, the full affine certificate and the
bounded search from one. The proof supplies the infinite induction and
the two reductions from uniform halting. Only standard integer arithmetic
and the repository harness are needed.
"""

from __future__ import annotations

from math import gcd

from tools import Checker, evidence_parser

# A letter is the map y -> (a*y+b)/c. The last coordinate marks
# the endpoint of the move which must be prime to 113 and 163.
MOVES = {
    'F': (5, 0, 1, ''),
    'f': (1, 0, 5, ''),
    'G': (7, 0, 1, ''),
    'g': (1, 0, 7, ''),
    'S': (7, -4, 1, ''),
    's': (1, 4, 7, ''),
    'Q': (25, -16, 1, ''),
    'q': (1, 16, 25, ''),
    'U': (3, -2, 1, 'out'),
    'D': (1, 2, 3, 'in'),
}

# For y = m*t+r each row gives m, r and the alternative descent words.
ROWS = (
    (7, 0, 'g'),
    (105, 1, 'D FFUsFDDSfq GGUfSDDFsss'),
    (735, 36, 'UQFsDDg FUUUqFUssf FFUsFUUUqqg'),
    (735, 141, 'QUUssf QFsUUfsf QGUUqFssg'),
    (735, 246, 'FFUsUsf QUUsUsfD FFQgsUUqf'),
    (735, 351, 'FQQgDgq FFUsFsUq UQFsDDfUs'),
    (735, 456, 'UQFsDDfs FFUsgSSfq FFQgUqgSSfq'),
    (735, 561, 'UQFsDgD FFUsUUUUsfq FUUUqFUsFsUq'),
    (735, 666, 'FFUssf FUUFssDf FFQgUsqf'),
    (105, 71, 'FDg SDf QDGqf'),
    (105, 8, 'FDg UUUfs GQDgsf'),
    (105, 43, 'D UUUfs FFUsFDDSfq'),
    (525, 78, 'UUUfs SSfUUsUfsg GGSffUFssDf'),
    (525, 183, 'USff GUGUqgUFsg SFUUUUfsffs'),
    (525, 288, 'UUq GGUqg SGqUs'),
    (525, 393, 'SSDq UUUfs SQDGqq'),
    (2625, 498, 'UUUfs FSSDfSfq GSGSDfffs'),
    (2625, 1023, 'UUUfs FGUUUqUfsf SGUfqUUUss'),
    (2625, 1548, 'UUUfs QGUUqqf SGUfUfsf'),
    (2625, 2073, 'SSfq'),
    (2625, 2598, 'UUUfs FUUSfUqfD SFDGUSfqDf'),
    (35, 15, 'f'),
    (105, 22, 'D UUfs SfUUss'),
    (105, 57, 'SfD UUfs SfUUss'),
    (105, 92, 'FDg UUfs GQDgsf'),
    (105, 29, 'Uf FDg GQDgsf'),
    (105, 64, 'D Uf FFUsFDDSfq'),
    (105, 99, 'Uf FGUFUsUsfq GGUFUsssUq'),
    (7, 2, 'Fs'),
    (7, 3, 's'),
    (35, 4, 'Uf QgUq QgSfGUqg'),
    (35, 11, 'Us QgUq FUUUsq'),
    (105, 18, 'Us QgUq QgSfSDff'),
    (105, 53, 'Us QgUq FDFUsGUqg'),
    (105, 88, 'D Us QgUq'),
    (35, 25, 'f'),
    (35, 32, 'Us QgUq SfUUsg'),
    (35, 5, 'f'),
    (105, 12, 'SfD UUfGQDgDg SfQUFssDf'),
    (105, 47, 'UUfGQDgDg SfQDFUssf SfQUFssDf'),
    (105, 82, 'D UFQDDgq GUfSDDFss'),
    (105, 19, 'D Uf FUsGUqg'),
    (105, 54, 'Uf FUsGUqg QQgUqSfff'),
    (105, 89, 'Uf FUsGUqg SDSfUUsg'),
    (35, 26, 'UUFsUq FUUUqg GUUfUsg'),
    (105, 33, 'USSSDfDgg GUFUsUsfDD FUsGSDqFUss'),
    (105, 68, 'FDFsGUfUfs GUFUsUsfDD UUUfGQDgDDg'),
    (105, 103, 'D UFQDDgq FUsGSDqD'),
    (105, 6, 'UUUsf FFsDGUGUqfg SQDSfUUsgsGq'),
    (105, 41, 'SDf UUUsf QDGqf'),
    (105, 76, 'D UUUsf FFsQDGqq'),
    (105, 13, 'D FFsQDGqq SSfDFFsgg'),
    (735, 48, 'UUUsg FUUsg FFsDFs'),
    (735, 153, 'FUUss FFsUUfs GUFUsgs'),
    (735, 258, 'FFsDg UFsFFsDD FFsUFQDDgq'),
    (735, 363, 'UFsg QFDgUUfsf SQDSfUUsgsg'),
    (735, 468, 'UUUss QFDgs QGQDgsfs'),
    (735, 573, 'FFss'),
    (735, 678, 'FFsg'),
    (525, 83, 'USff FUSSfDqD QDSfUUsfSff'),
    (525, 188, 'UUq GGUqg SGqUs'),
    (525, 293, 'FDFUUSffq FGUUUqfDD GGUUfUsfsFs'),
    (525, 398, 'GSDff GQDGqff USfSSfQDDgq'),
    (525, 503, 'UUUsUq FFsGUfSDqf GGSDqFUssf'),
    (35, 20, 'f'),
    (105, 27, 'SfD UFsGUfUfs QGUUqFsUsq'),
    (105, 62, 'UFsGUfUfs QGUUqFsUsq FFsGUfUUfsf'),
    (105, 97, 'D FFsQDGqq UFsGUfUfs'),
    (105, 34, 'D Uf FFsQDGqq'),
    (105, 69, 'Uf SSDSfUUsgg SQDSfUUsffg'),
    (105, 104, 'Uf SDSfUUsg QDSfUUsff'),
)


def units(m: int) -> set[int]:
    """Close the identity under multiplication by five and seven."""
    reached = {1}
    queue = [1]
    for y in queue:
        for a in (5, 7):
            z = y * a % m
            if z not in reached:
                queue.append(z)
                reached.add(z)
    return reached


def descent(m: int, r: int, words: str) -> bool:
    """Test each affine word and prove some word survives both primes."""
    start = (2598 - r) // m + 1
    blocked = []
    for word in words.split():
        a, b = m, r
        tests = []
        for letter in word:
            mul, add, div, guard = MOVES[letter]
            if guard == 'in':
                tests.append((a, b))
            a, b = mul * a, mul * b + add
            if a % div or b % div:
                return False
            a, b = a // div, b // div
            if a <= 0 or a * start + b <= 0 or a % 2 != 1 or (b - r) % 2:
                return False
            if guard == 'out':
                tests.append((a, b))
        if a >= m or a * start + b >= m * start + r:
            return False
        blocked.append(
            tuple({-v * pow(u, -1, p) % p for u, v in tests} for p in (113, 163))
        )
    for i in range(113):
        available = [second for first, second in blocked if i not in first]
        if not available or set.intersection(*available):
            return False
    return True


def connected() -> set[int]:
    """Search from one with every intermediate odd argument at most 2^17."""
    reached = {1}
    queue = [1]
    for y in queue:
        for mul, add, div, guard in MOVES.values():
            z, rem = divmod(mul * y + add, div)
            if rem or not 1 <= z <= 2**17 or z in reached:
                continue
            if guard and gcd(y if guard == 'in' else z, 113 * 163) != 1:
                continue
            reached.add(z)
            queue.append(z)
    return reached


def main() -> int:
    """Verify the finite inputs for the unrestricted modulus construction."""
    evidence_parser('Check all odd-component certificates.').parse_args()
    checker = Checker()
    for m in (3, 11 * 13, 113 * 163):
        checker.check(
            f'units modulo {m}', units(m) == {i for i in range(m) if gcd(i, m) == 1}
        )
    covered = []
    for m, r, words in ROWS:
        checker.check(f'contraction for {r} modulo {m}', descent(m, r, words))
        covered.extend(range(r, 18375, m))
    checker.check('all periods', all(18375 % m == 0 and 0 <= r < m for m, r, _ in ROWS))
    checker.check(
        'partition', len(ROWS) == 71 and sorted(covered) == list(range(18375))
    )
    checker.check(
        'all 1299 initial odd arguments', set(range(1, 2599, 2)) <= connected()
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
