"""Exact finite diagrams and bounded functional graphs for the carry probes."""

from __future__ import annotations

from collections.abc import Sequence
from fractions import Fraction
from itertools import product

Scalar = int | Fraction
Chain = tuple[int, ...]
Grid = list[Chain]


def require(condition: bool, message: str) -> None:
    """Keep internal mathematical obligations active under python -O."""
    if not condition:
        raise ArithmeticError(message)


def step(value: Scalar, m: int = 3, s: int = 1) -> Fraction:
    """Apply the literal shortcut map to an odd-denominator rational."""
    value = Fraction(value)
    require(value.denominator % 2 == 1, 'even rational denominator')
    return (m * value + s) / 2 if value.numerator % 2 else value / 2


def canonical(cycle: Sequence[Scalar]) -> tuple[Scalar, ...]:
    """Rotate a cycle to its minimum."""
    cycle = tuple(cycle)
    start = cycle.index(min(cycle))
    return cycle[start:] + cycle[:start]


def orbit(
    start: Scalar, m: int = 3, s: int = 1, limit: int = 10000
) -> tuple[Fraction, ...]:
    """Reconstruct a supplied periodic fixture; fail on a missing closure."""
    value = Fraction(start)
    cycle, seen = [], set()
    for _ in range(limit):
        if value in seen:
            require(value == cycle[0], 'fixture has a nonperiodic prefix')
            return tuple(cycle)
        seen.add(value)
        cycle.append(value)
        value = step(value, m, s)
    raise ArithmeticError('fixture did not close within its declared limit')


def branch_data(word: Sequence[int], m: int = 3, s: int = 1) -> tuple[int, int, int]:
    """Return A, B, Q for the affine word map (A*x+B)/Q."""
    a, b, q = 1, 0, 1
    for parity in word:
        if parity:
            a, b = m * a, m * b + s * q
        q *= 2
    return a, b, q


def fixed(word: Sequence[int], m: int = 3, s: int = 1) -> Fraction:
    """Return the unique rational fixed candidate of a branch word."""
    a, b, q = branch_data(word, m, s)
    require(q != a, 'zero fixed-point denominator')
    return Fraction(b, q - a)


def word_trace(word: Sequence[int], m: int = 3, s: int = 1) -> tuple[Fraction, ...]:
    """Check all prescribed parities and return the closed candidate phases."""
    start = fixed(word, m, s)
    value, phases = start, []
    for parity in word:
        require(value.denominator % 2 == 1, 'phase denominator is not odd')
        require(value.numerator % 2 == parity, 'prescribed parity fails')
        phases.append(value)
        value = step(value, m, s)
    require(value == start, 'fixed word did not close')
    return tuple(phases)


def cycles_by_words(m: int, s: int, maximum_period: int) -> list[tuple[Scalar, ...]]:
    """Enumerate all positive integer cycles with the bounded word lengths."""
    cycles = set()
    for period in range(1, maximum_period + 1):
        for word in product((0, 1), repeat=period):
            a, b, q = branch_data(word, m, s)
            d = q - a
            if b % d or b // d <= 0:
                continue
            phases = word_trace(word, m, s)
            require(all(x.denominator == 1 for x in phases), 'nonintegral phase')
            least = phases.index(phases[0], 1) if phases[0] in phases[1:] else period
            require(period % least == 0, 'period does not divide word length')
            cycles.add(canonical(tuple(int(x) for x in phases[:least])))
    return sorted(cycles)


def residue(value: Scalar, depth: int) -> int:
    """Reduce an odd-denominator rational modulo a power of two."""
    value = Fraction(value)
    require(value.denominator % 2 == 1, 'residue denominator is not odd')
    modulus = 1 << depth
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def row(value: Scalar, depth: int, m: int = 3, s: int = 1) -> tuple[Chain, Chain]:
    """Return the low bits and arithmetic carries of a row."""
    value = Fraction(value)
    parity = value.numerator % 2
    multiplier = m if parity else 1
    low = residue(value, depth + 1)
    bits = tuple((low >> j) & 1 for j in range(depth + 1))
    carries = (
        s * parity,
        *(
            (multiplier * residue(value, j) + s * parity) // (1 << j)
            for j in range(1, depth + 2)
        ),
    )
    return bits, carries


