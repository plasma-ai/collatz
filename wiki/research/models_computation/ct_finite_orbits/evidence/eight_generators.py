"""Standalone author checks of the seven-row positive-floor interpreter.

Run with ordinary or optimized Python. Only the standard library is used.
The new arithmetic table, macro selector, and literal CT compiler are checked
here. The source and mask arguments have separate finite evidence in eight_source.py.
Run from the repository root with ordinary or optimized Python:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/eight_generators.py
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from itertools import product
from math import gcd, prod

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


def enabled(c: Counter, table: tuple[Row, ...]) -> list[Row]:
    """Find every applicable row, without imposing an artificial priority."""
    return [r for r in table if r.applies(c)]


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


BASES = compact_bases()
BRIDGE = CT(0, 2, 1, 2)


@dataclass(frozen=True)
class Parameters:
    """Positive-floor program mask and common denominator."""

    M: int
    d: int

    def __post_init__(self) -> None:
        """Enforce the parameter range used by the table."""
        require(self.M >= 2 and self.M % 2 == 0 and self.d >= 1, 'parameters')

    @property
    def a(self) -> int:
        """Return the reserve required per input unit."""
        return 4 * (self.M.bit_length() + 1) * (self.M + 2)

    @property
    def recharge(self) -> int:
        """Return the reserve gained by one accepted quotient unit."""
        return self.a * (self.d + 1)


def invariants(c: Counter) -> tuple[int, int, int]:
    """Return the three invariant sector coordinates."""
    return (
        field(c, 'B') + field(c, 'Y'),
        field(c, 'K') - field(c, 'Y') - field(c, 'W') - field(c, 'V'),
        field(c, 'U') + field(c, 'V'),
    )


def rows(p: Parameters) -> tuple[Row, ...]:
    """Return the seven conjunctively guarded translations."""
    m, d = p.M, p.d
    endpoint = {'W': 0, 'Y': 0, 'V': 0, 'U': d - 1, 'B': m + 1, 'K': m}
    return (
        row('halve', {'Y': 2, 'K': 2}, {'W': 0}, {'Y': -2, 'Z': 1, 'B': 2, 'K': -2}),
        row(
            'scan',
            {'B': m, 'K': m + 1, 'Z': 1, 'D': 1, 'U': 1, 'E': 4},
            {},
            {'D': -1, 'W': 1, 'Q': 1, 'U': -1, 'V': 1, 'K': 2, 'E': -4},
        ),
        row(
            'wrap',
            {'B': m, 'K': max(m + 1, d - 2), 'Z': 1, 'D': 1, 'E': max(0, 5 - d)},
            {'U': 0, 'V': d - 1},
            {'D': -1, 'W': 1, 'Q': 2, 'U': d - 1, 'V': 1 - d, 'K': 2 - d, 'E': d - 5},
        ),
        row(
            'mask',
            {'W': 1, 'Z': 1, 'B': 1, 'E': 1},
            {'D': 0},
            {'Y': 1, 'Z': -1, 'B': -1, 'K': 1, 'E': -1},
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
            endpoint,
            {'D': 1, 'Q': -1, 'E': p.recharge},
        ),
        row(
            'restart',
            {'Z': 1, 'D': 1, 'E': m + 1},
            dict(endpoint, Q=0),
            {'Y': m + 1, 'Z': -1, 'B': -m - 1, 'K': m + 1, 'E': -m - 1},
        ),
    )


def canonical(p: Parameters, mask: int, n: int, reserve: int | None = None) -> Counter:
    """Encode a dirty canonical macro input."""
    require(mask >= p.M and mask % 2 == 0 and n >= 1, 'canonical arguments')
    return vector(
        D=n,
        Y=p.M + 1,
        Z=(mask - p.M) // 2,
        U=p.d - 1,
        K=2 * p.M + 1,
        E=p.a * n if reserve is None else reserve,
    )


def source_step(p: Parameters, mask: int, n: int) -> tuple[int, int, int] | None:
    """Select the first applicable set-bit fraction independently of the table."""
    for r in range(mask.bit_length()):
        if mask >> r & 1 and (p.d + r) * n % p.d == 0:
            return p.M + (mask >> r) - 1, (p.d + r) * n // p.d, r
    return None


def one_macro(
    p: Parameters, initial: Counter
) -> tuple[tuple[int, int] | None, Counter, int, int]:
    """Execute a complete macro or stop at its actual counter dead end."""
    c = initial
    table = rows(p)
    spent = 0
    for step in range(100 * (p.M + field(c, 'D') * (p.M.bit_length() + 2) + 1)):
        choices = enabled(c, table)
        require(len(choices) <= 1, 'correct-sector overlap')
        if not choices:
            return None, c, spent, step
        chosen = choices[0]
        spent += max(0, -chosen.delta[INDEX['E']])
        c = chosen.target(c)
        if chosen.name == 'restart':
            return (p.M + 2 * field(c, 'Z'), field(c, 'D')), c, spent, step + 1
    raise RuntimeError('macro exceeded elementary bound')


def check_structure() -> int:
    """Check every row's mass, sector, and endpoint identities."""
    count = 0
    for m, d in product((2, 4, 6, 10, 18), (1, 2, 3, 5, 7)):
        p = Parameters(m, d)
        for r in rows(p):
            before = guard_witness(r)
            after = r.target(before)
            require(invariants(before) == invariants(after), 'sector drift')
            require(
                sum(after) - sum(before) == (p.recharge + 1 if r.name == 'grow' else 0),
                'mass identity',
            )
            if r.name in ('grow', 'restart'):
                require(invariants(before) == (m + 1, m, d - 1), 'endpoint sector')
            count += 1
    return count


