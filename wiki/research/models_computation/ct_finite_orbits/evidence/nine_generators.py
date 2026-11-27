#!/usr/bin/env python3
"""Exact author checks for the eight-row ceiling-mask interpreter.

Run from the repository root:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/nine_generators.py

This file uses only the Python standard library, takes about one second,
and exits nonzero on failure, including under Python -O. The checks
exercise source macros, conserved quantities, malformed overlapping guards,
reserve bounds, and literal canonical CTs on signed residual sectors.  They
are finite corroboration of nine_generators.md, not an independent examination
or a substitute for its universal sector and synchronization arguments.
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import pairwise, product
from math import gcd, lcm, prod

Counter = tuple[int, ...]
Bounds = tuple[tuple[int, int], ...]


REGS = ('D', 'Y', 'Z', 'W', 'Q', 'U', 'V', 'B', 'K', 'E', 'T')
INDEX = {name: i for i, name in enumerate(REGS)}
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)


def require(condition: bool, message: str) -> None:
    """Fail identically in ordinary and optimized Python."""
    if not condition:
        raise RuntimeError(message)


def vector(**values: int) -> Counter:
    """Construct a counter tuple, filling unspecified coordinates with zero."""
    return tuple(values.get(name, 0) for name in REGS)


def field(c: Counter, name: str) -> int:
    """Read a named counter."""
    return c[INDEX[name]]


def invariants(c: Counter) -> tuple[int, int, int]:
    """Return the three conserved sector coordinates."""
    return (
        field(c, 'B') + field(c, 'Y'),
        field(c, 'K') + field(c, 'Y') - field(c, 'W') - field(c, 'V'),
        field(c, 'U') + field(c, 'V'),
    )


@dataclass(frozen=True)
class Parameters:
    """Program-mask and common-denominator constants."""

    M: int
    d: int

    def __post_init__(self) -> None:
        """Check the domain used by the arithmetic table."""
        require(
            self.M >= 2 and self.M % 2 == 0 and self.d >= 1,
            'parameters must have even M>=2 and d>=1',
        )

    @property
    def h(self) -> int:
        """Return the index of the final sentinel."""
        return (self.M - 1).bit_length()

    @property
    def a(self) -> int:
        """Return the reserve required per input unit."""
        return 4 * self.h * (self.M + 1)

    @property
    def recharge(self) -> int:
        """Return the reserve gained at each growth step."""
        return self.a * (self.d + 1)

    @property
    def positions(self) -> tuple[int, ...]:
        """Decode the genuine instruction positions below the sentinel."""
        return tuple(r for r in range(self.h) if ((self.M + (1 << r) - 1) >> r) % 2)


@dataclass(frozen=True)
class Row:
    """One conjunctively guarded translation of the nonnegative lattice."""

    name: str
    lower: Bounds
    exact: Bounds
    delta: Counter

    def applies(self, c: Counter) -> bool:
        """Test the complete conjunction of lower and exact bounds."""
        return all(c[i] >= value for i, value in self.lower) and all(
            c[i] == value for i, value in self.exact
        )

    def target(self, c: Counter) -> Counter:
        """Apply the translation and reject any negative target."""
        require(self.applies(c), 'row applied outside its guard')
        out = tuple(a + b for a, b in zip(c, self.delta))
        require(min(out) >= 0, 'guard permits a negative target')
        return out


def row(
    name: str, lower: dict[str, int], exact: dict[str, int], delta: dict[str, int]
) -> Row:
    """Build a row from named coordinates, adding the common clock step."""
    delta = dict(delta, T=1)
    return Row(
        name,
        tuple((INDEX[k], v) for k, v in lower.items() if v > 0),
        tuple((INDEX[k], v) for k, v in exact.items()),
        tuple(delta.get(k, 0) for k in REGS),
    )


def rows(p: Parameters) -> tuple[Row, ...]:
    """Return the eight rows, including all reserve and debit guards."""
    m, d = p.M, p.d
    terminal = {'W': 0, 'Y': 1, 'V': 0, 'U': d - 1, 'B': m - 1, 'K': m - 1}
    return (
        row(
            'halve',
            {'Y': 2, 'E': 4},
            {'W': 0},
            {'Y': -2, 'Z': 1, 'B': 2, 'K': 2, 'E': -4},
        ),
        row(
            'scan',
            {'B': m - 1, 'K': m, 'Z': 1, 'D': 1, 'U': 1, 'E': 4},
            {},
            {'D': -1, 'W': 1, 'Q': 1, 'U': -1, 'V': 1, 'K': 2, 'E': -4},
        ),
        row(
            'wrap',
            {'B': m - 1, 'K': max(m, d - 2), 'Z': 1, 'D': 1, 'E': max(0, 5 - d)},
            {'U': 0, 'V': d - 1},
            {'D': -1, 'W': 1, 'Q': 2, 'U': d - 1, 'V': 1 - d, 'K': 2 - d, 'E': d - 5},
        ),
        row(
            'mask',
            {'W': 1, 'Z': 1, 'B': 1, 'K': 1},
            {'D': 0},
            {'Y': 1, 'Z': -1, 'B': -1, 'K': -1, 'E': 1},
        ),
        row(
            'restore',
            {'W': 1, 'Q': 1, 'K': 1},
            {'Z': 0},
            {'D': 1, 'W': -1, 'Q': -1, 'K': -1, 'E': 1},
        ),
        row(
            'grow',
            {'Z': 1, 'Q': 1, 'D': 1},
            terminal,
            {'D': 1, 'Q': -1, 'E': p.recharge},
        ),
        row('clear', {'Z': 2, 'D': 1}, dict(terminal, Q=0), {'Z': -1}),
        row(
            'restart',
            {'D': 1},
            dict(terminal, Q=0, Z=1),
            {'Y': m - 1, 'Z': -1, 'B': 1 - m, 'K': 1 - m, 'E': m - 1},
        ),
    )


def enabled(c: Counter, table: tuple[Row, ...]) -> list[Row]:
    """Find every applicable row, without imposing an artificial priority."""
    return [r for r in table if r.applies(c)]


def canonical(p: Parameters, n: int, reserve: int | None = None) -> Counter:
    """Construct the intended initial configuration for a positive input."""
    require(n >= 1, 'positive source input required')
    return vector(D=n, Y=p.M, U=p.d - 1, E=p.a * n if reserve is None else reserve)


def source_step(p: Parameters, n: int) -> int | None:
    """Independently select the first applicable decoded source fraction."""
    for r in p.positions:
        numerator = p.d + r
        if numerator * n % p.d == 0:
            return numerator * n // p.d
    return None


def one_macro(
    p: Parameters, initial: Counter
) -> tuple[int | None, Counter, int, int, dict[str, int]]:
    """Run from one canonical visit until the next restart or a dead end."""
    table = rows(p)
    c = initial
    steps = 0
    spent = 0
    counts = {r.name: 0 for r in table}
    n = field(c, 'D')
    limit = 20 * (p.M + p.h * (n + 1) + 1)
    while steps < limit:
        matches = enabled(c, table)
        require(len(matches) <= 1, 'multiple rows in a canonical trajectory')
        if not matches:
            return None, c, steps, spent, counts
        chosen = matches[0]
        spent += max(0, -chosen.delta[INDEX['E']])
        counts[chosen.name] += 1
        c = chosen.target(c)
        steps += 1
        if chosen.name == 'restart':
            return field(c, 'D'), c, steps, spent, counts
    raise RuntimeError('macro exceeded its elementary finite bound')


def parameters_for(fractions: tuple[Fraction, ...]) -> Parameters:
    """Encode an increasing list of fractions greater than one."""
    fs = tuple(Fraction(f) for f in fractions)
    require(all(f > 1 for f in fs), 'fractions must exceed one')
    require(all(a < b for a, b in pairwise(fs)), 'fractions must increase')
    d = lcm(*(f.denominator for f in fs)) if fs else 1
    positions = tuple(int(f * d) - d for f in fs)
    h = max(positions, default=0) + 2
    p = Parameters((1 << h) - sum(1 << r for r in positions), d)
    require(p.positions == positions, 'ceiling mask encodes wrong positions')
    return p


def compact_bases() -> tuple[int, ...]:
    """Construct and verify pairwise coprime sparse-guard bases."""
    modulus = prod(PRIMES)
    bases = []
    for prime in PRIMES:
        other = modulus // prime
        base = (1 - pow(other, -1, prime) * other) % modulus
        while any(gcd(base, earlier) != 1 for earlier in bases):
            base += modulus
        bases.append(base)
    for i, base in enumerate(bases):
        require(base > 1 and base % PRIMES[i] == 0, 'invalid private prime')
        for j, other in enumerate(bases):
            if i != j:
                require(
                    base % PRIMES[j] == 1 and gcd(base, other) == 1,
                    'bases fail sparse cross conditions',
                )
    return tuple(bases)


BASES = compact_bases()


def crt(pairs: list[tuple[int, int]]) -> tuple[int, int]:
    """Combine a finite collection of pairwise coprime congruences."""
    residue, modulus = 0, 1
    for target, next_modulus in pairs:
        require(gcd(modulus, next_modulus) == 1, 'noncoprime CRT moduli')
        coefficient = (target - residue) * pow(modulus, -1, next_modulus) % next_modulus
        residue += modulus * coefficient
        modulus *= next_modulus
    return residue, modulus


def sparse_progression(r: Row) -> tuple[int, int]:
    """Compile a conjunction into one canonical arithmetic progression."""
    exact = dict(r.exact)
    lower = dict(r.lower)
    pairs = []
    for i, base in enumerate(BASES):
        if i in exact:
            value = exact[i]
            require(value >= lower.get(i, 0), 'inconsistent exact/lower guard')
            power = base**value
            pairs.append((power, PRIMES[i] * power))
        elif i in lower:
            pairs.append((0, base ** lower[i]))
    return crt(pairs)


@dataclass(frozen=True)
class CT:
    """One canonical class transposition on all signed integers."""

    a: int
    m: int
    b: int
    n: int

    def __post_init__(self) -> None:
        """Validate canonical residues and disjoint support classes."""
        require(
            self.m > 0 and self.n > 0 and 0 <= self.a < self.m and 0 <= self.b < self.n,
            'noncanonical CT',
        )
        require(
            (self.a - self.b) % gcd(self.m, self.n) != 0, 'CT support classes intersect'
        )

    def apply(self, x: int) -> int:
        """Apply the actual affine involution, including fixed points."""
        if (x - self.a) % self.m == 0:
            return self.b + (x - self.a) // self.m * self.n
        if (x - self.b) % self.n == 0:
            return self.a + (x - self.b) // self.n * self.m
        return x


BRIDGE = CT(0, 2, 1, 2)


def compile_row(r: Row) -> CT:
    """Turn one guarded row into one even-to-odd canonical CT."""
    residue, modulus = sparse_progression(r)
    numerator = prod(b**v for b, v in zip(BASES, r.delta) if v > 0)
    denominator = prod(b**-v for b, v in zip(BASES, r.delta) if v < 0)
    require(
        residue % denominator == modulus % denominator == 0,
        'update denominator is not licensed by guard',
    )
    new_residue = residue // denominator * numerator
    new_modulus = modulus // denominator * numerator
    return CT(2 * residue, 2 * modulus, 2 * new_residue + 1, 2 * new_modulus)


def encode(c: Counter, residual: int = 1) -> int:
    """Encode counter exponents with a signed residual factor."""
    return residual * prod(b**value for b, value in zip(BASES, c))


def decode(value: int) -> tuple[Counter, int]:
    """Strip maximal whole-base powers from a nonzero signed integer."""
    require(value != 0, 'zero has its separate finite orbit')
    c = []
    for base in BASES:
        exponent = 0
        while value % base == 0:
            exponent += 1
            value //= base
        c.append(exponent)
    return tuple(c), value


def guard_witness(r: Row) -> Counter:
    """Choose the smallest coordinatewise witness of a row guard."""
    c = [0] * len(REGS)
    for i, value in r.lower:
        c[i] = value
    for i, value in r.exact:
        require(value >= c[i], 'inconsistent witness')
        c[i] = value
    return tuple(c)


def check_structure() -> int:
    """Check invariant, mass, clock, and synchronization identities."""
    examples = 0
    for m, d in product((2, 4, 6, 10, 14, 30), (1, 2, 3, 5, 7)):
        p = Parameters(m, d)
        table = rows(p)
        for r in table:
            witness = guard_witness(r)
            target = r.target(witness)
            require(invariants(witness) == invariants(target), 'invariant drift')
            expected = p.recharge + 1 if r.name == 'grow' else 0
            require(sum(target) - sum(witness) == expected, 'reserve identity fails')
            require(r.delta[INDEX['T']] == 1, 'clock did not increase')
            if r.name == 'grow':
                require(
                    invariants(witness) == (m, m, d - 1),
                    'grow does not enforce the intended sector',
                )
            examples += 1
    return examples


def check_disjoint_correct_sector() -> int:
    """Check correct-sector determinism on a Cartesian finite sample."""
    cases = 0
    for m, d in product((2, 4, 6), (1, 2, 3)):
        table = rows(Parameters(m, d))
        for D, Y, Z, W, Q, V in product(
            range(3), range(m + 1), range(3), range(3), range(3), range(d)
        ):
            c = vector(
                D=D,
                Y=Y,
                Z=Z,
                W=W,
                Q=Q,
                U=d - 1 - V,
                V=V,
                B=m - Y,
                K=m + W + V - Y,
                E=100,
            )
            require(len(enabled(c, table)) <= 1, 'correct-sector guard overlap')
            cases += 1
    return cases


def check_source_macros() -> int:
    """Compare every complete macro with an independent fraction selector."""
    cases = 0
    for m, d, n in product(range(2, 42, 2), range(1, 7), range(1, 13)):
        p = Parameters(m, d)
        initial = canonical(p, n)
        expected = source_step(p, n)
        actual, target, _, spent, _ = one_macro(p, initial)
        require(actual == expected, 'macro differs from first applicable fraction')
        require(spent <= p.a * n, 'reserve expenditure bound fails')
        if actual is not None:
            require(
                actual > n and field(target, 'E') >= p.a * actual,
                'restart failed its reserve/input growth invariant',
            )
            expected_start = canonical(p, actual, field(target, 'E'))
            expected_start = list(expected_start)
            expected_start[INDEX['T']] = field(target, 'T')
            require(target == tuple(expected_start), 'restart is not canonical')
        else:
            require(
                field(target, 'Y') == 1 and field(target, 'Z') == 0,
                'halt occurred before the sentinel',
            )
        cases += 1
    for fractions in (
        (),
        (Fraction(3, 2),),
        (Fraction(5, 3),),
        (Fraction(3, 2), Fraction(2)),
        (Fraction(5, 3), Fraction(2)),
    ):
        p = parameters_for(fractions)
        for n in range(1, 21):
            expected = next(
                (int(n * f) for f in fractions if (n * f).denominator == 1), None
            )
            require(source_step(p, n) == expected, 'explicit list-mask mismatch')
            cases += 1
    return cases


def check_nonhalting_prefix() -> int:
    """Follow eight doubling macros and check the replenished reserve."""
    p = parameters_for((Fraction(2),))
    c = canonical(p, 1)
    for stage in range(8):
        next_value, c, _, _, _ = one_macro(p, c)
        require(next_value == 2 ** (stage + 1), 'doubling witness drifted')
        require(field(c, 'E') >= p.a * next_value, 'doubling reserve failed')
    return field(c, 'T')


def check_correct_sector_halting() -> int:
    """Check arbitrary configurations for the uniformly halting list (3/2)."""
    p = parameters_for((Fraction(3, 2),))
    table = rows(p)
    cases = 0
    for D, Y, Z, W, Q, V in product(
        range(3), range(p.M + 1), range(3), range(3), range(3), range(p.d)
    ):
        c = vector(
            D=D,
            Y=Y,
            Z=Z,
            W=W,
            Q=Q,
            V=V,
            U=p.d - 1 - V,
            B=p.M - Y,
            K=p.M + W + V - Y,
            E=10000,
        )
        for _ in range(10000):
            candidates = enabled(c, table)
            require(len(candidates) <= 1, 'halting sample is nondeterministic')
            if not candidates:
                break
            c = candidates[0].target(c)
        else:
            raise RuntimeError('uniformly halting source sample failed to stop')
        cases += 1
    return cases


def check_wrong_sector_component() -> int:
    """Exhaust one malformed component whose initial vertex has two moves."""
    p = Parameters(6, 2)
    table = rows(p)
    initial = vector(D=1, Y=2, Z=1, U=1, B=5, K=6, E=4)
    require(
        {r.name for r in enabled(initial, table)} == {'halve', 'scan'},
        'malformed overlap fixture no longer tests overlap',
    )
    require(invariants(initial) != (p.M, p.M, p.d - 1), 'fixture is correct-sector')
    seen = {initial}
    pending = deque([initial])
    while pending:
        c = pending.popleft()
        neighbours = []
        for r in table:
            if r.applies(c):
                neighbours.append(r.target(c))
            predecessor = tuple(a - b for a, b in zip(c, r.delta))
            if min(predecessor) >= 0 and r.applies(predecessor):
                neighbours.append(predecessor)
        for target in neighbours:
            require(sum(target) == sum(initial), 'wrong-sector mass changed')
            require(invariants(target) == invariants(initial), 'sector changed')
            if target not in seen:
                seen.add(target)
                pending.append(target)
        require(len(seen) < 100000, 'small conserved component unexpectedly large')
    return len(seen)


def check_literal_compiler() -> int:
    """Check real CT edges at guard boundaries and on signed residuals."""
    cases = 0
    residuals = (1, -1, *PRIMES, *(-p for p in PRIMES), 37, -37)
    require(
        all(all(u % b != 0 for b in BASES) for u in residuals),
        'residual sample contains a whole base',
    )
    for m, d in product((2, 4, 6, 10), (1, 2, 3, 5)):
        p = Parameters(m, d)
        table = rows(p)
        generators = (*tuple(compile_row(r) for r in table), BRIDGE)
        require(len(set(generators)) == 9, 'not nine distinct literal CTs')
        for r, ct in zip(table, generators):
            witness = guard_witness(r)
            samples = {witness}
            for coordinate, value in enumerate(witness):
                for change in (-1, 1):
                    if value + change >= 0:
                        boundary = list(witness)
                        boundary[coordinate] += change
                        samples.add(tuple(boundary))
            for sample in samples:
                for residual in residuals:
                    value = encode(sample, residual)
                    require(decode(value) == (sample, residual), 'base decode mismatch')
                    result = ct.apply(2 * value)
                    if residual == 1:
                        require(
                            (result != 2 * value) == r.applies(sample),
                            'honest guard is not exactly its progression',
                        )
                    if result != 2 * value:
                        require(result % 2 == 1, 'branch edge lost parity')
                        target, label = decode((result - 1) // 2)
                        require(
                            r.applies(sample)
                            and target == r.target(sample)
                            and label == residual,
                            'literal edge violates semantics',
                        )
                        require(ct.apply(result) == 2 * value, 'CT failed involution')
                        require(BRIDGE.apply(result) == result - 1, 'bridge failed')
                    cases += 1
            for zero in (0, 1):
                require(ct.apply(zero) in (0, 1), 'zero payload escaped its pair')
    return cases


def main() -> None:
    """Run every finite check and print its explicit coverage."""
    results = {
        'row invariant and mass witnesses': check_structure(),
        'correct-sector disjointness cases': check_disjoint_correct_sector(),
        'source/list macro cases': check_source_macros(),
        'nonhalting doubling-prefix microsteps': check_nonhalting_prefix(),
        'arbitrary correct-sector halting cases': check_correct_sector_halting(),
        'malformed overlapping weak-component vertices': check_wrong_sector_component(),
        'literal signed-residual compiler cases': check_literal_compiler(),
    }
    for name, count in results.items():
        print(f'PASS {name}: {count}')
    print('BASES', BASES)
    print('PASS candidate nine: eight individual branch CTs plus one bridge')


if __name__ == '__main__':
    main()
