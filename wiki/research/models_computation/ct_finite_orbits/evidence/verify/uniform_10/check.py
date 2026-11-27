#!/usr/bin/env python3
"""Independent finite attacks on the ten-generator reduction.

Subject: uniform_generators.md, and fixed_generators.md from Registers through
One complete interpreter step, in wiki/research/models_computation/
ct_finite_orbits/, frozen 2026-11-04 20:50:54 UTC. See report.md for the proof
review, exact coverage, and external premise. No author evidence is imported.

Run from the repository root with Python 3.11 or newer:
  python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/uniform_10/check.py
The standard library is the only dependency. The default recomputes all finite
checks, normally in under a minute. --fault injects a specified mathematical
error and must exit nonzero, also with python3 -O. These finite checks do not
prove uniform halting, the infinite-component theorem, or completeness.
"""

from __future__ import annotations

import argparse
import itertools
import math
import sys
from dataclasses import dataclass
from fractions import Fraction


class CheckFailure(Exception):
    """An explicit failed mathematical obligation, retained under -O."""


def require(condition: bool, message: str) -> None:
    """Reject a failed obligation independently of optimization settings."""
    if not condition:
        raise CheckFailure(message)


@dataclass(frozen=True)
class Rule:
    """One guarded translation on the seven work counters."""

    exact: tuple[tuple[int, int], ...]
    lower: tuple[tuple[int, int], ...]
    delta: tuple[int, ...]

    def accepts(self, c: tuple[int, ...]) -> bool:
        """Evaluate the exact and lower conditions literally."""
        return all(c[i] == v for i, v in self.exact) and all(
            c[i] >= v for i, v in self.lower
        )

    def minimum(self) -> tuple[int, ...]:
        """Return the componentwise least state satisfying this guard."""
        c = [0] * 7
        for i, v in self.lower + self.exact:
            c[i] = v
        return tuple(c)


def rules(d: int, mask: int, fault: str = '') -> tuple[Rule, ...]:
    """Instantiate the nine supplied branches, optionally changing a carry."""
    # Coordinate order is D,Y,Z,W,Q,U,V. This is a direct transcription of the
    # mathematical table, compared below with arithmetic FRACTRAN semantics.
    carry = 1 if fault == 'carry' else 2
    return (
        Rule(((3, 0),), ((1, 2),), (2, -2, 1, 0, 0, 0, 0)),
        Rule(((3, 0), (1, 1)), ((6, 1),), (1, -1, 0, 0, 0, 0, 0)),
        Rule(((1, 0),), ((2, 1), (0, 1), (5, 1)), (-1, 0, 0, 1, 1, -1, 1)),
        Rule(
            ((1, 0), (5, 0), (6, d - 1)),
            ((2, 1), (0, 1)),
            (-1, 0, 0, 1, carry, d - 1, 1 - d),
        ),
        Rule(((0, 0),), ((3, 1), (2, 1), (4, 1)), (0, 1, -1, -1, -1, 0, 0)),
        Rule(((2, 0),), ((3, 1), (4, 1)), (1, 0, 0, -1, -1, 0, 0)),
        Rule(((3, 0), (1, 1), (6, 0)), ((2, 1), (4, 1)), (1, 0, 0, 0, -1, 0, 0)),
        Rule(
            ((3, 0), (1, 1), (6, 0), (4, 0)),
            ((2, 2),),
            (0, 0, -1, 0, 0, 0, 0),
        ),
        Rule(
            ((3, 0), (1, 1), (6, 0), (4, 0), (2, 1), (5, d - 1)),
            ((0, mask - 1),),
            (1 - mask, mask - 1, -1, 0, 0, 0, 0),
        ),
    )


def successor(
    c: tuple[int, ...], rs: tuple[Rule, ...]
) -> tuple[int, tuple[int, ...]] | None:
    """Execute one branch after checking uniqueness and nonnegativity."""
    applicable = [i for i, rule in enumerate(rs) if rule.accepts(c)]
    require(len(applicable) <= 1, 'overlapping counter guards')
    if not applicable:
        return None
    i = applicable[0]
    target = tuple(x + dx for x, dx in zip(c, rs[i].delta, strict=True))
    require(min(target) >= 0, 'illegal counter decrement')
    return i, target


def rank(c: tuple[int, ...]) -> tuple[int, int, int]:
    """Give the independent restart-free descent measure."""
    return c[1] + 2 * c[2], c[1], c[0] if c[2] else c[3]