def check_disjointness() -> int:
    """Check determinism across a finite Cartesian sample of correct sectors."""
    count = 0
    for m, d in product((2, 4, 6), (1, 2, 3)):
        table = rows(Parameters(m, d))
        for D, Y, Z, W, Q, V in product(
            range(3), range(m + 2), range(3), range(3), range(3), range(d)
        ):
            c = vector(
                D=D,
                Y=Y,
                Z=Z,
                W=W,
                Q=Q,
                V=V,
                U=d - 1 - V,
                B=m + 1 - Y,
                K=m + Y + W + V,
                E=100,
            )
            require(len(enabled(c, table)) <= 1, 'intended sector overlap')
            count += 1
    return count


def check_macros() -> int:
    """Compare full macros and test the large-mask cutoff."""
    count = 0
    for m, d in product(range(2, 32, 2), range(1, 7)):
        p = Parameters(m, d)
        for mask, n in product(range(m, 2 * m + 1, 2), range(1, 11)):
            expected = source_step(p, mask, n)
            actual, final, spent, _ = one_macro(p, canonical(p, mask, n))
            require(
                actual == (None if expected is None else expected[:2]), 'macro mismatch'
            )
            require(spent <= p.a * n, 'reserve expenditure')
            if actual is not None:
                new_mask, new_n = actual
                require(
                    m <= new_mask <= 2 * m - 2 and new_mask % 2 == 0,
                    'macro mask interval',
                )
                require(
                    new_n > n and field(final, 'E') >= p.a * new_n,
                    'input growth or replenishment',
                )
                expected_c = list(canonical(p, new_mask, new_n, field(final, 'E')))
                expected_c[INDEX['T']] = field(final, 'T')
                require(final == tuple(expected_c), 'noncanonical restart')
            else:
                require(
                    field(final, 'Y') == 1 and field(final, 'Z') == 0,
                    'incorrect exhaustion configuration',
                )
            count += 1
        for mask in (2 * m + 2, 2 * m + 6, 4 * m + 2):
            for n in (1, 3):
                actual, final, _, _ = one_macro(p, canonical(p, mask, n, 100 * p.a * n))
                require(
                    actual is None and field(final, 'B') == 0 and field(final, 'Z') > 0,
                    'large-mask cutoff',
                )
                count += 1
    return count


