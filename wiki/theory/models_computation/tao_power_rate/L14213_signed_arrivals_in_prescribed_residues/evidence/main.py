"""Test finite lifts from an ordinary target to a signed predecessor.

From the repository root run
uv run --no-sync python wiki/theory/models_computation/tao_power_rate/L14213_signed_arrivals_in_prescribed_residues/evidence/main.py
Allow a few seconds with integer arithmetic in the repository environment.
Use --quick for offsets -5,5 and targets 1,5. Full mode uses six offsets
and six targets. Both try every ten-bit word passing the multiplier test
at all four selected predecessors. No data files are needed. This checks
the finite identities, not any asymptotic estimate.
"""

from __future__ import annotations

from itertools import product
from math import gcd

from tools import Checker, evidence_parser


K = 2**16
LENGTH = 10
TRITS = 3**4


def multiplier_test(bits: tuple[int, ...]) -> bool:
    """Raise the reverse multiplier test to the power 128."""
    k = 0
    for i, bit in enumerate(bits, 1):
        k += bit
        if 2 ** (127 * i) <= 3 ** (128 * k):
            return False
    return True


def inverse(y: int, c: int, bits: tuple[int, ...]) -> list[int] | None:
    """Read one inverse word, rejecting a nonintegral step."""
    path = [y]
    for bit in bits:
        y, rem = divmod(2 * y - c * bit, 3**bit)
        if rem:
            return None
        path.append(y)
    return path


def clocks(x: int, c: int, z: int, length: int) -> tuple[int, int] | None:
    """Compute the first arrival from above by forward iteration."""
    count = 0
    for _ in range(length):
        if x <= z:
            return None
        if x % 2:
            x = (3 * x + c) // 2
            count += 1
        else:
            x //= 2
    return (length, count) if x == z else None


def check_classes(c: int, z: int, g: int, k: int, shift: int, x: int, s: int) -> bool:
    """Compare the compatible classes with the complete affine image."""
    for modulus in (1, 7, 25, 35):
        common = gcd(c, modulus)
        reduced = modulus // common
        inv = pow(c // common, -1, reduced)
        expected = {
            r: (r - shift) // common * inv % reduced
            for r in range(modulus)
            if (3 ** (k + 1) * r - 2 ** (LENGTH + g) * z) % common == 0
        }
        image = {(c * u + shift) % modulus: u for u in range(reduced)}
        if expected != image or expected.get(x % modulus) != s % reduced:
            return False
    return True


def check_lifts(checker: Checker, quick: bool) -> None:
    """Test every allowed word at every selected last predecessor."""
    offsets = (-5, 5) if quick else (1, -1, 5, -5, 10**30 + 1, -(10**30 + 1))
    targets = (1, 5) if quick else (1, 5, 7, 11, 13, 17)
    words = [b for b in product((0, 1), repeat=LENGTH) if multiplier_test(b)]
    checker.check('Ten-bit multiplier words', len(words) == 338)
    attempts = 0
    lifts = 0
    witness = None
    for c, z in product(offsets, targets):
        size = z + abs(c)
        first = (((3 * K + 1) * size - 1) // z).bit_length()
        parents = []
        for g in range(first, first + 12):
            a, rem = divmod(2**g * z - c, 3)
            if not rem and gcd(a, 6) == 1:
                parents.append((g, a))
        if len(parents) != 4:
            checker.check(f'Parent selection at {(c, z)}', False, str(parents))
            return

        seen = set()
        for g, a in parents:
            if not K * size <= a <= 2**32 * size or clocks(a, c, z, g) != (g, 1):
                checker.check(f'Final gap at {(c, z, g)}', False)
                return
            modulus = 3**LENGTH * TRITS
            w = K + (a * pow(c, -1, modulus) - K) % modulus
            if w % 2 == 0:
                w += modulus
            for bits in words:
                attempts += 1
                ordinary = inverse(w, 1, bits)
                signed = inverse(a, c, bits)
                if (ordinary is None) != (signed is None):
                    checker.check(f'Integrality at {(c, z, g, bits)}', False)
                    return
                if ordinary is None or signed is None:
                    continue
                k = 0
                for i, bit in enumerate(bits, 1):
                    k += bit
                    x, s = signed[i], ordinary[i]
                    if not (
                        x % 2 == s % 2 == bit
                        and x > a
                        and s**128 > 2**i * w**128
                        and (x - c * s) * 3**k == 2**i * (a - c * w)
                        and (x - c * s) % (2**i * TRITS) == 0
                    ):
                        checker.check(f'Lift at {(c, z, g, bits, i)}', False)
                        return
                x, s = signed[-1], ordinary[-1]
                shift = 2**LENGTH * (a - c * w) // 3**k
                if not (
                    8 * a * s < 9 * x * w
                    and 11 * x * w < 12 * a * s
                    and 8 * a * 2**LENGTH < 9 * x * 3**k
                    and 11 * x * 3**k < 12 * a * 2**LENGTH
                    and clocks(x, c, z, LENGTH + g) == (LENGTH + g, k + 1)
                    and x not in seen
                    and check_classes(c, z, g, k, shift, x, s)
                ):
                    checker.check(f'Shell, clocks or classes at {(c, z, g, bits)}', False)
                    return
                seen.add(x)
                lifts += 1
                if (c, z, g, bits) == (-5, 5, 19, (0, 0, 1) + (0,) * 7):
                    witness = a, x, k

    checker.check(
        'Four parents per target and offset', attempts == 338 * (16 if quick else 144)
    )
    checker.check(
        f'Integral lifts among {attempts} words: {lifts}', lifts == (287 if quick else 2629)
    )
    checker.check(
        'Shared factor five with a negative offset', witness == (873815, 298262400, 1)
    )


def main() -> int:
    """Run the finite lift tests and a control for the two height conditions."""
    args = evidence_parser('Check signed first arrivals.').parse_args()
    checker = Checker()
    checker.check(
        'A multiplier word can fail the actual height test',
        multiplier_test((0, 1)) and inverse(1, 1, (0, 1)) == [1, 2, 1],
    )
    check_lifts(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
