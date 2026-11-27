"""Standalone author evidence for the clock-only ten-CT construction.

Run with ordinary or optimized Python; all checks use explicit exceptions.
Only the standard library is used. No source or prior checker is imported.
Finite diagnostics supplement the synchronization and graph proofs.
"""

from __future__ import annotations

import json
import random
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

REGS = ('D', 'Y', 'Z', 'W', 'Q', 'U', 'V', 'T')
WORK = REGS[:-1]
IDX = {r: i for i, r in enumerate(REGS)}
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)
Counter = tuple[int, ...]
Step = tuple[str, Counter] | None
Report = dict[str, object]


def require(condition: bool, message: object) -> None:
    """Raise on failure in both ordinary and optimized Python."""
    if not condition:
        raise RuntimeError(message)


def compact_bases() -> tuple[int, ...]:
    """Construct and validate pairwise coprime sparse-guard bases."""
    modulus = prod(PRIMES)
    chosen = []
    for p in PRIMES:
        other = modulus // p
        root = 1 + other * ((-pow(other, -1, p)) % p)
        while any(gcd(root, b) != 1 for b in chosen):
            root += modulus
        chosen.append(root)
    require(all(b > 1 for b in chosen), 'nontrivial bases')
    require(all(gcd(a, b) == 1 for a, b in combinations(chosen, 2)), 'coprime bases')
    for i, p in enumerate(PRIMES):
        require(chosen[i] % p == 0, ('own base factor', i))
        for j, b in enumerate(chosen):
            if j != i:
                require(b % p == 1, ('cross congruence', i, j))
    return tuple(chosen)


BASES = compact_bases()


def config(**values: int) -> Counter:
    """Build a nonnegative eight-counter vector in the fixed register order."""
    require(
        all(r in IDX and isinstance(v, int) and v >= 0 for r, v in values.items()),
        ('invalid configuration', values),
    )
    return tuple(values.get(r, 0) for r in REGS)


def update(c: Counter, delta: dict[str, int]) -> Counter:
    """Apply a legal translation."""
    z = tuple(c[i] + delta.get(r, 0) for i, r in enumerate(REGS))
    require(min(z) >= 0, ('illegal decrement', c, delta))
    return z


def initial(M: int, d: int, N: int, clock: int = 0) -> Counter:
    """Construct the canonical input, allowing the boundary value N=M."""
    require(M >= 2 and d >= 1 and N >= M and clock >= 0, 'initial interface')
    return config(D=N - M, Y=M, U=d - 1, T=clock)


@dataclass(frozen=True)
class Box:
    """A guarded translation with no implicit priority."""

    name: str
    lower: dict[str, int]
    exact: dict[str, int]
    delta: dict[str, int]

    def matches(self, c: Counter) -> bool:
        """Check a conjunction of exact and lower guards."""
        return all(c[IDX[r]] >= t for r, t in self.lower.items()) and all(
            c[IDX[r]] == t for r, t in self.exact.items()
        )

    def forward(self, c: Counter) -> Counter | None:
        """Return the successor when the guard holds."""
        return update(c, self.delta) if self.matches(c) else None

    def backward(self, c: Counter) -> Counter | None:
        """Return the unique predecessor for this branch, when present."""
        z = tuple(c[i] - self.delta.get(r, 0) for i, r in enumerate(REGS))
        if min(z) < 0 or not self.matches(z):
            return None
        return z