def check_literal_cts() -> int:
    """Check actual canonical CT edges at signed residual guard boundaries."""
    count = 0
    residuals = (1, -1, *PRIMES, *(-p for p in PRIMES))
    for m, d in product((2, 4, 6, 10), (1, 2, 3, 5)):
        table = rows(Parameters(m, d))
        generators = (*tuple(compile_row(r) for r in table), BRIDGE)
        require(len(set(generators)) == 8, 'eight distinct CTs')
        for r, ct in zip(table, generators):
            witness = guard_witness(r)
            variants = {witness}
            for i, value in enumerate(witness):
                for change in (-1, 1):
                    if value + change >= 0:
                        v = list(witness)
                        v[i] += change
                        variants.add(tuple(v))
            for c, u in product(variants, residuals):
                value = encode(c, u)
                require(decode(value) == (c, u), 'decode')
                image = ct.apply(2 * value)
                if u == 1:
                    require(
                        (image != 2 * value) == r.applies(c), 'honest progression guard'
                    )
                if image != 2 * value:
                    target, residual = decode((image - 1) // 2)
                    require(
                        r.applies(c) and target == r.target(c) and residual == u,
                        'signed residual soundness',
                    )
                    require(ct.apply(image) == 2 * value, 'involution')
                count += 1
            require(ct.apply(0) in (0, 1) and ct.apply(1) in (0, 1), 'zero pair')
    return count


def check_arbitrary_halting_states() -> int:
    """Check arbitrary correct-sector states for the terminating mask (M,d)=(2,2)."""
    p = Parameters(2, 2)
    table = rows(p)
    count = 0
    for D, Y, Z, W, Q, V, E in product(
        range(3), range(4), range(3), range(3), range(3), range(2), (0, 4, 1000)
    ):
        c = vector(
            D=D,
            Y=Y,
            Z=Z,
            W=W,
            Q=Q,
            V=V,
            U=1 - V,
            B=3 - Y,
            K=2 + Y + W + V,
            E=E,
        )
        for _ in range(3000):
            choices = enabled(c, table)
            require(len(choices) <= 1, 'arbitrary correct-sector overlap')
            if not choices:
                break
            c = choices[0].target(c)
        else:
            raise RuntimeError('terminating mask sample did not stop')
        count += 1
    return count


def check_wrong_sector_component() -> int:
    """Exhaust a malformed component with two enabled rows at its initial vertex."""
    p = Parameters(2, 2)
    table = rows(p)
    initial = vector(D=1, Y=2, Z=1, U=1, B=2, K=3, E=4)
    require(
        {r.name for r in enabled(initial, table)} == {'halve', 'scan'},
        'malformed fixture must exercise overlapping guards',
    )
    require(invariants(initial) != (3, 2, 1), 'fixture is outside the intended sector')
    seen = {initial}
    queue = deque([initial])
    while queue:
        c = queue.popleft()
        neighbours = []
        for r in table:
            if r.applies(c):
                neighbours.append(r.target(c))
            predecessor = tuple(x - change for x, change in zip(c, r.delta))
            if min(predecessor) >= 0 and r.applies(predecessor):
                neighbours.append(predecessor)
        for target in neighbours:
            require(sum(target) == sum(initial), 'wrong-sector mass drift')
            require(
                invariants(target) == invariants(initial),
                'wrong-sector coordinate drift',
            )
            if target not in seen:
                seen.add(target)
                queue.append(target)
        require(len(seen) < 100000, 'small conserved component unexpectedly large')
    return len(seen)


def check_doubling_prefix() -> int:
    """Follow eight complete nonhalting macros and their reserve induction."""
    p = Parameters(2, 1)
    c = canonical(p, 2, 1)
    for stage in range(8):
        result, c, _, _ = one_macro(p, c)
        require(result == (2, 2 ** (stage + 1)), 'doubling macro drift')
        require(field(c, 'E') >= p.a * field(c, 'D'), 'doubling reserve bound')
    return field(c, 'T')


def main() -> None:
    """Run all finite table and compiler checks."""
    for name, count in (
        ('mass/sector witnesses', check_structure()),
        ('correct-sector disjointness', check_disjointness()),
        ('dirty-mask macros and cutoff', check_macros()),
        ('literal signed CT boundaries', check_literal_cts()),
        ('arbitrary correct-sector halting states', check_arbitrary_halting_states()),
        ('malformed overlapping component vertices', check_wrong_sector_component()),
        ('doubling-prefix microsteps', check_doubling_prefix()),
    ):
        print('PASS', name, count)
    print('PASS seven-row interpreter and eight literal class transpositions')


if __name__ == '__main__':
    main()
