"""Finite author checks for the two-prime source and floor-mask argument.

The exact source fixtures satisfy the stated sufficient inequalities. Their
program positions have up to 56 decimal digits, so masks are stored as runs
of binary ones; no exponentially large integer mask is materialized.
These checks supplement, rather than prove, the universal arguments.
All checks remain active under optimized Python. No prior checker is imported.
"""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
from math import ceil, gcd, isqrt


def require(condition: bool, message: object) -> None:
    """Fail under ordinary and optimized Python alike."""
    if not condition:
        raise RuntimeError(message)


@dataclass(frozen=True)
class Bits:
    """A finite nonnegative integer, stored by inclusive intervals of one bits."""

    runs: tuple[tuple[int, int], ...] = ()

    @classmethod
    def intervals(cls, runs: list[tuple[int, int]]) -> Bits:
        """Normalize an interval union without materializing individual bits."""
        out: list[tuple[int, int]] = []
        for lo, hi in sorted(runs):
            require(0 <= lo <= hi, ('invalid bit interval', lo, hi))
            if out and lo <= out[-1][1] + 1:
                out[-1] = (out[-1][0], max(out[-1][1], hi))
            else:
                out.append((lo, hi))
        return cls(tuple(out))

    @classmethod
    def positions(cls, positions: tuple[int, ...] | list[int]) -> Bits:
        """Construct a sparse mask."""
        return cls.intervals([(r, r) for r in positions])

    @classmethod
    def integer(cls, value: int) -> Bits:
        """Construct a small integer fixture."""
        require(value >= 0, value)
        return cls.positions([r for r in range(value.bit_length()) if value >> r & 1])

    def contains(self, position: int) -> bool:
        """Read one bit."""
        return any(lo <= position <= hi for lo, hi in self.runs)

    def shift(self, amount: int) -> Bits:
        """Take an exact right shift."""
        require(amount >= 0, amount)
        return Bits.intervals(
            [(max(0, lo - amount), hi - amount) for lo, hi in self.runs if hi >= amount]
        )

    def remove(self, position: int) -> Bits:
        """Clear an existing one bit."""
        require(self.contains(position), ('missing one bit', self, position))
        out = []
        for lo, hi in self.runs:
            if not lo <= position <= hi:
                out.append((lo, hi))
            else:
                if lo < position:
                    out.append((lo, position - 1))
                if position < hi:
                    out.append((position + 1, hi))
        return Bits.intervals(out)

    def add_power(self, position: int) -> Bits:
        """Add 2**position, including carries through arbitrarily long runs."""
        require(position >= 0, position)
        for lo, hi in self.runs:
            if lo <= position <= hi:
                out = [(a, b) for a, b in self.runs if (a, b) != (lo, hi)]
                if lo < position:
                    out.append((lo, position - 1))
                out.append((hi + 1, hi + 1))
                return Bits.intervals(out)
        return Bits.intervals([*self.runs, (position, position)])

    def subtract_power(self, position: int) -> Bits | None:
        """Subtract 2**position, or return None when the result is negative."""
        if self.contains(position):
            return self.remove(position)
        for lo, _ in self.runs:
            if lo > position:
                out = self.remove(lo)
                return Bits.intervals([*out.runs, (position, lo - 1)])
        return None

    def add_mask(self, positions: tuple[int, ...]) -> Bits:
        """Add a mask given by its finitely many set positions."""
        out = self
        for position in positions:
            out = out.add_power(position)
        return out

    def disjoint(self, other: Bits) -> bool:
        """Test whether a sum is free of carries."""
        return all(b < c or d < a for a, b in self.runs for c, d in other.runs)

    def least_multiple(self, modulus: int) -> int | None:
        """Find the least set position divisible by a positive modulus."""
        require(modulus >= 1, modulus)
        for lo, hi in self.runs:
            candidate = ((lo + modulus - 1) // modulus) * modulus
            if candidate <= hi:
                return candidate
        return None


def prime(value: int) -> bool:
    """Trial division suffices for the two explicit small phase-prime pairs."""
    return value >= 2 and all(value % k for k in range(2, isqrt(value) + 1))


def valuation(value: int, p: int) -> int:
    """Read a prime valuation of a positive integer."""
    require(value > 0, value)
    count = 0
    while value % p == 0:
        value //= p
        count += 1
    return count


@dataclass(frozen=True)
class Source:
    """One fully explicit two-rule source fixture."""

    D: int
    n: int
    g: Fraction
    rho: Fraction
    eta: Fraction
    B: Fraction
    p: int
    q: int

    @property
    def d(self) -> int:
        """Return the common denominator."""
        return self.D * self.p ** (self.n - 1) * self.q

    @property
    def numerators(self) -> tuple[int, int]:
        """Return the copy and root common numerators."""
        root_unit = self.D * self.g
        require(root_unit.denominator == 1, 'integral root unit')
        return self.D * self.p**self.n, int(root_unit) * self.q**self.n

    @property
    def positions(self) -> tuple[int, int]:
        """Return the two genuine instruction positions."""
        return tuple(m - self.d for m in self.numerators)

    @property
    def fractions(self) -> tuple[Fraction, Fraction]:
        """Return the ordered source fractions."""
        return tuple(Fraction(m, self.d) for m in self.numerators)

    def parameters(self) -> tuple[int, Fraction, int]:
        """Check the complete finite sufficient inequalities for this fixture."""
        require(prime(self.p) and prime(self.q) and self.p > self.q, 'phase primes')
        require(
            gcd(self.rho.numerator * self.rho.denominator, self.D) == 1, 'rho units'
        )
        require(self.rho.denominator > 1, 'noninteger target ratio')
        require(self.rho - self.eta > 1, 'positive lower source bound')
        b = self.rho + 5 * self.eta
        require(b < 1 + Fraction(1, 4 * self.D), 'source upper interval')
        require(b - 1 < 2 * (self.rho - self.eta - 1), 'narrow source interval')
        theta = Fraction(self.p, self.q)
        require(self.rho - self.eta < theta < self.rho + self.eta, 'copy interval')
        root = self.fractions[1]
        require(self.rho + self.eta < root < self.rho + 4 * self.eta, 'root interval')
        require(theta < root, 'priority order')
        require(self.rho + self.eta < self.B, 'scale ratio bound')
        U = ceil(2 * self.D * self.B**self.n) + 1
        require(self.D * self.g < U, 'root unit bound')
        pairs = [
            (u, j)
            for u in range(1, U + 1)
            for j in range(1 - self.n, 2)
            if (u, j) != (self.D, 0)
        ]
        delta = min(abs(Fraction(u, self.D) * self.rho**j - 1) for u, j in pairs)
        require(delta > 0, 'nonresonance')
        require(
            all(
                abs(Fraction(u, self.D) * (theta**j - self.rho**j)) < delta / 2
                for u, j in pairs
            ),
            'uniform phase-ratio error',
        )
        epsilon = delta / 2
        J = ceil((b - 1) / epsilon) + 3
        require(self.q > 2 * self.D * self.B**self.n, 'phase-degree bound')
        require(min(self.p, self.q) > J * max(U, self.D), 'coefficient bound')
        require(epsilon * self.d >= 2, 'positive shift bound')
        L, H = self.positions
        require(0 < L < H and H + 1 < 2 * L, 'high program bits')
        require(Fraction(H + 1, self.d) < b - 1, 'all malformed candidates bounded')
        require(self.q ** (self.n + 1) > 2 * self.d, 'explicit token bound')
        return U, epsilon, J

    def constant_degree_positions(self) -> tuple[int, ...]:
        """Enumerate every phase-preserving candidate in the bounded mask range."""
        U, epsilon, _ = self.parameters()
        H = self.positions[-1]
        positions = []
        for exponent in range(self.n + 1):
            for u in range(1, U + 1):
                m = u * self.p**exponent * self.q ** (self.n - exponent)
                if self.d < m <= self.d + H + 1:
                    r = m - self.d
                    require(exponent != self.n - 1, 'neutral phase candidate')
                    require(r >= epsilon * self.d, 'uniform positive offset gap')
                    if r < self.positions[0]:
                        require(exponent < self.n - 1, 'low candidate consumes p')
                    positions.append(r)
        require(set(self.positions) <= set(positions), 'genuine positions present')
        return tuple(sorted(positions))


HALTING = Source(
    2,
    15,
    Fraction(9, 2),
    Fraction(21, 19),
    Fraction(11, 10000),
    Fraction(111, 100),
    5711,
    5167,
)
IMMORTAL = Source(
    1,
    7,
    Fraction(2),
    Fraction(32, 29),
    Fraction(1, 500),
    Fraction(111, 100),
    5519,
    5003,
)


def first_fraction(
    value: int, fractions: tuple[Fraction, ...]
) -> tuple[int, int] | None:
    """Direct ordered FRACTRAN semantics."""
    for i, fraction in enumerate(fractions):
        numerator = value * fraction.numerator
        if numerator % fraction.denominator == 0:
            return i, numerator // fraction.denominator
    return None


def mask_step(mask: Bits, value: int, source: Source) -> tuple[Bits, int, int] | None:
    """Exact first-applicable bit and dirty reset, using interval arithmetic."""
    r = mask.least_multiple(source.d // gcd(value, source.d))
    if r is None:
        return None
    require(r >= 1, 'zero-offset instruction')
    shifted = mask.shift(r)
    require(shifted.contains(0), 'accepted low bit')
    out = shifted.remove(0).add_mask(source.positions)
    require(not out.contains(0), 'restart mask is even')
    numerator = value * (source.d + r)
    require(numerator % source.d == 0, 'integral selected fraction')
    return out, numerator // source.d, r


def interval_checks(rng: random.Random) -> int:
    """Compare the independent interval operations with ordinary integers."""
    count = 0
    for _ in range(1200):
        value = rng.randrange(1 << 18)
        bits = Bits.integer(value)
        k = rng.randrange(20)
        require(bits.shift(k) == Bits.integer(value >> k), 'shift oracle')
        require(bits.add_power(k) == Bits.integer(value + (1 << k)), 'carry oracle')
        expected = Bits.integer(value - (1 << k)) if value >= 1 << k else None
        require(bits.subtract_power(k) == expected, 'borrow oracle')
        modulus = rng.randrange(1, 20)
        positions = [j for j in range(18) if value >> j & 1 and j % modulus == 0]
        require(
            bits.least_multiple(modulus) == (positions[0] if positions else None),
            'bit search',
        )
        count += 1
    return count


def source_checks(rng: random.Random) -> int:
    """Check arbitrary phase prefixes and the exact number of halting roots."""
    source = HALTING
    for _ in range(180):
        alpha = rng.randrange(source.n + 5)
        beta = rng.randrange(source.n + 5)
        data = rng.randrange(1, 65)
        value = source.p**alpha * source.q**beta * data
        roots = copies = 0
        while True:
            result = first_fraction(value, source.fractions)
            if result is None:
                break
            index, value = result
            roots += index == 1
            copies += index == 0
            require(roots + copies < 300, 'finite source prefix limit')
        expected_roots = valuation(data, 2) if alpha + beta >= source.n - 1 else 0
        require(roots == expected_roots, ('root count', alpha, beta, data, roots))
        require(copies == beta + roots * (source.n - 1), 'copy count')
        require(valuation(value, source.q) == 0, 'phase prefix completed')
    return 180


def proper_mask_checks() -> int:
    """Compare complete dirty-mask runs and prefixes with direct source semantics."""
    total = 0
    for source, data, limit in ((HALTING, 16, 100), (IMMORTAL, 1, 140)):
        mask = Bits.positions(source.positions)
        value = source.p ** (source.n - 1) * data
        for _ in range(limit):
            expected = first_fraction(value, source.fractions)
            actual = mask_step(mask, value, source)
            if expected is None:
                require(actual is None, 'source halt must be reproduced')
                break
            require(actual is not None, 'proper mask blocked')
            mask, out, r = actual
            index, wanted = expected
            require(
                r == source.positions[index] and out == wanted,
                'proper priority or value',
            )
            require(
                valuation(out, source.p) + valuation(out, source.q) == source.n - 1,
                'proper phase total',
            )
            value = out
            total += 1
        else:
            require(source is IMMORTAL, 'halting fixture did not halt')
    return total


def shadow_checks(rng: random.Random) -> tuple[int, int, int]:
    """Adversarially prefer nongenuine phase-preserving bits in arbitrary masks."""
    source = HALTING
    allowed = source.constant_degree_positions()
    _, _, J = source.parameters()
    M = Bits.positions(source.positions)
    H = source.positions[-1]
    decompositions = 0
    for length in (2, 3):
        for offsets in product(allowed, repeat=length):
            require(
                sum(offsets) not in source.positions, 'short additive decomposition'
            )
            decompositions += 1
    runs = steps = 0
    for _ in range(100):
        intervals = []
        for _ in range(rng.randrange(1, 6)):
            lo = rng.randrange(1, 3 * H + 2)
            hi = lo + rng.randrange(3 * H + 2)
            intervals.append((lo, hi))
        A = Bits.intervals(intervals)
        S = Bits()
        copies: list[Bits] = []
        synchronized = False
        bad_tail = 0
        bound = ceil(Fraction(6 * H + 2, allowed[0])) + J + 12
        for _ in range(bound):
            candidates = [r for r in allowed if A.contains(r)]
            if not candidates:
                break
            wrong = [r for r in candidates if r not in source.positions]
            r = rng.choice(wrong if wrong else candidates)
            genuine = r in source.positions
            if synchronized:
                require(genuine, 'synchronization must persist')
            error_small = A in (S.subtract_power(0), S.subtract_power(1))
            if error_small:
                if genuine:
                    synchronized = True
                    bad_tail = 0
                else:
                    bad_tail += 1
                    require(bad_tail <= J, 'nongenuine tail too long')
            shifted = A.shift(r)
            require(shifted.contains(0), 'accepted shadow-test bit')
            A = shifted.remove(0).add_mask(source.positions)
            copies = [M] + [c.shift(r) for c in copies if c.shift(r).runs]
            union = Bits()
            for c in copies:
                require(union.disjoint(c), 'shadow copies collide')
                union = Bits.intervals([*union.runs, *c.runs])
            S = S.shift(r).add_mask(source.positions)
            require(union == S, 'shadow recurrence')
            require(len(copies) <= J, 'too many surviving copies')
            for candidate in allowed:
                require(
                    S.contains(candidate) == M.contains(candidate),
                    'candidate shadow bit',
                )
            steps += 1
        else:
            require(synchronized, 'no synchronization within the proved finite bound')
        runs += 1
    return runs, steps, decompositions


def run_checks() -> dict[str, object]:
    """Run the finite checks and return a compact report."""
    rng = random.Random(2741805)
    parameters = []
    for source in (HALTING, IMMORTAL):
        U, epsilon, J = source.parameters()
        allowed = source.constant_degree_positions()
        parameters.append(
            {
                'D': source.D,
                'n': source.n,
                'p': source.p,
                'q': source.q,
                'U': U,
                'epsilon': str(epsilon),
                'J': J,
                'candidate_count': len(allowed),
                'largest_position_decimal_digits': len(str(source.positions[-1])),
            }
        )
    intervals = interval_checks(rng)
    prefixes = source_checks(rng)
    proper = proper_mask_checks()
    runs, steps, decompositions = shadow_checks(rng)
    return {
        'source_parameters': parameters,
        'interval_integer_comparisons': intervals,
        'arbitrary_phase_prefixes': prefixes,
        'proper_dirty_mask_restarts': proper,
        'shadow_runs': runs,
        'shadow_accepted_steps': steps,
        'short_decomposition_checks': decompositions,
    }


def main() -> None:
    """Print finite-check coverage."""
    print(json.dumps(run_checks(), sort_keys=True))


if __name__ == '__main__':
    main()