def branch_boxes(M: int, d: int) -> tuple[Box, ...]:
    """Construct the nine literal source boxes, each incrementing the clock."""
    require(M >= 2 and d >= 1, 'source parameters')
    rows = [
        ('halve', {'Y': 2}, {'W': 0}, {'D': 2, 'Y': -2, 'Z': 1}),
        ('skip', {'V': 1}, {'W': 0, 'Y': 1}, {'D': 1, 'Y': -1}),
        (
            'scan',
            {'Z': 1, 'D': 1, 'U': 1},
            {'Y': 0},
            {'D': -1, 'W': 1, 'Q': 1, 'U': -1, 'V': 1},
        ),
        (
            'wrap',
            {'Z': 1, 'D': 1},
            {'Y': 0, 'U': 0, 'V': d - 1},
            {'D': -1, 'W': 1, 'Q': 2, 'U': d - 1, 'V': 1 - d},
        ),
        (
            'paired_restore',
            {'W': 1, 'Z': 1, 'Q': 1},
            {'D': 0},
            {'Y': 1, 'Z': -1, 'W': -1, 'Q': -1},
        ),
        ('restore', {'W': 1, 'Q': 1}, {'Z': 0}, {'D': 1, 'W': -1, 'Q': -1}),
        ('grow', {'Z': 1, 'Q': 1}, {'W': 0, 'Y': 1, 'V': 0}, {'D': 1, 'Q': -1}),
        ('clear', {'Z': 2}, {'W': 0, 'Y': 1, 'V': 0, 'Q': 0}, {'Z': -1}),
        (
            'restart',
            {'D': M - 1},
            {'Q': 0, 'Z': 1, 'Y': 1, 'W': 0, 'V': 0, 'U': d - 1},
            {'D': 1 - M, 'Y': M - 1, 'Z': -1},
        ),
    ]
    return tuple(
        Box(name, lo, exact, delta | {'T': 1}) for name, lo, exact, delta in rows
    )


def semantic_step(c: Counter, M: int, d: int) -> Step:
    """Sequential work-register semantics, separate from the box construction."""
    D, Y, Z, W, Q, U, V, T = c
    name = None
    if W == 0:
        if Y >= 2:
            D, Y, Z, name = D + 2, Y - 2, Z + 1, 'halve'
        elif Y == 1:
            if V > 0:
                D, Y, name = D + 1, 0, 'skip'
            elif Z >= 1:
                if Q > 0:
                    D, Q, name = D + 1, Q - 1, 'grow'
                elif Z >= 2:
                    Z, name = Z - 1, 'clear'
                elif d - 1 == U and D >= M - 1:
                    D, Y, Z, name = D - (M - 1), M, 0, 'restart'
    if name is None and Y == 0 and Z > 0 and D > 0:
        if U > 0:
            D, W, Q, U, V, name = D - 1, W + 1, Q + 1, U - 1, V + 1, 'scan'
        elif d - 1 == V:
            D, W, Q, U, V, name = D - 1, W + 1, Q + 2, d - 1, 0, 'wrap'
    if name is None and W > 0 and Q > 0:
        if D == 0 and Z > 0:
            Y, Z, W, Q, name = Y + 1, Z - 1, W - 1, Q - 1, 'paired_restore'
        elif Z == 0:
            D, W, Q, name = D + 1, W - 1, Q - 1, 'restore'
    if name is None:
        return None
    out = (D, Y, Z, W, Q, U, V, T + 1)
    require(min(out) >= 0, ('semantic decrement', c, name))
    return name, out


def table_step(c: Counter, boxes: tuple[Box, ...]) -> Step:
    """Find the unique enabled boxed transition."""
    enabled = [(b.name, b.forward(c)) for b in boxes if b.matches(c)]
    require(len(enabled) <= 1, ('nondeterministic table', c, enabled))
    return enabled[0] if enabled else None


def checked_step(c: Counter, M: int, d: int, boxes: tuple[Box, ...]) -> Step:
    """Compare the literal boxes against sequential source semantics."""
    a = table_step(c, boxes)
    b = semantic_step(c, M, d)
    require(a == b, ('table/oracle disagreement', M, d, c, a, b))
    return a


def check_synchronization() -> Report:
    """Check arbitrary prefixes, invariants, and exact first-restart targets."""
    count = longest = restarted = 0
    rng = random.Random(1847)
    inputs = [
        (M, d, (*vals, 0))
        for M in (2, 6, 10)
        for d in (1, 2, 3, 5)
        for vals in product(range(3), repeat=7)
    ]
    inputs += [
        (
            rng.randrange(2, 80),
            rng.randrange(1, 20),
            (*tuple(rng.randrange(50) for _ in WORK), 0),
        )
        for _ in range(4000)
    ]
    for M, d, c in inputs:
        boxes = branch_boxes(M, d)
        for steps in range(200001):
            move = checked_step(c, M, d, boxes)
            if move is None:
                break
            name, out = move
            if name == 'restart':
                N = c[0] + 1
                require(
                    N >= M and out == initial(M, d, N, c[-1] + 1),
                    ('restart normalization', M, d, c, out),
                )
                restarted += 1
                steps += 1
                break
            if name not in ('grow', 'clear'):
                require(
                    sum(c[i] for i in (0, 1, 3)) == sum(out[i] for i in (0, 1, 3)),
                    ('N invariant', name, c, out),
                )
                drop = int(name in ('skip', 'paired_restore'))
                require(
                    out[1] + 2 * out[2] == c[1] + 2 * c[2] - drop,
                    ('program potential', name, c, out),
                )
            c = out
        else:
            raise RuntimeError(('synchronization cutoff', M, d, c))
        count += 1
        longest = max(longest, steps)
    return {'configurations': count, 'restarts': restarted, 'max_prefix_steps': longest}