def tile_data(
    cycle: Sequence[Scalar],
    m: int = 3,
    s: int = 1,
    depth: int | None = None,
) -> tuple[Grid, Grid, Grid, Grid]:
    """Build and verify tiles and both antidiagonal fields."""
    cycle = tuple(Fraction(x) for x in cycle)
    integral = all(x.denominator == 1 and x >= 0 for x in cycle)
    if depth is None:
        require(integral, 'rational diagrams require a specified finite depth')
        depth = (
            max(int(x).bit_length() for x in cycle)
            + abs(s).bit_length()
            + m.bit_length()
            + 3
        )
    rows = [row(x, depth, m, s) for x in cycle]
    bits = [r[0] for r in rows]
    carries = [r[1] for r in rows]
    period = len(cycle)
    for t, value in enumerate(cycle):
        require(step(value, m, s) == cycle[(t + 1) % period], 'invalid fixture cycle')
        multiplier = m if value.numerator % 2 else 1
        for j in range(depth + 1):
            outgoing_digit = bits[(t + 1) % period][j - 1] if j else 0
            require(
                multiplier * bits[t][j] + carries[t][j]
                == outgoing_digit + 2 * carries[t][j + 1],
                'tile identity failed',
            )
    d = [
        tuple(carries[(u - j) % period][j] for j in range(1, depth + 2))
        for u in range(period)
    ]
    a = [
        tuple(bits[(u - j) % period][j] for j in range(depth + 1))
        for u in range(period)
    ]
    if integral:
        require(all(b[-1] == 0 and c[-1] == 0 for b, c in rows), 'nonzero top boundary')
        for u in range(period):
            for j in range(depth + 1):
                require(
                    a[u][j] == sum(d[u][j:]) % 2, 'carry-to-digit reconstruction failed'
                )
            value = 0
            for j in range(depth + 1, 0, -1):
                multiplier = m if cycle[(u - j) % period].numerator % 2 else 1
                value = multiplier * value + d[u][j - 1]
            require(value == cycle[u], 'mixed-base label reconstruction failed')
    return bits, carries, d, a


def trim(chain: Sequence[int]) -> Chain:
    """Remove only the zero padding at the top of a carry chain."""
    chain = list(chain)
    while chain and chain[-1] == 0:
        chain.pop()
    return tuple(chain)


def carry_alphabet(cycle: Sequence[Scalar], m: int, s: int) -> set[Chain]:
    """Compute all complete incoming carry chains without zero padding."""
    return {trim(d) for d in tile_data(cycle, m, s)[2]}


def digit_embeds(source: Sequence[int], target: Sequence[int]) -> bool:
    """Decide exact antidiagonal digit-alphabet inclusion."""
    depth = max(max(source).bit_length(), max(target).bit_length()) + 1
    old = {
        tuple((source[(u - j) % len(source)] >> j) & 1 for j in range(depth))
        for u in range(len(source))
    }
    return all(
        tuple((target[(u - j) % len(target)] >> j) & 1 for j in range(depth)) in old
        for u in range(len(target))
    )


def bounded_cycles(m: int, s: int, bound: int) -> list[tuple[Scalar, ...]]:
    """List every positive cycle wholly below the exclusive integer bound."""
    done = bytearray(bound)
    done[0] = 1
    cycles = []
    for start in range(1, bound):
        if done[start]:
            continue
        walk, positions, value = [], {}, start
        while 0 < value < bound and not done[value] and value not in positions:
            positions[value] = len(walk)
            walk.append(value)
            value = (m * value + s) // 2 if value % 2 else value // 2
        if value in positions:
            cycles.append(canonical(tuple(walk[positions[value] :])))
        for value in walk:
            done[value] = 1
    return sorted(cycles)


def possible_edges(
    cycle: Sequence[int], m: int, s: int
) -> list[tuple[int, int, dict[int, int]]]:
    """Generate locally allowed edges and their required older parities."""
    _, _, d, a = tile_data(cycle, m, s)
    edges = []
    for u in range(len(cycle)):
        for v in range(len(cycle)):
            if 2 * d[v][0] != (m + s) * a[u][0]:
                continue
            requirements = {}
            for j in range(1, len(a[u])):
                needed = a[u][j - 1] + 2 * d[v][j] - d[u][j - 1]
                if not a[u][j]:
                    if needed != 0:
                        break
                elif needed in (1, m):
                    requirements[j] = int(needed == m)
                else:
                    break
            else:
                edges.append((u, v, requirements))
    for u in range(len(cycle)):
        original = [r for x, y, r in edges if (x, y) == (u, (u + 1) % len(cycle))]
        require(len(original) == 1, 'missing original edge')
        require(
            all(cycle[(u - j) % len(cycle)] % 2 == e for j, e in original[0].items()),
            'old history failed',
        )
    return edges


def selection(
    source: Sequence[int],
    phi: Sequence[int],
    m: int,
    s: int,
) -> tuple[Chain, bool, bool]:
    """Return output labels, exact constraint verdict, and copied-carry verdict."""
    _, _, d, a = tile_data(source, m, s)
    p, period = len(source), len(phi)
    depth = len(a[0]) - 1
    e = [n % 2 for n in source]
    output = tuple(
        sum(a[phi[(t + j) % period]][j] << j for j in range(depth + 1))
        for t in range(period)
    )
    compatible = True
    for u in range(period):
        old, following = phi[u], phi[(u + 1) % period]
        compatible &= 2 * d[following][0] == (m + s) * e[old]
        for j in range(1, depth + 1):
            compatible &= (m - 1) * (e[phi[(u - j) % period]] - e[(old - j) % p]) * a[
                old
            ][j] == 2 * (d[following][j] - d[(old + 1) % p][j])
    literal = all(
        step(n, m, s) == output[(t + 1) % period] for t, n in enumerate(output)
    )
    carry_valid = False
    if literal:
        actual = tile_data(output, m, s)[2]
        carry_valid = all(trim(actual[u]) == trim(d[phi[u]]) for u in range(period))
    return output, bool(compatible), carry_valid
