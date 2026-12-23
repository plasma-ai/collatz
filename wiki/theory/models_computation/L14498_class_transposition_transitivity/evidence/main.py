"""Check the two register implementations of L14498.

Run from the repository root with
uv run --no-sync python wiki/theory/models_computation/L14498_class_transposition_transitivity/evidence/main.py

Both modes check all unit groups, guards and 67 even domains. Full mode
also checks the affine identities at four independent transfer settings
and compares the varying targets. All arithmetic is exact. The argument
from local rules to uniform termination is in the proof.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

from tools import Checker, evidence_parser

# Each source argument is h times a number congruent to one modulo m.
# Order of the registers: E, phase, A, B, U, Q.
PRIMES = (2, 23, 19, 7, 13, 17)
GUARDS = (
    (2 * 23 * 19, 13),
    (2 * 23 * 19 * 13, 1),
    (2 * 23 * 13, 19),
    (2 * 23 * 17, 19 * 13),
    (2 * 23, 19 * 17),
    (2 * 7, 23),
    (2, 23 * 7),
)


def units(m: int) -> bool:
    """Compute the image of nonnegative powers by closure."""
    reached = {1}
    pending = [1]
    while pending:
        x = pending.pop()
        for a in (3, 5):
            y = a * x % m
            if y not in reached:
                reached.add(y)
                pending.append(y)
    return reached == {x for x in range(m) if gcd(x, m) == 1}


def guards() -> bool:
    """Compare all projected domains with the intended register tests."""
    for corner in product((0, 1), repeat=5):
        phase, a, b, u, q = corner
        x = prod(p**v for p, v in zip(PRIMES, (1, *corner)))
        rows = {
            i for i, (h, m) in enumerate(GUARDS, 1) if x % h == 0 and gcd(x, m) == 1
        }
        if not phase:
            expected = {6} if b else {7}
        elif a:
            expected = {2} if u else {1}
        elif not u and q:
            expected = {4}
        else:
            expected = ({3} if u else set()) | ({5} if not q else set())
        if rows != expected:
            return False
    return True


def swaps(t: int, d: int, j: int, k: int) -> list[tuple[int, int, int, int]]:
    """Construct both canonical progressions from each register change."""
    r = (t**j - 1) // (t - 1)
    gain = k * (r + 1) + d * t**j
    changes = (
        (-1, 0, -1, t, d - 1, 1),
        (-1, 0, -1, t, -1, 0),
        (-1, -1, 0, 0, 0, 0),
        (gain, 0, 0, k, 0, -1),
        (-1, -1, 0, 0, 0, 0),
        (0, 0, 1, -1, 0, 0),
        (0, 1, 0, 0, 0, 0),
    )
    rows = [(0, 2, 1, 2), (0, 2, 5, 6), (0, 2, 9, 10), (0, 4, 5, 8)]
    for (h, m), change in zip(GUARDS, changes, strict=True):
        y = h * prod(Fraction(p) ** v for p, v in zip(PRIMES, change, strict=True))
        if y.denominator != 1:
            raise ValueError('nonintegral target')
        rows.append((2 * h - 2, 2 * h * m, 2 * int(y) - 1, 2 * int(y) * m))
    return rows


def canonical(rows: list[tuple[int, int, int, int]]) -> bool:
    """Check distinct even-to-odd swaps with canonical representatives."""
    return len(set(rows)) == len(rows) and all(
        0 <= a < m and 0 <= b < n and a % 2 == m % 2 == n % 2 == 0 and b % 2 == 1
        for a, m, b, n in rows
    )


def smooth(h: int, c: int, w: int) -> tuple[list[tuple[int, int, int, int]], bool]:
    """Compile the two-prime rows and compare the induced affine maps."""
    # The division table stores (destination, new remainder) at each residue.
    division = {
        1: [(6, 0)] + [(0, 0)] * 4,
        2: [(8, 0)] + [(9, r) for r in range(1, 11)],
        3: [(10, 0), (11, c)],
        4: [(13, w) if r == 3 else (12, r) for r in range(6)],
        5: [(14, 0)] + [(10, r) for r in range(1, 7)],
    }
    # Each transfer stores (destination, increment per ternary factor).
    transfer = {
        6: (2, 1),
        8: (3, h),
        9: (4, 11),
        10: (1, 7),
        11: (1, 2 * c),
        12: (5, 6),
        13: (4, 2 * w),
        14: (5, 11),
    }
    rows = [(0, 64, 1, 32), (32, 64, 1, 32), (14, 16, 1, 32)]

    def add(q: int, a: int, m: int, dest: int, b: int, n: int) -> None:
        """Lift a+mt to b+nt on the positive register argument."""
        rows.append(
            (32 * (a - 1) + 2 * q, 32 * m, 32 * (b - 1) + 2 * dest + 1, 32 * n)
        )

    correct = True
    for q, exits in division.items():
        p = len(exits)
        add(q, 2**p, 2**p, q, 3, 3)
        for r, (dest, new) in enumerate(exits):
            add(q, 2**r, 2 ** (r + 1), dest, 2**new, 2 ** (new + 1))
            if q == 1 and r:
                correct &= dest == new == 0
                continue
            # At input exponent p*z+r the output must be ell*z+new.
            next_state, ell = transfer[dest]
            target, num, den = {
                1: (2, 1, 5),
                2: (3, h, 11) if r == 0 else (4, 1, 1),
                3: (1, 7, 2) if r == 0 else (1, c, 1),
                4: (4, w, 3) if r == 3 else (5, 1, 1),
                5: (5, 11, 7) if r == 0 else (1, 1, 1),
            }[q]
            correct &= next_state == target
            correct &= (ell * den, new * den) == (p * num, r * num)
    for q, (dest, ell) in transfer.items():
        add(q, 3, 3, q, 2**ell, 2**ell)
        period = 6 if q in (6, 14) else 3
        for r in range(1, period):
            if r % 3:
                out = 0 if period == 6 and r % 2 else dest
                add(q, r, period, out, r, period)
    return rows, correct


def partition(rows: list[tuple[int, int, int, int]]) -> bool:
    """Use the CRT and density to test the entire even domain."""
    domains = [(a, m) for a, m, _, _ in rows]
    return (
        len(rows) == 67
        and sum(Fraction(1, m) for _, m in domains) == Fraction(1, 2)
        and all((a - b) % gcd(m, n) for (a, m), (b, n) in combinations(domains, 2))
    )


def two_prime(rows: list[tuple[int, int, int, int]]) -> bool:
    """Test both moduli and distinguish every row from every bridge piece."""
    for a, m, b, n in rows:
        if m == n and b == a + 1:
            return False
        for modulus in (m, n):
            if modulus <= 0:
                return False
            for p in (2, 3):
                while modulus % p == 0:
                    modulus //= p
            if modulus != 1:
                return False
    return True


def zero_steps(rows: list[tuple[int, int, int, int]]) -> list[int]:
    """Trace the zero-exponent representatives with cofactor one."""
    steps = []
    for q in range(1, 16):
        x = 2 * q
        for length in range(1, 7):
            (x,) = (
                b - 1 + n * ((x - a) // m)
                for a, m, b, n in rows
                if (x - a) % m == 0
            )
            if x % 32 == 0:
                steps.append(length)
                break
    return steps


def main() -> int:
    """Run the finite arithmetic checks."""
    args = evidence_parser('Check the transitivity tables.').parse_args()
    checker = Checker()
    for m in (7, 13, 17, 19, 23, 161, 247, 323):
        checker.check(f'units modulo {m}', units(m))
    checker.check('32 register patterns', guards())
    base = swaps(2, 3, 1, 1)
    checker.check('eleven swaps', len(base) == 11 and canonical(base))
    checker.check(
        'same slope on the overlapping rows',
        all(base[i][1] == 46 * base[i][3] for i in (6, 8)),
    )
    rows, correct = smooth(7, 84, 35)
    checker.check('division and transfer identities', correct)
    checker.check('67 source domains partition the evens', partition(rows))
    checker.check('canonical swaps including bridge', canonical([(0, 2, 1, 2), *rows]))
    checker.check('two primes and no bridge pieces', two_prime(rows))
    checker.check(
        'zero sector depths',
        zero_steps(rows) == [2, 6, 4, 4, 2, 1, 1, 5, 5, 3, 3, 3, 5, 1, 1],
    )
    if not args.quick:
        shifted = swaps(2, 3, 1, 2)
        checker.check(
            'one moving target with successive factor 28',
            canonical(shifted)
            and len(set(shifted) & set(base)) == 10
            and shifted[7]
            == (*base[7][:2], 28 * (base[7][2] + 1) - 1, 28 * base[7][3]),
        )
        for setting in ((49, 84, 35), (7, 336, 35), (7, 84, 70)):
            other, correct = smooth(*setting)
            checker.check(f'affine identities at {setting}', correct)
            checker.check(
                f'same even domains at {setting}',
                canonical(other)
                and two_prime(other)
                and [x[:2] for x in rows] == [x[:2] for x in other],
            )
            if setting[2] != 35:
                checker.check(
                    'two moving targets in transfer and remainder rows',
                    {x[:2] for x in set(rows) - set(other)} == {(232, 512), (90, 96)},
                )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