def check_macro(M: int, d: int, N: int, m: int, Y: int) -> int:
    """Compare one complete interpreter macro with its arithmetic interface."""
    boxes = branch_boxes(M, d)
    q, rem = divmod(m * N, d)
    c = config(D=N - Y, Y=Y, Q=q - N, U=d - 1 - rem, V=rem)
    selected = bool(Y % 2 and rem == 0)
    if selected and Y == 1:
        require(checked_step(c, M, d, boxes) is None, ('sentinel', c))
        return 0
    new_N = q if selected else N
    new_m = d if selected else m + 1
    new_Y = M if selected else Y // 2
    q1, r1 = divmod(new_m * new_N, d)
    expected_work = config(D=new_N - new_Y, Y=new_Y, Q=q1 - new_N, U=d - 1 - r1, V=r1)[
        :-1
    ]
    for steps in range(1, 200001):
        move = checked_step(c, M, d, boxes)
        require(move is not None, ('premature macro halt', M, d, N, m, Y, c))
        _, c = move
        if c[:-1] == expected_work:
            require(c[-1] == steps, 'macro clock')
            return steps
    raise RuntimeError(('macro cutoff', M, d, N, m, Y))


def check_boundary_macros() -> Report:
    """Exercise canonical simulation with N exactly equal to M."""
    count = longest = 0
    for M in range(2, 66):
        for d in range(1, 8):
            for r in range(M.bit_length()):
                Y = M >> r
                if Y == 1 and ((d + r) * M) % d:
                    continue
                longest = max(longest, check_macro(M, d, M, d + r, Y))
                count += 1
    return {'N_equals_M_macros': count, 'max_macro_steps': longest}


def crt(pairs: list[tuple[int, int]]) -> tuple[int, int]:
    """Compute the canonical Chinese-remainder progression."""
    residue, modulus = 0, 1
    for r, m in pairs:
        require(m >= 1 and 0 <= r < m and gcd(modulus, m) == 1, ('CRT pair', r, m))
        residue += modulus * (((r - residue) * pow(modulus, -1, m)) % m)
        modulus *= m
    require(0 <= residue < modulus, 'canonical CRT')
    return residue, modulus