def first_restart_or_halt(
    c: tuple[int, ...], rs: tuple[Rule, ...]
) -> tuple[str, tuple[int, ...], int]:
    """Run a finite prefix while checking descent and reset trapping."""
    for steps in range(100_000):
        step = successor(c, rs)
        if step is None:
            return 'halt', c, steps
        i, target = step
        if i == 8:
            return 'restart', target, steps + 1
        if i < 6:
            require(rank(target) < rank(c), 'restart-free lexicographic rank failed')
        else:
            require(
                (target[4], target[2]) < (c[4], c[2]),
                'reset-loop rank failed',
            )
            following = successor(target, rs)
            require(
                following is None or following[0] >= 6,
                'reset phase escaped to an ordinary branch',
            )
        c = target
    raise CheckFailure('counter step cap exhausted; no termination certified')


def check_arbitrary() -> int:
    """Attack synchronization from the declared finite box of work states."""
    count = 0
    for d, mask in itertools.product((1, 2, 3), (2, 6)):
        rs = rules(d, mask)
        for rule in rs:
            require(rule.accepts(rule.minimum()), 'empty branch guard')
            require(
                all(x + dx >= 0 for x, dx in zip(rule.minimum(), rule.delta)),
                'guard does not justify a decrement',
            )
        # Interval feasibility decides intersection on the entire lattice;
        # this check is not an intersection search within the finite box.
        for left, right in itertools.combinations(rs, 2):
            possible = True
            for i in range(7):
                low = max(
                    [0] + [v for r in (left, right) for j, v in r.lower if i == j]
                )
                exact = [v for r in (left, right) for j, v in r.exact if i == j]
                if len(set(exact)) > 1 or (exact and exact[0] < low):
                    possible = False
            require(not possible, 'pair of globally compatible guards')
        for c in itertools.product(range(3), repeat=7):
            outcome, target, _ = first_restart_or_halt(c, rs)
            if outcome == 'restart':
                n = target[0] + mask
                require(
                    target == (n - mask, mask, 0, 0, 0, d - 1, 0) and n >= mask,
                    'restart failed to synchronize arbitrary counters',
                )
            count += 1
        # Equality in the restart guard must be retained, beyond box coverage.
        c = (mask - 1, 1, 1, 0, 0, d - 1, 0)
        require(
            successor(c, rs) == (8, (0, mask, 0, 0, 0, d - 1, 0)),
            'N=M restart witness failed',
        )
    return count


