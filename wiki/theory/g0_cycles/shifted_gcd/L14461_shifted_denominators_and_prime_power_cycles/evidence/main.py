"""Check shifted denominators in L14461.

From the repository root run
uv run --no-sync python wiki/theory/g0_cycles/shifted_gcd/L14461_shifted_denominators_and_prime_power_cycles/evidence/main.py

Both modes use the standard library and the repository checker.
The proof gives coverage of the two finite lists and the tail bounds.
"""

from __future__ import annotations

from collections.abc import Iterator
from fractions import Fraction

from tools import Checker, evidence_parser


def residues(h: int, bits: int, slope: int) -> Iterator[int]:
    """Generate possible U/d at a maximum of the cumulative discrepancy."""
    modulus = 2**bits
    inverse = pow(3, -1, modulus)
    m = 2**h - 1

    def extend(j: int, s: int, constant: int, scale: int) -> Iterator[int]:
        for b in range(0, bits - s + h, h):
            if 100 * (s - j + b) > slope * (j + 1):
                break
            value = (constant - scale * ((2**b - 1) // m)) % modulus
            if s + b + 1 >= bits:
                yield value
            else:
                factor = scale * 2 ** (1 + b) * inverse % modulus
                yield from extend(j + 1, s + b + 1, value, factor)

    yield from extend(0, 0, 0, inverse)


def candidates(h: int, bits: int, slope: int) -> Iterator[tuple[int, int]]:
    """List candidate pairs (d,U) by residues or the first nonunit gap."""
    m = 2**h - 1
    if h <= 10:
        for residue in residues(h, bits, slope):
            if not residue:
                continue
            for d in range(1, 2 * m, 2):
                if d % 3:
                    yield d, d * residue % 2**bits
    else:
        first = max(h, (100 * h - 1) // slope)
        for length in range(first, bits):
            for c in range(1, 2 ** (bits - length), 2):
                d = (-3 ** (length + 1) * c) % 2**h
                for trial in (d, d + 2**h):
                    if trial < 2 * m and trial % 3:
                        yield trial, c << length


def closes(h: int, d: int, start: int) -> tuple[int, ...]:
    """Stop on the first forbidden gap or after thirty blocks."""
    m = 2**h - 1
    u = start
    word = []
    for _ in range(30):
        length = (u & -u).bit_length() - 1
        odd = u >> length
        value = m * 3 ** (length + 1) * odd - d
        if value <= 0:
            return ()
        b = (value & -value).bit_length() - 1
        if b % h:
            return ()
        u = ((value >> b) + d) // (2 * m)
        word.extend([1] * length)
        word.append(1 + b)
        if u == start:
            return tuple(word)
    return ()


def main() -> int:
    """Check the cutoffs and both lists of starts."""
    evidence_parser('Check the shifted denominator bound.').parse_args()
    checker = Checker()
    for bits, slope in [(14, 100), (32, 59)]:
        total = 0
        hits = []
        for h in range(2, bits):
            for d, u in candidates(h, bits, slope):
                total += 1
                if word := closes(h, d, u):
                    hits.append((h, d, u, word))
        expected = [(2, 5, 4, (1, 1, 3)), (3, 13, 16, (1, 1, 1, 1, 4))]
        checker.check(f'candidate count at {bits} bits', total == (8994 if bits == 14 else 247095))
        checker.check(f'first returns at {bits} bits', hits == (expected if bits == 14 else []))

    def log_bounds(u: int) -> tuple[Fraction, Fraction]:
        lower = sum(Fraction(2, (2 * i + 1) * u ** (2 * i + 1)) for i in range(24))
        return lower, lower + Fraction(2, 49 * u**47 * (u**2 - 1))

    lo, hi = log_bounds(3)
    a, b = log_bounds(5)
    lower, upper = 1 + a / hi, 1 + b / lo
    checker.check('log bracket', lo > Fraction(69, 100) and upper < Fraction(317, 200))
    checker.check('block sum', sum(upper**j for j in range(30)) < 1750000)
    p, q = 85137581, 53715833
    gap = Fraction(501, 10**11)
    checker.check('determinant', 0 < q * lower - p < q * upper - p < gap)
    checker.check('small gap', (1 - 70000000 * gap) * 83000000 > q)
    checker.check('large list', 30 + 45 * 83000000 < 2**32)
    checker.check('small list', 30 + 45 * 256 < 2**14)
    bound = Fraction(4 * 7800, 5 * 2**39)
    checker.check('prime powers', q * bound + 74000000 * gap < 1)
    checker.check('pairs', 7800 * 7799 // 2 + bound < 74000000 * Fraction(83, 200))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