@dataclass(frozen=True)
class CT:
    """One individual canonical arithmetic class transposition."""

    r: int
    m: int
    s: int
    n: int

    def __post_init__(self) -> None:
        """Validate canonical residues and disjoint source and target classes."""
        require(
            self.m > 0 and self.n > 0 and 0 <= self.r < self.m and 0 <= self.s < self.n,
            ('noncanonical CT', self),
        )
        require(
            (self.r - self.s) % gcd(self.m, self.n) != 0,
            ('overlapping CT classes', self),
        )

    def key(self) -> tuple[tuple[int, int], ...]:
        """Return an endpoint-order-independent key."""
        return tuple(sorted(((self.r, self.m), (self.s, self.n))))

    def apply(self, x: int) -> int:
        """Apply the literal class transposition to a signed integer."""
        if x % self.m == self.r:
            return self.s + self.n * ((x - self.r) // self.m)
        if x % self.n == self.s:
            return self.r + self.m * ((x - self.s) // self.n)
        return x


@dataclass(frozen=True)
class Compiled:
    """A sparse progression, its multiplier, and its literal CT."""

    box: Box
    residue: int
    period: int
    multiplier: Fraction
    letter: CT


def compile_box(box: Box) -> Compiled:
    """Compile one sparse guard and multiplier to one canonical CT."""
    pairs = []
    for i, r in enumerate(REGS):
        if r in box.exact:
            t = box.exact[r]
            require(t >= box.lower.get(r, 0), ('inconsistent box', box.name, r))
            pairs.append((BASES[i] ** t, PRIMES[i] * BASES[i] ** t))
        elif box.lower.get(r, 0) > 0:
            pairs.append((0, BASES[i] ** box.lower[r]))
    residue, period = crt(pairs)
    numerator = prod(
        BASES[i] ** box.delta.get(r, 0)
        for i, r in enumerate(REGS)
        if box.delta.get(r, 0) > 0
    )
    denominator = prod(
        BASES[i] ** (-box.delta[r])
        for i, r in enumerate(REGS)
        if box.delta.get(r, 0) < 0
    )
    slope = Fraction(numerator, denominator)
    require(
        residue % slope.denominator == 0 and period % slope.denominator == 0,
        ('nonintegral progression image', box.name),
    )
    target_r = residue * slope.numerator // slope.denominator
    target_m = period * slope.numerator // slope.denominator
    require(0 <= target_r < target_m, 'canonical image')
    require(slope != 1, ('clock multiplier vanished', box.name))
    letter = CT(2 * residue, 2 * period, 1 + 2 * target_r, 2 * target_m)
    return Compiled(box, residue, period, slope, letter)


def compile_all(M: int, d: int) -> tuple[tuple[Compiled, ...], tuple[CT, ...]]:
    """Compile the nine clocked branches and the parity-joining CT."""
    compiled = tuple(compile_box(b) for b in branch_boxes(M, d))
    joining = CT(0, 2, 1, 2)
    letters = (*tuple(c.letter for c in compiled), joining)
    require(
        len(letters) == 10 and len({t.key() for t in letters}) == 10,
        ('not exactly ten distinct CTs', M, d),
    )
    for a, b in combinations(compiled, 2):
        require(
            (a.residue - b.residue) % gcd(a.period, b.period) != 0,
            ('core source progressions overlap', a.box.name, b.box.name),
        )
    return compiled, letters


def encode(c: Counter, residual: int = 1) -> int:
    """Encode nonnegative counters with a fixed signed residual."""
    require(len(c) == 8 and min(c) >= 0, ('encoding input', c))
    return residual * prod(b**v for b, v in zip(BASES, c))


def decode(x: int) -> tuple[int, Counter]:
    """Extract maximal whole-base powers from a nonzero signed integer."""
    require(x != 0, 'zero has no finite valuation decoding')
    counts = []
    for b in BASES:
        v = 0
        while x % b == 0:
            x //= b
            v += 1
        counts.append(v)
    require(all(x % b for b in BASES), 'whole base remains in residual')
    return x, tuple(counts)


def check_literal_encoding() -> Report:
    """Check sparse guards, signed progressions, residuals, zero, and exact count."""
    tested = progression_cases = omitted = 0
    residuals = (
        1,
        -1,
        2,
        -2,
        3,
        -3,
        BASES[0] // 2,
        -(BASES[0] // 2),
        BASES[3] // 7,
        -(BASES[3] // 7),
    )
    for M, d in ((2, 1), (6, 2), (10, 3)):
        compiled, letters = compile_all(M, d)
        samples = [tuple(v) for v in product(range(2), repeat=8)]
        for c in compiled:
            witness = {
                r: max(c.box.lower.get(r, 0), c.box.exact.get(r, 0)) for r in REGS
            }
            witness.update(c.box.exact)
            for clock in (0, 1, 3):
                samples.append(config(**(witness | {'T': clock})))
        for vals in samples:
            for u in residuals:
                x = encode(vals, u)
                actual_u, decoded = decode(x)
                require(
                    actual_u == u and decoded == vals,
                    ('partial-factor residual', u, vals),
                )
                for c in compiled:
                    in_class = x % c.period == c.residue
                    matches = c.box.matches(vals)
                    require(
                        not in_class or matches,
                        ('sparse guard unsound', c.box.name, u, vals),
                    )
                    if u == 1:
                        require(
                            in_class == matches,
                            ('honest guard incomplete', c.box.name, vals),
                        )
                    if matches and not in_class:
                        omitted += 1
                    if in_class:
                        target = c.box.forward(vals)
                        image = x * c.multiplier.numerator // c.multiplier.denominator
                        require(
                            image == encode(target, u),
                            ('translation encoding', c.box.name),
                        )
                        require(
                            c.letter.apply(2 * x) == 2 * image + 1, 'literal forward CT'
                        )
                        require(
                            c.letter.apply(2 * image + 1) == 2 * x, 'literal inverse CT'
                        )
                    tested += 1
        for c in compiled:
            for k in range(-4, 5):
                x = c.residue + c.period * k
                require(x != 0, ('zero in core source class', c.box.name))
                u, vals = decode(x)
                require(
                    c.box.matches(vals), ('signed progression soundness', c.box.name, k)
                )
                out = c.box.forward(vals)
                y = encode(out, u)
                require(
                    c.letter.apply(2 * x) == 2 * y + 1,
                    ('canonical progression parameter', c.box.name, k),
                )
                require(c.letter.apply(2 * y + 1) == 2 * x, 'signed involution')
                progression_cases += 1
        for c in compiled:
            require(
                c.letter.apply(0) == 0 and c.letter.apply(1) == 1,
                'core acts on zero pair',
            )
        require(
            letters[-1].apply(0) == 1 and letters[-1].apply(1) == 0, 'zero joining pair'
        )
    require(omitted > 0, 'did not exercise sparse omissions')
    return {
        'literal_guard_cases': tested,
        'signed_progression_cases': progression_cases,
        'sparse_omissions': omitted,
        'distinct_letters_each_instance': 10,
    }


def predecessor_component(terminal: Counter, M: int, d: int) -> set[Counter]:
    """Explore and verify a full finite component by all inverse branches."""
    boxes = branch_boxes(M, d)
    require(checked_step(terminal, M, d, boxes) is None, ('not terminal', terminal))
    seen = {terminal}
    pending = deque([terminal])
    while pending:
        c = pending.popleft()
        for b in boxes:
            predecessor = b.backward(c)
            if predecessor is not None and predecessor not in seen:
                require(predecessor[-1] < c[-1], 'predecessor clock')
                seen.add(predecessor)
                pending.append(predecessor)
    # Explicitly check every undirected neighbor; there is no truncation radius.
    for c in seen:
        successor = checked_step(c, M, d, boxes)
        if successor is not None:
            require(successor[1] in seen, ('component misses successor', c))
        for b in boxes:
            predecessor = b.backward(c)
            require(
                predecessor is None or predecessor in seen,
                ('component misses predecessor', c),
            )
        z = c
        for _ in range(terminal[-1] - c[-1] + 1):
            move = checked_step(z, M, d, boxes)
            if move is None:
                require(z == terminal, ('wrong terminal', c, z, terminal))
                break
            z = move[1]
        else:
            raise RuntimeError(('terminal depth bound', c, terminal))
    return seen


def check_components() -> Report:
    """Compare complete counter components with complete literal CT orbits."""
    examples = [
        (6, 2, config(T=0)),
        (6, 2, config(T=5)),
        (6, 2, config(D=14, Y=1, Q=15, U=1, T=5)),
        (6, 2, config(Y=1, Z=1, U=1, T=6)),
        (10, 3, config(Y=1, Z=1, U=0, T=5)),
        (2, 1, config(D=3, Y=1, Q=2, T=6)),
        (10, 3, config(D=8, Y=1, Z=1, U=2, T=12)),
        (6, 2, config(D=4, Y=1, Z=1, U=1, T=20)),
    ]
    sizes = []
    literal_orbits = 0
    for M, d, terminal in examples:
        component = predecessor_component(terminal, M, d)
        sizes.append(len(component))
        _, letters = compile_all(M, d)
        expected = {2 * encode(c) + parity for c in component for parity in (0, 1)}
        seen = {2 * encode(terminal)}
        pending = deque(seen)
        while pending:
            x = pending.popleft()
            for letter in letters:
                y = letter.apply(x)
                require(
                    y in expected,
                    ('literal CT escapes full component', M, d, terminal, x, y),
                )
                if y not in seen:
                    seen.add(y)
                    pending.append(y)
        require(
            seen == expected,
            ('literal CT misses predecessor component', M, d, terminal),
        )
        literal_orbits += 1
    return {
        'complete_predecessor_component_sizes': sizes,
        'complete_literal_orbits': literal_orbits,
    }


def main() -> None:
    """Run the standalone author checks and print their finite scope."""
    results = {
        'registers': REGS,
        'bases': BASES,
        'synchronization': check_synchronization(),
        'boundary_macros': check_boundary_macros(),
        'literal_compiler': check_literal_encoding(),
        'finite_components': check_components(),
    }
    print(json.dumps(results, sort_keys=True))


if __name__ == '__main__':
    main()