def check_macros(fault: str = '') -> int:
    """Compare complete macros with independent divisibility arithmetic."""
    programs = (
        (1, ()),
        (1, (2,)),
        (1, (2, 3)),
        (2, ()),
        (2, (3,)),
        (2, (3, 4)),
        (2, (4, 5)),
        (3, (4, 5)),
        (3, (4, 7)),
        (4, (5, 6)),
        (5, (6, 10)),
        (6, (8, 9, 10, 11)),
    )
    count = 0
    for d, numerators in programs:
        sentinel = d * (max((d, *numerators)) // d + 1)
        mask = sum(1 << (m - d) for m in (*numerators, sentinel))
        rs = rules(d, mask, fault)
        for n in range(mask, mask + 8):
            start = (n - mask, mask, 0, 0, 0, d - 1, 0)
            actual, target, _ = first_restart_or_halt(start, rs)
            m = next((m for m in numerators if m * n % d == 0), sentinel)
            q = m * n // d
            if m == sentinel:
                expected = (n - 1, 1, 0, 0, q - n, d - 1, 0)
                require(
                    actual == 'halt' and target == expected, 'sentinel macro mismatch'
                )
            else:
                expected = (q - mask, mask, 0, 0, 0, d - 1, 0)
                require(
                    actual == 'restart' and target == expected,
                    'FRACTRAN macro mismatch',
                )
            count += 1
    return count


def prime(n: int) -> bool:
    """Decide primality by exact trial division."""
    return n >= 2 and all(n % p for p in range(2, math.isqrt(n) + 1))


def fraction_step(program: tuple[Fraction, ...], n: int) -> tuple[int, int] | None:
    """Apply the first fraction producing an integer, or report halting."""
    for i, f in enumerate(program):
        value = n * f
        if value.denominator == 1:
            return i, value.numerator
    return None


def preprocessing(
    program: tuple[Fraction, ...], fault: str = ''
) -> tuple[int, int, tuple[Fraction, ...], tuple[Fraction, ...]]:
    """Construct both stages of the stated prime preprocessing."""
    p = 2
    while True:
        fresh = prime(p) and all(f.numerator % p and f.denominator % p for f in program)
        proposed = (
            Fraction(1, p),
            *tuple(p ** (i + 1) * f for i, f in enumerate(program)),
        )
        if fresh and all(a < b for a, b in itertools.pairwise(proposed)):
            break
        p += 1
    r = p + 1
    while not (
        prime(r) and all(f.numerator % r and f.denominator % r for f in proposed)
    ):
        r += 1
    unscaled = proposed[1:] if fault == 'preprocess' else proposed
    return p, r, unscaled, tuple(r * f for f in unscaled)


def check_preprocessing(fault: str = '') -> int:
    """Check ordered selection, clearing, and scaling on explicit prefixes."""
    alphabet = tuple(map(Fraction, ('1/2', '2/3', '3/2', '3/5', '1', '2')))
    programs = (
        [()] + [(f,) for f in alphabet] + list(itertools.product(alphabet, repeat=2))
    )
    for program in programs:
        p, r, unscaled, scaled = preprocessing(program, fault)
        require(all(f > 1 for f in scaled), 'preprocessed fraction not above one')
        require(
            all(a < b for a, b in itertools.pairwise(scaled)), 'priority sorting failed'
        )
        for n0, exponent in itertools.product(range(1, 13), range(3)):
            n = n0
            while n % p == 0:
                n //= p
            current = n * p**exponent
            for _ in range(exponent):
                require(
                    fraction_step(unscaled, current) == (0, current // p),
                    'initial clearing failed',
                )
                current //= p
            for _ in range(6):
                old = fraction_step(program, n)
                new = fraction_step(unscaled, current)
                if old is None:
                    require(
                        new is None,
                        'preprocessing created a successor at a source halt',
                    )
                    break
                i, value = old
                require(
                    new == (i + 1, p ** (i + 1) * value),
                    'scaled priority selection failed',
                )
                current = new[1]
                for _ in range(i + 1):
                    require(
                        fraction_step(unscaled, current) == (0, current // p),
                        'clearing block failed',
                    )
                    current //= p
                require(current == value, 'clearing did not restore source value')
                n = value
        d = math.lcm(*(f.denominator for f in scaled))
        ms = tuple(int(d * f) for f in scaled)
        sentinel = d * (max(ms) // d + 1)
        mask = sum(1 << (m - d) for m in (*ms, sentinel))
        require(mask >= 2 and mask.bit_count() == len(ms) + 1, 'program-bit collision')
        multiplier = d * (mask + 1) + 1
        require(
            math.gcd(multiplier, d) == 1 and multiplier > mask,
            'threshold multiplier failed',
        )
        for n0 in (1, 2, 3, 5, p**3, r**2):
            old, new = n0, n0
            for j in range(12):
                a, b = fraction_step(unscaled, old), fraction_step(scaled, new)
                if a is None:
                    require(b is None, 'fresh-prime scaling changed halting')
                    break
                require(
                    b is not None and a[0] == b[0],
                    'fresh-prime scaling changed priority',
                )
                old, new = a[1], b[1]
                require(
                    new == r ** (j + 1) * old, 'fresh-prime trajectory identity failed'
                )
            old, new = n0, multiplier * n0
            for _ in range(12):
                a, b = fraction_step(scaled, old), fraction_step(scaled, new)
                if a is None:
                    require(b is None, 'coprime scaling changed halting')
                    break
                require(
                    b is not None and a[0] == b[0], 'coprime scaling changed priority'
                )
                old, new = a[1], b[1]
                require(new == multiplier * old, 'threshold trajectory scaling failed')
    return len(programs)


@dataclass(frozen=True)
class Transposition:
    """An individual canonical class transposition with literal parameters."""

    a: int
    m: int
    b: int
    n: int

    def apply(self, x: int) -> int:
        """Evaluate both support classes using the shared integer parameter."""
        if (x - self.a) % self.m == 0:
            return self.b + self.n * ((x - self.a) // self.m)
        if (x - self.b) % self.n == 0:
            return self.a + self.m * ((x - self.b) // self.n)
        return x


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19)


def crt(conditions: list[tuple[int, int]]) -> tuple[int, int]:
    """Combine congruences with coprime moduli into a canonical progression."""
    residue, modulus = 0, 1
    for a, n in conditions:
        if n == 1:
            continue
        require(math.gcd(modulus, n) == 1, 'CRT moduli are not coprime')
        residue += modulus * (((a - residue) * pow(modulus, -1, n)) % n)
        modulus *= n
    return residue, modulus


def compile_rule(
    rule: Rule, bases: tuple[int, ...], fault: str = ''
) -> tuple[int, int, Fraction, Transposition]:
    """Build one progression and its canonical even-to-odd transposition."""
    conditions = []
    exact = dict(rule.exact)
    for i, t in rule.exact:
        if fault == 'exact':
            conditions.append((0, bases[i] ** t))
        else:
            conditions.append((bases[i] ** t, PRIMES[i] * bases[i] ** t))
    for i, t in rule.lower:
        if i not in exact and t:
            conditions.append((0, bases[i] ** t))
    a, modulus = crt(conditions)
    delta = (*rule.delta, 1)
    num = math.prod(b**v for b, v in zip(bases, delta) if v > 0)
    den = math.prod(b ** (-v) for b, v in zip(bases, delta) if v < 0)
    require(a % den == 0 and modulus % den == 0, 'translation denominator not cleared')
    b, target_modulus = a // den * num, modulus // den * num
    tau = Transposition(2 * a, 2 * modulus, 2 * b + 1, 2 * target_modulus)
    return a, modulus, Fraction(num, den), tau


def decode(x: int, bases: tuple[int, ...]) -> tuple[int, tuple[int, ...]]:
    """Strip whole base powers, retaining a possibly noncoprime residual."""
    require(x != 0, 'zero admitted by a branch progression')
    counters = []
    for b in bases:
        e = 0
        while x % b == 0:
            x //= b
            e += 1
        counters.append(e)
    return x, tuple(counters)


def check_arithmetic(fault: str = '') -> int:
    """Compare progression edges with signed decoded counter translations."""
    exponent = 1 if fault == 'bases' else math.lcm(*(p - 1 for p in PRIMES))
    bases = tuple(p**exponent for p in PRIMES)
    rs = rules(2, 6)
    compiled = [compile_rule(rule, bases, fault) for rule in rs]
    for left, right in itertools.combinations(compiled, 2):
        require(
            (left[0] - right[0]) % math.gcd(left[1], right[1]) != 0,
            'source classes overlap',
        )
    count = 0
    for rule, (a, modulus, slope, tau) in zip(rs, compiled, strict=True):
        require(0 <= tau.a < tau.m and 0 <= tau.b < tau.n, 'noncanonical transposition')
        require(
            (tau.a - tau.b) % math.gcd(tau.m, tau.n) != 0, 'support classes intersect'
        )
        require(slope != 1, 'branch transposition has bridge slope')
        require(tau.apply(0) == 0 and tau.apply(1) == 1, 'zero pair is not isolated')
        for parameter in range(-5, 6):
            x = a + modulus * parameter
            residual, c = decode(x, bases)
            require(rule.accepts(c), 'progression admitted a false guard')
            y = slope * x
            require(y.denominator == 1, 'compiled image is not integral')
            residual2, target = decode(y.numerator, bases)
            expected = tuple(v + dv for v, dv in zip(c, (*rule.delta, 1), strict=True))
            require(
                residual2 == residual and target == expected,
                'signed residual or counter update changed',
            )
            require(
                tau.apply(2 * x) == 2 * y.numerator + 1,
                'canonical edge parameter mismatch',
            )
            require(
                tau.apply(2 * y.numerator + 1) == 2 * x,
                'reverse canonical edge mismatch',
            )
            count += 1
        # Guard-complete residual-one points, including extra values on every
        # unconstrained counter and the clock, must all lie in the progression.
        minimum = (*rule.minimum(), 0)
        points = [minimum]
        for i in range(8):
            if i not in dict(rule.exact):
                points.append(
                    tuple(v + (2 if j == i else 0) for j, v in enumerate(minimum))
                )
        residuals = (
            1,
            -1,
            23,
            -23,
            *PRIMES,
            *tuple(-p for p in PRIMES),
            *tuple(p ** (exponent - 1) for p in PRIMES),
            math.prod(PRIMES),
            -math.prod(PRIMES),
        )
        for c, residual in itertools.product(points, residuals):
            x = residual * math.prod(b**v for b, v in zip(bases, c, strict=True))
            selected = (x - a) % modulus == 0
            if residual == 1:
                require(selected, 'residual-one edge omitted')
            if selected:
                u, decoded = decode(x, bases)
                require(
                    rule.accepts(decoded),
                    'partial-factor residual admitted false guard',
                )
                y = slope * x
                require(y.denominator == 1, 'selected residual has fractional target')
                u2, decoded2 = decode(y.numerator, bases)
                require(u == u2, 'selected edge crossed residual sectors')
                require(
                    decoded2
                    == tuple(
                        v + dv for v, dv in zip(decoded, (*rule.delta, 1), strict=True)
                    ),
                    'partial-factor counter update mismatch',
                )
            count += 1
    return count


def check_clock(fault: str = '') -> int:
    """Generate complete bounded-depth predecessor sets and replay forward."""
    rs = rules(1, 2)
    terminals = set()
    for c in itertools.product(range(3), repeat=7):
        outcome, terminal, _ = first_restart_or_halt(c, rs)
        for _ in range(2):
            if outcome != 'restart':
                break
            outcome, terminal, _ = first_restart_or_halt(terminal, rs)
        require(
            outcome == 'halt', 'empty-program terminal search exhausted its restart cap'
        )
        terminals.add(terminal)
    selected = [
        *sorted(terminals)[:32],
        (2, 0, 1, 0, 0, 0, 1),
        (1, 1, 1, 0, 0, 1, 0),
        (1, 1, 0, 0, 2, 0, 0),
    ]
    total, max_incoming = 0, 0
    for terminal, depth in itertools.product(selected, range(7)):
        root = (*terminal, depth)
        require(successor(terminal, rs) is None, 'chosen sink is not terminal')
        seen, pending = {root}, [root]
        while pending:
            current = pending.pop()
            incoming = 0
            for i, rule in enumerate(rs):
                clock_delta = 0 if fault == 'clock' else 1
                delta = (*rule.delta, clock_delta)
                previous = tuple(v - dv for v, dv in zip(current, delta, strict=True))
                if min(previous) < 0 or not rule.accepts(previous):
                    continue
                incoming += 1
                require(
                    previous[7] == current[7] - 1,
                    'a predecessor failed to decrease the clock',
                )
                require(
                    successor(previous[:7], rs) == (i, current[:7]),
                    'inverse branch is not a predecessor',
                )
                if previous not in seen:
                    seen.add(previous)
                    pending.append(previous)
            max_incoming = max(max_incoming, incoming)
        require(
            len(seen) <= sum(9**j for j in range(depth + 1)),
            'predecessor component exceeded depth bound',
        )
        for c in seen:
            work, t = c[:7], c[7]
            while (work, t) != (terminal, depth):
                next_step = successor(work, rs)
                require(
                    next_step is not None and t < depth,
                    'ancestor has the wrong terminal',
                )
                work, t = next_step[1], t + 1
        total += len(seen)
    require(max_incoming >= 2, 'clock tests failed to cover merging predecessors')
    return total


def check_padding(fault: str = '') -> int:
    """Check bridge partitioning and both sides of certificate validity."""
    bridge = Transposition(0, 2, 1, 2)
    count = 0
    for q in (1, 2, 3, 8):
        restrictions = [Transposition(2 * j, 2 * q, 2 * j + 1, 2 * q) for j in range(q)]
        if fault == 'padding':
            restrictions.pop()
        for x in range(-40, 41):
            z = 2 * x
            moving = [tau for tau in restrictions if tau.apply(z) != z]
            require(len(moving) == 1, 'bridge edge missing or duplicated in padding')
            require(
                moving[0].apply(z) == bridge.apply(z), 'padding changed bridge edge'
            )
            require(moving[0].apply(z + 1) == z, 'padding reverse edge failed')
            count += 1

    # Direct certificate checks exercise both accepting and rejecting sides of
    # the finite-set closure predicate used for Pi^0_2 membership.
    def certificate(x: int, vertices: set[int]) -> bool:
        return x in vertices and all(bridge.apply(v) in vertices for v in vertices)

    require(certificate(0, {0, 1}), 'closed orbit certificate rejected')
    require(not certificate(0, {0}), 'nonclosed certificate accepted')
    require(not certificate(2, {0, 1}), 'certificate missing its point accepted')
    return count


def main() -> int:
    """Run all finite attacks, or execute one deliberately corrupted leg."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        '--fault', choices=('preprocess', 'carry', 'exact', 'bases', 'clock', 'padding')
    )
    args = parser.parse_args()
    fault = args.fault or ''
    fault_legs = {
        'preprocess': check_preprocessing,
        'carry': check_macros,
        'exact': check_arithmetic,
        'bases': check_arithmetic,
        'clock': check_clock,
        'padding': check_padding,
    }
    try:
        if fault:
            fault_legs[fault](fault)
            print(
                'FAULT ESCAPED: mutated mathematics was not rejected', file=sys.stderr
            )
            return 0
        results = {
            'preprocessing programs': check_preprocessing(),
            'arbitrary initial configurations': check_arbitrary(),
            'macrosteps including N=M': check_macros(),
            'arithmetic probes': check_arithmetic(),
            'clocked ancestor vertices': check_clock(),
            'padded bridge edges': check_padding(),
        }
    except CheckFailure as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    for name, count in results.items():
        print(f'{name}: {count}')
    print('PASS: finite independent checks; infinite claims require report.md')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
