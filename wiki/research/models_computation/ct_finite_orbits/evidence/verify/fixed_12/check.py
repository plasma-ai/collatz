#!/usr/bin/env python3
# evidence: entry
"""Independent finite checks for the twelve-transposition reduction.

Domain: positive rational source programs; the bounded interpreter, graph,
and integer families specified in report.md. Arithmetic is exact (int/Fraction).
Dependencies: Python 3.11+ standard library only. No repository implementation
or private input is read. The mathematical proof in report.md supplies the
unbounded conclusions; these finite checks do not prove undecidability.
Expected runtime: a few seconds for the full finite check on a normal laptop.

Run from the repository root:
  python3 wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_12/check.py
Repeat with python3 -O. Add --negative-probes for deliberate failing variants.
Every obligation uses an explicit exception, including under optimization.
"""

from __future__ import annotations

import argparse
import itertools
import math
import random
import subprocess
import sys
from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path


class CheckFailure(Exception):
    """An exact obligation failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CheckFailure(message)


def prime(n: int) -> bool:
    return n >= 2 and all(n % q for q in range(2, math.isqrt(n) + 1))


def choose(program: tuple[Fraction, ...], n: int) -> tuple[int, int] | None:
    for i, f in enumerate(program):
        v = f * n
        if v.denominator == 1:
            return i, v.numerator
    return None


def preprocessing(fault: str | None) -> str:
    pool = tuple(sorted({Fraction(a, b) for a in range(1, 5) for b in range(1, 5)}))
    programs = [()]
    programs.extend((f,) for f in pool)
    programs.extend(itertools.product(pool, repeat=2))
    programs.extend(
        [
            (Fraction(2, 3), Fraction(1, 2), Fraction(3, 2)),
            (Fraction(1, 2), Fraction(1), Fraction(1, 3)),
            (Fraction(5, 2), Fraction(3, 5), Fraction(1, 3)),
        ]
    )
    cases = 0
    for source in programs:
        for n in range(1, 9):
            p = 2
            while True:
                support_ok = n % p and all(
                    f.numerator % p and f.denominator % p for f in source
                )
                mono = (Fraction(1, p),) + tuple(
                    p ** (i + 1) * f for i, f in enumerate(source)
                )
                if (
                    prime(p)
                    and support_ok
                    and all(a < b for a, b in zip(mono, mono[1:]))
                ):
                    break
                p += 1
            if fault == "source_clear":
                mono = (Fraction(1),) + mono[1:]
            old = n
            for _ in range(8):
                expected = choose(source, old)
                actual = choose(mono, old)
                if expected is None:
                    require(
                        actual is None,
                        f"source: clearing changed halt, {source}, {old}",
                    )
                    break
                index, new = expected
                require(
                    actual == (index + 1, new * p ** (index + 1)),
                    f"source: wrong first choice for {source}, {old}",
                )
                value = actual[1]
                for _ in range(index + 1):
                    transition = choose(mono, value)
                    require(
                        transition == (0, value // p),
                        "source: clearing priority failed",
                    )
                    value = transition[1]
                require(value == new and value % p, "source: P-free visit changed")
                old = new
            r = p + 1
            while not (prime(r) and all(f.denominator % r for f in mono)):
                r += 1
            if fault == "source_fresh":
                r = p
            increasing = tuple(r * f for f in mono)
            require(
                all(f > 1 for f in increasing), "source: fresh growth factor failed"
            )
            x = y = n
            for time in range(12):
                tx, ty = choose(mono, x), choose(increasing, y)
                require(
                    (tx is None) == (ty is None), "source: dilation changed halting"
                )
                if tx is None:
                    break
                require(tx[0] == ty[0], "source: dilation changed priority")
                require(
                    ty[1] == r ** (time + 1) * tx[1], "source: dilation identity failed"
                )
                require(ty[1] > y, "source: dilation did not increase the value")
                x, y = tx[1], ty[1]
            denominator = math.lcm(*(f.denominator for f in increasing))
            mask_parameter = 17
            scale = denominator * (mask_parameter + 1) + 1
            require(
                math.gcd(scale, denominator) == 1, "source: input scale not coprime"
            )
            require(scale * n > mask_parameter, "source: input lower bound failed")
            x, y = n, scale * n
            for _ in range(8):
                tx, ty = choose(increasing, x), choose(increasing, y)
                require((tx is None) == (ty is None), "source: scaling changed halting")
                if tx is None:
                    break
                require(ty == (tx[0], scale * tx[1]), "source: scaling changed a step")
                x, y = tx[1], ty[1]
            cases += 1
    return f"preprocessing: {cases} program/input cases"


@dataclass(frozen=True)
class Branch:
    label: str
    equal: tuple[int | None, ...]
    lower: tuple[int, ...]
    delta: tuple[int, ...]

    def admits(self, state: tuple[int, ...]) -> bool:
        return all(
            value >= low and (exact is None or value == exact)
            for value, exact, low in zip(state, self.equal, self.lower)
        )

    def apply(self, state: tuple[int, ...]) -> tuple[int, ...]:
        result = tuple(x + change for x, change in zip(state, self.delta))
        require(min(result) >= 0, f"branches: illegal decrement in {self.label}")
        return result


def branch(
    label: str,
    size: int,
    equal: dict[int, int],
    lower: dict[int, int],
    delta: dict[int, int],
) -> Branch:
    return Branch(
        label,
        tuple(equal.get(i) for i in range(size)),
        tuple(lower.get(i, 0) for i in range(size)),
        tuple(delta.get(i, 0) for i in range(size)),
    )


D, Y, Z, W, Q, U, V, T, F, L = range(10)


def core(mask: int, divisor: int, fault: str | None = None) -> tuple[Branch, ...]:
    specifications = [
        ({W: 0}, {Y: 2}, {D: 2, Y: -2, Z: 1}),
        ({W: 0, Y: 1}, {V: 1}, {D: 1, Y: -1}),
        ({Y: 0}, {Z: 1, D: 1, U: 1}, {D: -1, W: 1, Q: 1, U: -1, V: 1}),
        (
            {Y: 0, U: 0, V: divisor - 1},
            {Z: 1, D: 1},
            {D: -1, W: 1, Q: 2, U: divisor - 1, V: 1 - divisor},
        ),
        ({D: 0}, {W: 1, Z: 1, Q: 1}, {Y: 1, Z: -1, W: -1, Q: -1}),
        ({Z: 0}, {W: 1, Q: 1}, {D: 1, W: -1, Q: -1}),
        ({W: 0, Y: 1, V: 0}, {Z: 1, Q: 1}, {D: 1, Q: -1}),
        ({W: 0, Y: 1, V: 0, Q: 0}, {Z: 2}, {Z: -1}),
        (
            {W: 0, Y: 1, V: 0, Q: 0, Z: 1, U: divisor - 1},
            {D: mask - 1},
            {D: 1 - mask, Y: mask - 1, Z: -1},
        ),
    ]
    if fault == "overlap":
        specifications[0][0].pop(W)
    if fault == "carry":
        specifications[3][2][Q] = 1
    return tuple(branch(str(i + 1), 7, *spec) for i, spec in enumerate(specifications))


def compatible(left: Branch, right: Branch) -> bool:
    for ea, eb, la, lb in zip(left.equal, right.equal, left.lower, right.lower):
        if ea is not None and eb is not None and ea != eb:
            return False
        exact = ea if ea is not None else eb
        if exact is not None and exact < max(la, lb):
            return False
    return True


def branch_guards(fault: str | None) -> str:
    parameters = 0
    for mask in range(2, 15):
        for divisor in range(1, 7):
            rules = core(mask, divisor, fault)
            for rule in rules:
                for exact, low, change in zip(rule.equal, rule.lower, rule.delta):
                    least = low if exact is None else exact
                    require(least >= low, f"branches: empty guard {rule.label}")
                    require(
                        least + change >= 0, f"branches: decrement guard {rule.label}"
                    )
            for left, right in itertools.combinations(rules, 2):
                require(
                    not compatible(left, right),
                    f"branches: overlapping guards {left.label} and {right.label}",
                )
            parameters += 1
    return f"branches: symbolic interval checks for {parameters} parameter pairs"


def transition(
    rules: tuple[Branch, ...], state: tuple[int, ...]
) -> tuple[str, tuple[int, ...]] | None:
    enabled = [rule for rule in rules if rule.admits(state)]
    require(len(enabled) <= 1, "interpreter: ambiguous branch")
    if not enabled:
        return None
    rule = enabled[0]
    return rule.label, rule.apply(state)


def bit_state(mask: int, divisor: int, value: int, offset: int) -> tuple[int, ...]:
    suffix = mask >> offset
    quotient, remainder = divmod((divisor + offset) * value, divisor)
    return (
        value - suffix,
        suffix,
        0,
        0,
        quotient - value,
        divisor - 1 - remainder,
        remainder,
    )


def interpreter(fault: str | None) -> str:
    cases = []
    for divisor in range(1, 5):
        for high in range(1, 7):
            if high % divisor:
                continue
            for interior in range(1 << (high - 1)):
                mask = (1 << high) + 2 * interior
                for extra in range(1, divisor + 2):
                    cases.append((mask, divisor, mask + extra))
    cases.append((3, 1, 4))  # The separately claimed reset with quotient=value.
    seen = set()
    bit_tests = steps = 0
    for mask, divisor, value in cases:
        rules = core(mask, divisor, fault)
        high = mask.bit_length() - 1
        for offset in range(high + 1):
            state = bit_state(mask, divisor, value, offset)
            suffix = mask >> offset
            quotient, remainder = divmod((divisor + offset) * value, divisor)
            accepts = suffix % 2 == 1 and remainder == 0
            halts = accepts and suffix == 1
            count = suffix // 2
            if accepts and not halts:
                count += quotient - value + suffix // 2
                expected = bit_state(mask, divisor, quotient, 0)
            elif halts:
                expected = state
            else:
                require(suffix >= 2, "interpreter: attempted to skip sentinel")
                count += suffix % 2 + 2 * value
                expected = bit_state(mask, divisor, value, offset + 1)
            for _ in range(count):
                result = transition(rules, state)
                require(
                    result is not None, "interpreter: premature halt inside bit test"
                )
                label, state = result
                seen.add(label)
                steps += 1
            require(
                state == expected,
                f"interpreter: bit test mismatch M={mask}, d={divisor}, N={value}, r={offset}",
            )
            if halts:
                require(
                    transition(rules, state) is None,
                    "interpreter: sentinel not terminal",
                )
            bit_tests += 1
        numerators = [divisor + r for r in range(high + 1) if (mask >> r) & 1]
        accepted = next(m for m in numerators if (m * value) % divisor == 0)
        expected_next = (
            None if accepted == divisor + high else accepted * value // divisor
        )
        state = bit_state(mask, divisor, value, 0)
        limit = (high + 2) * (2 * value + 2 * mask + 3) + (high + divisor) * value
        for _ in range(limit):
            result = transition(rules, state)
            if result is None:
                require(expected_next is None, "interpreter: wrong FRACTRAN halt")
                break
            label, state = result
            if label == "9":
                require(expected_next is not None, "interpreter: accepted sentinel")
                require(
                    state == bit_state(mask, divisor, expected_next, 0),
                    "interpreter: wrong priority or reset value",
                )
                break
        else:
            raise CheckFailure("interpreter: exhausted macrostep limit")
    require(
        seen == {str(i) for i in range(1, 10)},
        "interpreter: incomplete branch coverage",
    )
    return f"interpreter: {len(cases)} macros, {bit_tests} bit tests, {steps} literal steps"


class Components:
    def __init__(self, vertices: list[tuple[int, ...]]) -> None:
        self.parent = {v: v for v in vertices}

    def find(self, vertex: tuple[int, ...]) -> tuple[int, ...]:
        while self.parent[vertex] != vertex:
            self.parent[vertex] = self.parent[self.parent[vertex]]
            vertex = self.parent[vertex]
        return vertex

    def join(self, a: tuple[int, ...], b: tuple[int, ...]) -> None:
        self.parent[self.find(a)] = self.find(b)


def budget_graph(fault: str | None) -> str:
    top = 6
    vertices = [
        (s, t, b - t, layer)
        for s in range(3)
        for b in range(top + 1)
        for t in range(b + 1)
        for layer in range(4)
    ]
    count = 0
    maps = (
        [(-1, 1, -1)]
        if fault == "input_guard"
        else itertools.product((-1, 0, 1, 2), repeat=3)
    )
    for successors in maps:
        components = Components(vertices)
        for state, time, fuel, layer in vertices:
            successor = successors[state]
            if fuel and successor >= 0:
                components.join(
                    (state, time, fuel, layer), (successor, time + 1, fuel - 1, layer)
                )
            if layer == 0 and (fuel == 0 or fault == "turnaround"):
                components.join((state, time, fuel, 0), (state, time, fuel, 1))
        state, elapsed, visited = 0, 0, set()
        while state not in visited and successors[state] >= 0:
            visited.add(state)
            state, elapsed = successors[state], elapsed + 1
        halt_time = elapsed if successors[state] < 0 else math.inf
        for budget in range(top + 1):
            left, right = (0, 0, budget, 0), (0, 0, budget, 1)
            require(
                (components.find(left) == components.find(right))
                == (budget <= halt_time),
                f"graph: false budget crossing for {successors}, b={budget}, h={halt_time}",
            )
        for budget in range(top):
            input_states = range(3) if fault == "input_guard" else (0,)
            for input_state in input_states:
                components.join(
                    (input_state, 0, budget, 1), (input_state, 0, budget + 1, 0)
                )
        groups = defaultdict(list)
        for vertex in vertices:
            groups[components.find(vertex)].append(vertex)
        if math.isinf(halt_time):
            require(
                components.find((0, 0, 0, 0)) == components.find((0, 0, top, 1)),
                "graph: nonhalting chain disconnected",
            )
        else:
            start_root = components.find((0, 0, 0, 0))
            for root, members in groups.items():
                budgets = {v[1] + v[2] for v in members}
                if root == start_root:
                    require(
                        max(budgets) == halt_time + 1,
                        "graph: wrong finite-chain endpoint",
                    )
                else:
                    require(
                        max(budgets) - min(budgets) <= 1,
                        "graph: extra unbounded-budget route",
                    )
                if any(v[3] >= 2 for v in members):
                    require(len(budgets) == 1, "graph: unused layer connected budgets")
        count += 1
    return f"budget graph: all {count} partial maps on three states, budgets 0..{top}, layers 0..3"


PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)


def crt(congruences: list[tuple[int, int]]) -> tuple[int, int]:
    residue, modulus = 0, 1
    for other, period in congruences:
        if period == 1:
            continue
        require(math.gcd(modulus, period) == 1, "coding: CRT moduli not coprime")
        residue += modulus * (((other - residue) * pow(modulus, -1, period)) % period)
        modulus *= period
        residue %= modulus
    return residue, modulus


def bases() -> tuple[int, ...]:
    product = math.prod(PRIMES)
    answer = []
    for distinguished in PRIMES:
        candidate, _ = crt([(0 if p == distinguished else 1, p) for p in PRIMES])
        while any(math.gcd(candidate, previous) != 1 for previous in answer):
            candidate += product
        answer.append(candidate)
    for i, b in enumerate(answer):
        require(b % PRIMES[i] == 0, "coding: distinguished divisibility failed")
        require(
            all(b % p == 1 for j, p in enumerate(PRIMES) if j != i),
            "coding: cross congruence",
        )
    require(
        all(math.gcd(a, b) == 1 for a, b in itertools.combinations(answer, 2)),
        "coding: shared factor",
    )
    exponent = math.lcm(*(p - 1 for p in PRIMES))
    require(
        all(pow(p, exponent, q) == 1 for p in PRIMES for q in PRIMES if p != q),
        "coding: explicit prime-power construction failed",
    )
    return tuple(answer)


def encode(state: tuple[int, ...], residual: int, radix: tuple[int, ...]) -> int:
    return residual * math.prod(b**c for b, c in zip(radix, state))


def decode(value: int, radix: tuple[int, ...]) -> tuple[tuple[int, ...], int]:
    require(value != 0, "coding: attempted zero decoding")
    state = []
    for b in radix:
        exponent = 0
        while value % b == 0:
            value //= b
            exponent += 1
        state.append(exponent)
    return tuple(state), value


def augmented(mask: int, divisor: int, value: int) -> tuple[Branch, ...]:
    answer = []
    for rule in core(mask, divisor):
        answer.append(
            Branch(
                rule.label,
                rule.equal + (None, None, None),
                rule.lower + (0, 1, 0),
                rule.delta + (1, -1, 0),
            )
        )
    answer.append(branch("turn", 10, {F: 0, L: 0}, {}, {L: 1}))
    initial = bit_state(mask, divisor, value, 0)
    answer.append(
        branch("input", 10, dict(enumerate(initial)) | {T: 0, L: 1}, {}, {F: 1, L: -1})
    )
    return tuple(answer)


def compile_rule(
    rule: Branch, radix: tuple[int, ...], fault: str | None = None
) -> tuple[int, int, int, int, Fraction]:
    congruences = []
    for i, (exact, low) in enumerate(zip(rule.equal, rule.lower)):
        if exact is not None:
            power = radix[i] ** exact
            modulus = power if fault == "exact_guard" else PRIMES[i] * power
            congruences.append((power % modulus, modulus))
        elif low:
            congruences.append((0, radix[i] ** low))
    residue, modulus = crt(congruences)
    multiplier = math.prod(
        Fraction(b) ** change for b, change in zip(radix, rule.delta)
    )
    image, period = multiplier * residue, multiplier * modulus
    require(
        image.denominator == period.denominator == 1,
        "coding: nonintegral image progression",
    )
    require(0 <= image < period, "coding: noncanonical scaled progression")
    return residue, modulus, image.numerator, period.numerator, multiplier


def sparse_coding(fault: str | None) -> str:
    radix = bases()
    if fault == "cross_basis":
        radix = PRIMES
    random_source = random.Random(1209)
    total = selected = 0
    for rule in augmented(6, 2, 7):
        residue, modulus, _, _, multiplier = compile_rule(rule, radix, fault)
        require(residue != 0, "coding: sparse guard admitted zero")
        minimal = tuple(
            low if exact is None else exact
            for exact, low in zip(rule.equal, rule.lower)
        )
        require(
            encode(minimal, 1, radix) % modulus == residue,
            "coding: pure-power guard witness missing",
        )
        states = {minimal}
        for coordinate in range(10):
            for adjustment in (-2, -1, 1, 2):
                modified = list(minimal)
                modified[coordinate] += adjustment
                if modified[coordinate] >= 0:
                    states.add(tuple(modified))
        states.update(
            tuple(random_source.randrange(4) for _ in range(10)) for _ in range(24)
        )
        for state in sorted(states):
            for residual in (1, -1, 2, -2, 3, -3, 5, -5, 11, -11, 31, -31):
                value = encode(state, residual, radix)
                require(
                    decode(value, radix) == (state, residual),
                    "coding: residual decomposition",
                )
                admitted = value % modulus == residue
                if residual == 1:
                    require(
                        admitted == rule.admits(state),
                        "coding: missing pure-power edge",
                    )
                if admitted:
                    require(
                        rule.admits(state),
                        "coding: sparse guard admitted wrong counters",
                    )
                    target = multiplier * value
                    require(
                        target.denominator == 1, "coding: noninteger translated payload"
                    )
                    require(
                        decode(target.numerator, radix)
                        == (rule.apply(state), residual),
                        "coding: translation changed residual or counters",
                    )
                    selected += 1
                total += 1
        for parameter in range(-3, 4):
            value = residue + parameter * modulus
            state, residual = decode(value, radix)
            require(
                rule.admits(state), "coding: canonical progression has spurious state"
            )
            target = multiplier * value
            require(target.denominator == 1, "coding: progression image nonintegral")
            require(
                decode(target.numerator, radix) == (rule.apply(state), residual),
                "coding: signed progression translation failed",
            )
    return f"sparse coding: {total} signed-residual cases, {selected} admitted edges, 77 progression points"


@dataclass(frozen=True)
class Transposition:
    even_residue: int
    even_period: int
    odd_residue: int
    odd_period: int

    def apply(self, value: int) -> int:
        if value % self.even_period == self.even_residue:
            index = (value - self.even_residue) // self.even_period
            return self.odd_residue + index * self.odd_period
        if value % self.odd_period == self.odd_residue:
            index = (value - self.odd_residue) // self.odd_period
            return self.even_residue + index * self.even_period
        return value


def generators(fault: str | None) -> str:
    radix = bases()
    letters = []
    for rule in augmented(6, 2, 7):
        residue, modulus, image, period, multiplier = compile_rule(rule, radix)
        letter = Transposition(2 * residue, 2 * modulus, 1 + 2 * image, 2 * period)
        if fault == "canonical" and rule.label == "1":
            letter = Transposition(
                letter.even_residue,
                letter.even_period,
                letter.odd_residue + 2,
                letter.odd_period,
            )
        require(
            0 <= letter.even_residue < letter.even_period,
            "generators: noncanonical even class",
        )
        require(
            0 <= letter.odd_residue < letter.odd_period,
            "generators: noncanonical odd class",
        )
        require(multiplier != 1, "generators: unwanted slope one")
        for parameter in range(-5, 6):
            value = residue + parameter * modulus
            expected = 1 + 2 * multiplier * value
            require(
                letter.apply(2 * value) == expected,
                "generators: canonical pairing changed edge",
            )
            require(
                letter.apply(int(expected)) == 2 * value,
                "generators: inverse pairing changed edge",
            )
            require(
                letter.apply(letter.apply(2 * value)) == 2 * value,
                "generators: not involutive",
            )
        require(
            letter.apply(0) == 0 and letter.apply(1) == 1,
            "generators: zero pair escaped",
        )
        letters.append(letter)
    require(len(set(letters)) == 11, "generators: duplicate nonjoining letters")
    join = Transposition(0, 2, 1, 2)
    require(join not in letters, "generators: joining letter duplicated")
    padded_counts = (12, 13, 14, 15, 16, 17, 18, 19, 27)
    for count in padded_counts:
        pieces = count - 11
        joins = [
            Transposition(2 * j, 2 * pieces, 2 * j + 1, 2 * pieces)
            for j in range(pieces)
        ]
        if fault == "padding" and pieces > 1:
            joins[-1] = Transposition(2 * (pieces - 1), 2 * pieces, 1, 2 * pieces)
        require(
            len(set(letters + joins)) == count, "generators: exact padded count failed"
        )
        for value in range(-100, 101):
            movers = [letter for letter in joins if letter.apply(value) != value]
            require(len(movers) == 1, "generators: padding failed edge partition")
            require(
                movers[0].apply(value) == join.apply(value),
                "generators: padding changed a J edge",
            )
    return f"generators: 12 distinct letters; padding counts {padded_counts}; signed pairing checks"


LEGS = (
    preprocessing,
    branch_guards,
    interpreter,
    budget_graph,
    sparse_coding,
    generators,
)
FAULTS = {
    "source_clear": preprocessing,
    "source_fresh": preprocessing,
    "overlap": branch_guards,
    "carry": interpreter,
    "turnaround": budget_graph,
    "input_guard": budget_graph,
    "exact_guard": sparse_coding,
    "cross_basis": sparse_coding,
    "canonical": generators,
    "padding": generators,
}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fault", choices=tuple(FAULTS))
    parser.add_argument("--negative-probes", action="store_true")
    options = parser.parse_args()
    if options.negative_probes:
        require(options.fault is None, "probe: incompatible options")
        for fault in FAULTS:
            command = [sys.executable]
            if not __debug__:
                command.append("-O")
            command += [str(Path(__file__).resolve()), "--fault", fault]
            result = subprocess.run(
                command, capture_output=True, text=True, check=False
            )
            require(
                result.returncode == 1 and result.stderr.startswith("REJECTED: "),
                f"probe: deliberate fault {fault} was not rejected: {result.returncode}",
            )
            print(f"negative probe {fault}: {result.stderr.strip()}")
        print(f"PASS: {len(FAULTS)} deliberate faults rejected")
        return 0
    legs = (FAULTS[options.fault],) if options.fault else LEGS
    for leg in legs:
        print(leg(options.fault))
    print("PASS: independent finite checks completed")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except CheckFailure as error:
        print(f"REJECTED: {error}", file=sys.stderr)
        sys.exit(1)
