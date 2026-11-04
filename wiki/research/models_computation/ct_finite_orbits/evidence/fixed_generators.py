"""Exact finite author checks for the proposed fifteen-generator construction.

Run from the repository root with Python 3.11+:
    python wiki/research/models_computation/ct_finite_orbits/evidence/fixed_generators.py

Only the standard library is used. The modified interpreter, reader arithmetic,
one-connector graph, and sparse CT compiler are checked separately. Literal CTs
are formed only for small parameters; CRT program codes are checked using exact
integer divisibility and accelerated decoder arithmetic. These are author
checks, not independent mathematical verification. The prime-tuple lemma and
two-counter-machine undecidability remain external premises. Assertions must
be enabled.
"""

from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass
from itertools import combinations, count, product
from math import gcd, isqrt, prod

if not __debug__:
    raise RuntimeError('Run these checks without assertion disabling.')

WORK = (0, 2, 4, 5, 6, 7)
T, F, FLAG, PHASE = 8, 9, 10, 11
REGS = (*WORK, T, F, FLAG, PHASE)
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
BASE_VALUES = (
    3234846616,
    4313128821,
    5175754585,
    3696967561,
    5881539301,
    995337421,
    4947412471,
    3405101701,
    3375492121,
    3792578791,
)
BASE = dict(zip(REGS, BASE_VALUES))
PRIME = dict(zip(REGS, PRIMES))
STATES = (4, 7, 18)
STATE_CODE = {4: (0, 0), 7: (0, 1), 18: (1, 0)}
CODE_STATE = {pair: state for state, pair in STATE_CODE.items()}

# Unmodified contracted U19 table. The single changed D branch is replaced
# explicitly in branch_boxes below, independently of core_step's code.
CORE_TABLE = [
    (4, 7, {}, {5: 0}, {}, {}),
    (4, 4, {5: 1}, {}, {5: -1, 6: 1}, {}),
    (7, 4, {}, {6: 0}, {}, {}),
    (7, 4, {6: 1}, {6: 1, 7: 0}, {5: 1}, {7: 1}),
    (7, 18, {6: 2}, {4: 0, 7: 0}, {6: -1}, {}),
    (7, 4, {4: 1, 6: 2}, {7: 0}, {4: -1, 5: 1}, {7: 1}),
    (7, 7, {6: 1, 7: 1}, {}, {5: 1, 6: -1, 7: -1}, {}),
    (18, 4, {}, {2: 0, 5: 0, 7: 0}, {6: 1}, {7: 1}),
    (18, 4, {2: 1, 4: 1}, {5: 0, 7: 0}, {2: -1, 4: -1, 6: 1}, {7: 1}),
    (18, 4, {4: 1, 5: 1}, {5: 1, 7: 0}, {0: 1, 2: 1, 4: -1, 5: -1, 6: 1}, {7: 1}),
    (18, 4, {5: 2}, {0: 0, 5: 2, 7: 0}, {4: 1, 5: -2, 6: 1}, {7: 1}),
    (18, 4, {0: 1, 5: 2}, {5: 2, 7: 0}, {0: -1, 5: -2, 6: 1}, {7: 1}),
    (18, 18, {5: 3}, {}, {4: 1, 5: -3}, {}),
]


@dataclass(frozen=True)
class Box:
    """One guarded translation of the ten nonnegative counters."""

    name: str
    lower: dict[int, int]
    exact: dict[int, int]
    delta: dict[int, int]

    def matches(self, c):
        return all(c[r] >= t for r, t in self.lower.items()) and all(
            c[r] == t for r, t in self.exact.items()
        )

    def forward(self, c):
        if not self.matches(c):
            return None
        out = {r: c[r] + self.delta.get(r, 0) for r in REGS}
        assert min(out.values()) >= 0
        return out

    def backward(self, c):
        out = {r: c[r] - self.delta.get(r, 0) for r in REGS}
        if min(out.values()) < 0 or not self.matches(out):
            return None
        return out


def core_step(state, c, n, r_star):
    """Execute the accelerated source, independently of the boxed table.

    This follows the original tests and updates in their instruction order;
    ordinary returns load n into R7 and add one to R6. The zero-R2 decoder
    return instead subtracts r_star from R6. Failed guards give no successor.
    """
    out = c.copy()
    if state == 4:
        if out[5] == 0:
            return 7, out
        out[5] -= 1
        out[6] += 1
        return 4, out
    if state == 7:
        if out[6] == 0:
            return 4, out
        out[6] -= 1
        out[5] += 1
        if out[7] > 0:
            out[7] -= 1
            return 7, out
        if out[6] > 0:
            if out[4] == 0:
                out[5] -= 1
                return 18, out
            out[4] -= 1
        out[7] += n
        out[6] += 1
        return 4, out
    if state == 18:
        if out[5] == 0 and out[2] == 0:
            if out[7] != 0 or out[6] < r_star:
                return None
            out[6] -= r_star
            out[7] += n
            return 4, out
        if out[5] == 0:
            if out[2] > 0:
                out[2] -= 1
                if out[4] == 0:
                    return None
                out[4] -= 1
        else:
            out[5] -= 1
            if out[5] == 0:
                out[0] += 1
                out[2] += 1
                if out[4] == 0:
                    return None
                out[4] -= 1
            else:
                out[5] -= 1
                if out[5] > 0:
                    out[4] += 1
                    out[5] -= 1
                    return 18, out
                if out[0] == 0:
                    out[4] += 1
                else:
                    out[0] -= 1
        if out[7] != 0:
            return None
        out[7] += n
        out[6] += 1
        return 4, out
    return None


def crt(pairs):
    """Canonical CRT solution for pairwise coprime moduli."""
    r, d = 0, 1
    for a, b in pairs:
        assert 0 <= a < b and gcd(d, b) == 1
        r += d * (((a - r) * pow(d, -1, b)) % b)
        d *= b
        assert 0 <= r < d
    return r, d


def sparse_class(box):
    pairs = []
    for r in REGS:
        if r in box.exact:
            t = box.exact[r]
            assert t >= box.lower.get(r, 0)
            pairs.append((BASE[r] ** t, PRIME[r] * BASE[r] ** t))
        elif box.lower.get(r, 0):
            pairs.append((0, BASE[r] ** box.lower[r]))
    return crt(pairs)


@dataclass(frozen=True)
class CT:
    """One canonical class transposition, with its even source written first."""

    a: int
    d: int
    b: int
    e: int

    def __post_init__(self):
        assert 0 <= self.a < self.d and 0 <= self.b < self.e
        assert (self.a - self.b) % gcd(self.d, self.e)

    def apply(self, z):
        if (z - self.a) % self.d == 0:
            return self.b + self.e * ((z - self.a) // self.d)
        if (z - self.b) % self.e == 0:
            return self.a + self.d * ((z - self.b) // self.e)
        return z


BRIDGE = CT(0, 2, 1, 2)


def compile_box(box):
    """Return one CT; no words or products are substituted for a generator."""
    r, d = sparse_class(box)
    numerator = denominator = 1
    for register, delta in box.delta.items():
        if delta >= 0:
            numerator *= BASE[register] ** delta
        else:
            available = box.exact.get(register, box.lower.get(register, 0))
            assert available >= -delta
            denominator *= BASE[register] ** (-delta)
    assert r % denominator == d % denominator == 0
    r2, d2 = (r // denominator) * numerator, (d // denominator) * numerator
    assert 0 <= r2 < d2
    return CT(2 * r, 2 * d, 1 + 2 * r2, 2 * d2)


def encode(c, label=1):
    assert label and all(label % b for b in BASE_VALUES)
    assert all(c[r] >= 0 for r in REGS)
    return label * prod(BASE[r] ** c[r] for r in REGS)


def decode(x):
    assert x
    out = {}
    for r in REGS:
        out[r] = 0
        while x % BASE[r] == 0:
            out[r] += 1
            x //= BASE[r]
    return out, x


def validate_bases():
    """Check the compact CRT bases and reproduce their deterministic choice."""
    modulus = prod(PRIMES)
    chosen = []
    for i, (p, base) in enumerate(zip(PRIMES, BASE_VALUES)):
        assert p > 1 and all(p % d for d in range(2, p))
        d = modulus // p
        root = 1 + d * ((-pow(d, -1, p)) % p)
        while any(gcd(root, earlier) != 1 for earlier in chosen):
            root += modulus
        assert root == base
        assert base % p == 0
        assert all(base % q == 1 for j, q in enumerate(PRIMES) if i != j)
        chosen.append(base)
    assert all(gcd(a, b) == 1 for a, b in combinations(BASE_VALUES, 2))
    return {'bases': len(chosen), 'coprime_pairs': 45, 'cross_residues': 90}


def witness(box):
    c = {r: box.lower.get(r, 0) for r in REGS}
    c.update(box.exact)
    assert box.matches(c)
    return c


def endpoint(n, d, j_star, which='a', phase=0, budget=0):
    """One of the designated input/cycle vertices, including invalid phases."""
    assert which in ('a', 'b')
    c = dict.fromkeys(REGS, 0)
    c[4] = d if which == 'a' else j_star
    c[6] = int(which == 'a')
    c[7], c[F], c[PHASE] = n, budget, phase
    return c


def branch_boxes(n, d, j_star, r_star):
    """Thirteen modified core families and one phase-unrestricted connector."""
    assert min(n, d, j_star, r_star) >= 0
    boxes = []
    for i, (source, target, lower, exact, delta, delta_n) in enumerate(CORE_TABLE):
        lower, exact, change = lower.copy(), exact.copy(), delta.copy()
        for r, coefficient in delta_n.items():
            change[r] = change.get(r, 0) + coefficient * n
        if i == 7:
            assert source == 18 and target == 4 and exact == {2: 0, 5: 0, 7: 0}
            lower[6] = r_star
            change[6] = -r_star
        source_flag, source_phase = STATE_CODE[source]
        target_flag, target_phase = STATE_CODE[target]
        lower[F] = 1
        exact.update({FLAG: source_flag, PHASE: source_phase})
        change.update(
            {
                T: 1,
                F: -1,
                FLAG: target_flag - source_flag,
                PHASE: target_phase - source_phase,
            }
        )
        boxes.append(Box(f'core{i}', lower, exact, change))
    b = endpoint(n, d, j_star, 'b')
    exact = {r: b[r] for r in (*WORK, T, FLAG)}
    boxes.append(Box('connector', {}, exact, {4: d - j_star, 6: 1, F: 1}))
    assert len(boxes) == 14
    return boxes


def generators(n, d, j_star, r_star):
    """Form literal individual CTs; very large CRT n should remain symbolic."""
    return [compile_box(box) for box in branch_boxes(n, d, j_star, r_star)] + [BRIDGE]


def semantic_edges(c, n, d, j_star, r_star):
    """All oriented core/connector edges, independently of the box table."""
    out = {}
    pair = c[FLAG], c[PHASE]
    if c[F] > 0 and pair in CODE_STATE:
        target = core_step(CODE_STATE[pair], c, n, r_star)
        if target is not None:
            state, counters = target
            counters[FLAG], counters[PHASE] = STATE_CODE[state]
            counters[T] += 1
            counters[F] -= 1
            out['core'] = counters
    b = endpoint(n, d, j_star, 'b')
    if c[FLAG] == c[T] == 0 and all(c[r] == b[r] for r in WORK):
        counters = c.copy()
        counters[4] += d - j_star
        counters[6] += 1
        counters[F] += 1
        out['connector'] = counters
    return out


def check_all_parameter_slopes():
    """Every pair has an unequal exponent independent of all four parameters."""
    zero = (0, 0, 0, 0)
    origin = branch_boxes(*zero)
    samples = [branch_boxes(*(int(j == i) for j in range(4))) for i in range(4)]
    coefficients = []
    for index, box in enumerate(origin):
        constant = tuple(box.delta.get(r, 0) for r in REGS)
        linear = tuple(
            tuple(
                sample[index].delta.get(r, 0) - constant[j] for j, r in enumerate(REGS)
            )
            for sample in samples
        )
        coefficients.append((constant, linear))
    coefficients.append(((0,) * len(REGS), ((0,) * len(REGS),) * 4))
    for (a, b), (c, e) in combinations(coefficients, 2):
        assert any(
            a[j] != c[j] and all(b[i][j] == e[i][j] for i in range(4))
            for j in range(len(REGS))
        )
    return 105


def check_core_table():
    checks = 0
    for n, r_star in product((0, 1, 3, 8), (1, 3)):
        boxes = branch_boxes(n, 0, 0, r_star)[:13]
        for values in product(range(4), repeat=len(WORK)):
            c = dict.fromkeys(REGS, 0) | dict(zip(WORK, values)) | {F: 1}
            for state in STATES:
                c[FLAG], c[PHASE] = STATE_CODE[state]
                expected = semantic_edges(c, n, 0, 0, r_star).get('core')
                selected = [box.forward(c) for box in boxes if box.matches(c)]
                assert selected == ([] if expected is None else [expected])
                checks += 1
    return checks


def arithmetic_reader(n, ell, start):
    """Decode the ell-th nondivisor from start using exact divisibility only."""
    assert n >= 0 and ell >= 1 and start >= 1
    candidate, remaining = start, ell
    while True:
        value = (n + 1) % candidate
        if value:
            remaining -= 1
            if remaining == 0:
                return candidate, value, candidate - value
        candidate += 1


def arithmetic_decoder(n, value, residual, x, y, r_star):
    """Return the next reader data using division by three, not literal loops."""
    quotient, remainder = divmod(value - 1, 3)
    c = dict.fromkeys(REGS, 0) | {0: x, 2: y, 4: quotient, 5: remainder, 6: residual}
    if remainder == 0:
        if y == 0:
            if residual < r_star:
                return None
            c[6] -= r_star
        else:
            if quotient == 0:
                return None
            c[2] -= 1
            c[4] -= 1
            c[6] += 1
    elif remainder == 1:
        if quotient == 0:
            return None
        c[0] += 1
        c[2] += 1
        c[4] -= 1
        c[5] = 0
        c[6] += 1
    else:
        if x == 0:
            c[4] += 1
        else:
            c[0] -= 1
        c[5] = 0
        c[6] += 1
    c[7] = n
    return c


def check_readers():
    """Compare small literal B/C paths to the nondivisor formula."""
    checks = steps_total = max_steps = 0
    for n in range(1, 41):
        first = next(q for q in range(2, n + 3) if (n + 1) % q)
        for ell in range(1, 7):
            expected = arithmetic_reader(n, ell, 1)
            for start in range(1, first + 1):
                assert arithmetic_reader(n, ell, start) == expected
                q, value, residual = expected
                c = dict.fromkeys(REGS, 0) | {0: 2, 2: 3, 4: ell - 1, 6: start, 7: n}
                state = 4
                for steps in range(100000):
                    if state == 18:
                        break
                    state, c = core_step(state, c, n, 1)
                else:
                    raise AssertionError(
                        ('literal reader did not finish', n, ell, start)
                    )
                assert (c[0], c[2], c[4], c[5], c[6], c[7]) == (
                    2,
                    3,
                    0,
                    value - 1,
                    residual,
                    0,
                )
                checks += 1
                steps_total += steps
                max_steps = max(max_steps, steps)
    decoders = 0
    for n, value, residual, x, y, r_star in product(
        (1, 5), (1, 2, 3, 4, 5, 6, 7, 9, 16), (1, 2, 3, 7), (0, 1, 3), (0, 1, 3), (1, 3)
    ):
        expected = arithmetic_decoder(n, value, residual, x, y, r_star)
        c = dict.fromkeys(REGS, 0) | {0: x, 2: y, 5: value - 1, 6: residual}
        state = 18
        for _ in range(value + 3):
            actual = core_step(state, c, n, r_star)
            if actual is None or actual[0] != 18:
                break
            state, c = actual
        else:
            raise AssertionError('decoder did not finish')
        assert (None if actual is None else actual[1]) == expected
        decoders += 1
    return {
        'reader_cases': checks,
        'literal_reader_steps': steps_total,
        'maximum_reader_steps': max_steps,
        'decoder_cases': decoders,
    }


def endpoint_analysis(parameters, limit=10000):
    n, d, j_star, r_star = parameters
    c = endpoint(n, d, j_star, 'a')
    target = endpoint(n, d, j_star, 'b')
    state, seen = 4, {}
    for steps in range(limit):
        if state in (4, 7) and all(c[r] == target[r] for r in WORK):
            return {'hit': steps, 'phase': STATE_CODE[state][1]}
        key = state, tuple(c[r] for r in WORK)
        if key in seen:
            return {
                'hit': None,
                'cycle_start': seen[key],
                'cycle_length': steps - seen[key],
            }
        seen[key] = steps
        nxt = core_step(state, c, n, r_star)
        if nxt is None:
            return {'hit': None, 'halt': steps}
        state, c = nxt
    raise AssertionError(('endpoint example exceeded search bound', parameters))


def core_component(initial, parameters):
    boxes = branch_boxes(*parameters)[:13]

    def key(c):
        return tuple(c[r] for r in REGS)

    seen = {key(initial)}
    pending = deque([initial])
    terminals = []
    while pending:
        c = pending.popleft()
        direct = semantic_edges(c, *parameters).get('core')
        if direct is None:
            terminals.append(c)
        neighbors = [] if direct is None else [direct]
        for box in boxes:
            earlier = box.backward(c)
            if earlier is not None:
                assert semantic_edges(earlier, *parameters).get('core') == c
                neighbors.append(earlier)
        for nxt in neighbors:
            assert nxt[T] + nxt[F] == initial[T] + initial[F]
            ident = key(nxt)
            if ident not in seen:
                seen.add(ident)
                pending.append(nxt)
        assert len(seen) < 200000
    assert len(terminals) == 1
    return seen, terminals[0]


def check_slabs():
    totals = {'components': 0, 'vertices': 0, 'max_component': 0, 'endpoint_tests': 0}
    examples = {}
    for parameters in ((3, 1, 1, 1), (3, 0, 1, 1), (3, 3, 1, 3), (3, 0, 1, 3)):
        n, d, j_star, r_star = parameters
        analysis = endpoint_analysis(parameters)
        examples[str(parameters)] = analysis
        budgets = set(range(8))
        for phase in (0, 1):
            a = endpoint(n, d, j_star, 'a', phase)
            b = endpoint(n, d, j_star, 'b', phase)
            a_next = core_step(4, a, n, r_star) if phase == 0 else None
            if phase == 0:
                assert a_next == (7, a)
            assert core_step(STATES[phase], b, n, r_star) == (STATES[1 - phase], b)
            for budget in sorted(budgets):
                a = endpoint(n, d, j_star, 'a', phase, budget)
                seen, terminal = core_component(a, parameters)
                for other_phase in (0, 1):
                    b = endpoint(n, d, j_star, 'b', other_phase, budget)
                    present = tuple(b[r] for r in REGS) in seen
                    b_terminal = endpoint(
                        n, d, j_star, 'b', (other_phase + budget) % 2, 0
                    ) | {T: budget}
                    assert present == (terminal == b_terminal)
                    if analysis['hit'] is None:
                        assert not present
                    totals['endpoint_tests'] += 1
                totals['components'] += 1
                totals['vertices'] += len(seen)
                totals['max_component'] = max(totals['max_component'], len(seen))
                # The b component includes reverse decoder branches even at small budgets.
                b = endpoint(n, d, j_star, 'b', phase, budget)
                seen, terminal = core_component(b, parameters)
                expected_terminal = endpoint(
                    n, d, j_star, 'b', (phase + budget) % 2
                ) | {T: budget}
                assert terminal == expected_terminal
                totals['components'] += 1
                totals['vertices'] += len(seen)
                totals['max_component'] = max(totals['max_component'], len(seen))
        if analysis['hit'] is not None:
            epsilon = (analysis['phase'] - analysis['hit']) % 2
            for phase, budget in product(
                (0, 1), range(analysis['hit'], analysis['hit'] + 4)
            ):
                state, c = STATES[phase], endpoint(n, d, j_star, 'a', phase)
                for _ in range(budget):
                    state, c = core_step(state, c, n, r_star)
                expected_phase = (phase + epsilon + budget) % 2
                b = endpoint(n, d, j_star, 'b', expected_phase)
                assert state == STATES[expected_phase]
                assert all(c[r] == b[r] for r in WORK)
                totals['endpoint_tests'] += 1
    assert sum(example['hit'] is not None for example in examples.values()) == 2
    totals['source_examples'] = examples
    return totals


def check_compiler(parameters):
    boxes = branch_boxes(*parameters)
    letters = [compile_box(box) for box in boxes]
    assert len(set(letters + [BRIDGE])) == 15
    counts = {
        'class_pairs': 0,
        'semantic_sources': 0,
        'sparse_guards': 0,
        'exceptional': 0,
    }
    for box, letter in zip(boxes, letters):
        r, d = sparse_class(box)
        for k in (-2, -1, 0, 1, 2):
            x = r + d * k
            assert x != 0
            c, label = decode(x)
            kind = 'core' if box.name.startswith('core') else 'connector'
            target = semantic_edges(c, *parameters)[kind]
            image = letter.apply(2 * x)
            assert image == 1 + 2 * encode(target, label)
            assert letter.apply(image) == 2 * x
            counts['class_pairs'] += 1
    labels = (1, -1, 2, -3, 5, -7, 11, -13, prod(PRIMES), 1 + 2 * prod(BASE_VALUES))
    samples = [encode(witness(box), label) for box in boxes for label in labels]
    samples += [x for x in range(-100, 101) if x]
    n, d, j_star, r_star = parameters
    for flag, phase, fuel, which in product(
        (0, 1, 2), (0, 1, 2, 5), (0, 1, 3), ('a', 'b')
    ):
        c = endpoint(n, d, j_star, which, phase, fuel) | {FLAG: flag}
        samples += [encode(c, 1), encode(c, -3)]
    for x in samples:
        c, label = decode(x)
        assert encode(c, label) == x
        expected = semantic_edges(c, *parameters)
        selected = []
        for box, letter in zip(boxes, letters):
            r, d0 = sparse_class(box)
            sparse_expected = box.matches(c) and all(
                label % PRIME[reg] == 1 for reg in box.exact
            )
            assert ((x - r) % d0 == 0) == sparse_expected
            counts['sparse_guards'] += 1
            if letter.apply(2 * x) != 2 * x:
                kind = 'core' if box.name.startswith('core') else 'connector'
                assert kind in expected
                assert BRIDGE.apply(letter.apply(2 * x)) == 2 * encode(
                    expected[kind], label
                )
                selected.append(kind)
        assert len(selected) == len(set(selected))
        assert set(selected) <= expected.keys()
        if label == 1:
            assert set(selected) == expected.keys()
        counts['semantic_sources'] += 1
    for z in (0, 1):
        assert all(letter.apply(z) == z for letter in letters)
        assert BRIDGE.apply(z) == 1 - z
        counts['exceptional'] += 1
    # Invalid phases have no core edges; the connector cannot chain with itself.
    for phase in (2, 5):
        c = endpoint(n, d, j_star, 'b', phase, 3)
        first = semantic_edges(c, *parameters)
        assert set(first) == {'connector'}
        assert semantic_edges(first['connector'], *parameters) == {}
    return counts


# Explicit CRT program encoding and two small source-program fixtures.


def primes_up_to(bound):
    flags = bytearray(b'\1') * (bound + 1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(bound) + 1):
        if flags[p]:
            flags[p * p :: p] = b'\0' * ((bound - p * p) // p + 1)
    return [p for p in range(2, bound + 1) if flags[p]]


def lemma_conditions(rs, ps):
    """All conditions of Korec Lemma6.1 for c=3, with the h-sum typo corrected."""
    if len(rs) <= 3 or len(ps) <= 1:
        return False
    values = list(rs) + list(ps)
    if values != sorted(set(values)):
        return False
    primes = set(primes_up_to(values[-1]))
    if not set(values) <= primes:
        return False
    r1, p0, pk = rs[0], rs[-1], ps[-1]

    def h(t):
        return sum(t // q for q in values)

    return (
        r1 * r1 > pk
        and h(pk) == h(p0) + len(ps)
        and 3 * h(pk) < p0 - 3
        and pk - r1 < 3 * h(p0)
        and all(b - a < r1 - 3 for a, b in zip(rs, rs[1:]))
        and all(3 * h(b) < a - 3 for a, b in zip(rs, rs[1:]))
    )


def exhaustive_prime_tuple(k):
    """Unbounded exhaustive search; termination is the external Lemma6.1 premise."""
    assert k > 1
    for bound in count(3):
        primes = primes_up_to(bound)
        if primes[-1] != bound:
            continue
        # Every listed prime is >=r1 and r1^2>pk, so this pruning is exact.
        candidates = [p for p in primes if p * p > bound]
        for length in range(k + 4, len(candidates) + 1):
            for prefix in combinations(candidates[:-1], length - 1):
                selected = prefix + (bound,)
                rs, ps = selected[:-k], selected[-k:]
                if lemma_conditions(rs, ps):
                    return list(rs), list(ps)


def encode_program(program, rs, ps):
    """Rows are (z,j), or None for the unique marker; labels are one-based."""
    k = len(program)
    assert k == len(ps) and lemma_conditions(rs, ps)
    markers = [i for i, row in enumerate(program) if row is None]
    assert len(markers) == 1
    marker = markers[0]
    for row in program:
        if row is not None:
            z, target = row
            assert z in (0, 1, 2) and 1 <= target <= k
            assert z == 2 or target + 1 <= k
    d = sum(rs[-1] // p for p in list(rs) + list(ps))
    r_star = 1 if ps[marker] % 3 == 2 else 3
    codes = [
        p - r_star if row is None else 3 * (d + row[1]) + row[0]
        for row, p in zip(program, ps)
    ]
    assert all(0 < a < p for a, p in zip(codes, ps))
    assert codes[marker] % 3 == 1
    special_primes = set(rs) | set(ps)
    congruences = [(2, p) for p in rs] + list(zip(codes, ps))
    for p in primes_up_to(ps[-1]):
        if p in special_primes:
            continue
        modulus = p
        while modulus * p <= ps[-1]:
            modulus *= p
        congruences.append((0, modulus))
    n_plus_one, crt_modulus = crt(congruences)
    if n_plus_one <= 1:
        n_plus_one += crt_modulus
    n = n_plus_one - 1
    nondivisors = [i for i in range(1, ps[-1] + 1) if n_plus_one % i]
    assert nondivisors[0] == rs[0]
    assert nondivisors[d : d + k] == list(ps)
    assert [n_plus_one % p for p in ps] == codes
    for i, (p, code, row) in enumerate(zip(ps, codes, program)):
        if i != marker:
            assert 0 < p - code < rs[0]
            if row[0] == 1:
                assert p - code >= 5 and p - code - r_star > 0
    return {
        'n': n,
        'd': d,
        'r_star': r_star,
        'j_star': (codes[marker] - 1) // 3,
        'marker': marker + 1,
        'rs': list(rs),
        'ps': list(ps),
        'codes': codes,
        'program': program,
        'modulus': prod(m for _, m in congruences),
    }


def fixture_tuples():
    ps = [599, 601, 607, 613, 617, 619]
    rs = [p for p in primes_up_to(593) if p >= 59 and 619 // p == 593 // p]
    assert lemma_conditions(rs, ps)
    return rs, ps


def fixtures():
    rs, ps = fixture_tuples()
    return [
        encode_program([(2, 2), (0, 2), (1, 3), None, (2, 5), (2, 6)], rs, ps),
        encode_program([(2, 3), (2, 2), (0, 3), (1, 4), None, (2, 6)], rs, ps),
    ]


def target_trace(program):
    state, x, y = 1, 0, 0
    trace = [(state, x, y)]
    while program[state - 1] is not None:
        z, target = program[state - 1]
        if z == 2:
            x, y, state = x + 1, y + 1, target
        elif z == 0:
            x, state = (x - 1, target) if x else (0, target + 1)
        else:
            y, state = (y - 1, target) if y else (0, target + 1)
        trace.append((state, x, y))
        assert len(trace) < 20, 'This finite diagnostic only runs the tiny fixtures.'
    return trace


def source_instruction(row, x, y):
    """One instruction in the normalized two-counter source language."""
    z, target = row
    if z == 2:
        return target, x + 1, y + 1
    if z == 0:
        return (target, x - 1, y) if x else (target + 1, 0, y)
    return (target, x, y - 1) if y else (target + 1, x, 0)


def literal_decoder(n, value, residual, x, y, r_star):
    """Execute only D instructions; this is short even when n is enormous."""
    c = dict.fromkeys(REGS, 0) | {0: x, 2: y, 5: value - 1, 6: residual}
    state = 18
    for _ in range(value + 3):
        nxt = core_step(state, c, n, r_star)
        if nxt is None:
            return None
        state, c = nxt
        if state != 18:
            assert state == 4
            return c
    raise AssertionError('literal decoder exceeded its decreasing-R5 bound')


def check_coded_programs():
    """Check real CRT codes without running n-step loops or expanding base**n."""
    rows = []
    reader_cases = decoder_cases = prefix_counts = 0
    for data in fixtures():
        n, d, r_star, j_star = (data[key] for key in ('n', 'd', 'r_star', 'j_star'))
        rs, ps, program = data['rs'], data['ps'], data['program']
        all_special = rs + ps
        count_nondivisors = 0
        for t in range(1, ps[-1] + 1):
            count_nondivisors += int((n + 1) % t != 0)
            assert count_nondivisors == sum(t // p for p in all_special)
            prefix_counts += 1
        for i, (prime, value, row) in enumerate(zip(ps, data['codes'], program), 1):
            residual = prime - value
            for start in range(1, rs[0] + 1):
                assert arithmetic_reader(n, d + i, start) == (prime, value, residual)
                reader_cases += 1
            counter_cases = [(0, 0)] if row is None else product((0, 1, 4), repeat=2)
            for x, y in counter_cases:
                decoded = arithmetic_decoder(n, value, residual, x, y, r_star)
                assert decoded == literal_decoder(n, value, residual, x, y, r_star)
                assert decoded is not None
                assert decoded[5] == 0 and decoded[7] == n
                if row is None:
                    b = endpoint(n, d, j_star, 'b')
                    assert all(decoded[r] == b[r] for r in WORK)
                else:
                    target, xx, yy = source_instruction(row, x, y)
                    assert (decoded[0], decoded[2], decoded[4] + 1) == (
                        xx,
                        yy,
                        d + target,
                    )
                    assert 1 <= decoded[6] <= rs[0]
                decoder_cases += 1
        # Follow the complete halting fixture through instruction boundaries.
        expected = target_trace(program)
        state, x, y, start = 1, 0, 0, 1
        visited = []
        for _ in range(20):
            visited.append((state, x, y))
            prime, value, residual = arithmetic_reader(n, d + state, start)
            assert prime == ps[state - 1]
            decoded = arithmetic_decoder(n, value, residual, x, y, r_star)
            assert decoded is not None
            if program[state - 1] is None:
                b = endpoint(n, d, j_star, 'b')
                assert all(decoded[r] == b[r] for r in WORK)
                break
            x, y, start, state = decoded[0], decoded[2], decoded[6], decoded[4] + 1 - d
        else:
            raise AssertionError('halting fixture did not reach its marker')
        assert visited == expected
        rows.append(
            {
                'n_decimal_digits': len(str(n)),
                'n_bits': n.bit_length(),
                'd': d,
                'j_star': j_star,
                'r_star': r_star,
                'ordinary_source_steps': len(visited) - 1,
            }
        )
    # An explicit nonhalting source loop still satisfies the same CRT conditions.
    rs, ps = fixture_tuples()
    nonhalting = encode_program([(2, 1), (0, 2), (1, 3), None, (2, 5), (2, 6)], rs, ps)
    n, d, r_star = (nonhalting[key] for key in ('n', 'd', 'r_star'))
    start = 1
    for value in range(20):
        _, code, residual = arithmetic_reader(n, d + 1, start)
        decoded = arithmetic_decoder(n, code, residual, value, value, r_star)
        assert decoded is not None
        assert (decoded[0], decoded[2], decoded[4]) == (value + 1, value + 1, d)
        start = decoded[6]
        assert 1 <= start <= rs[0]
    return {
        'fixtures': rows,
        'all_prefix_nondivisor_counts': prefix_counts,
        'arbitrary_start_reader_cases': reader_cases,
        'decoder_boundary_cases': decoder_cases,
        'nonhalting_source_loop_steps': 20,
    }


def check_source_gadgets():
    """Check normalized increment, GOTO, conditional routing and cleanup gadgets."""

    def run(x, y, program, terminals):
        state = 1
        for steps in range(1000):
            if state in terminals:
                return state, x, y, steps
            state, x, y = source_instruction(program[state], x, y)
        raise AssertionError('source gadget did not finish')

    cases = 0
    for x, y in product(range(11), repeat=2):
        assert run(x, y, {1: (2, 2), 2: (1, 10)}, {10}) == (10, x + 1, y, 2)
        assert run(x, y, {1: (2, 2), 2: (0, 10)}, {10}) == (10, x, y + 1, 2)
        assert run(x, y, {1: (2, 2), 2: (0, 3), 3: (1, 10)}, {10}) == (10, x, y, 3)
        conditional = {
            1: (0, 2),
            2: (2, 4),
            4: (0, 5),
            5: (1, 10),
            3: (2, 7),
            7: (0, 8),
            8: (1, 20),
        }
        assert run(x, y, conditional, {10, 20}) == (
            10 if x else 20,
            max(x - 1, 0),
            y,
            4,
        )
        assert run(x, y, {1: (0, 1), 2: (1, 2)}, {3}) == (3, 0, 0, x + y + 2)
        cases += 5
    return cases


def main():
    results = {
        'bases': validate_bases(),
        'all_parameter_distinct_slope_pairs': check_all_parameter_slopes(),
        'core_semantic_cases': check_core_table(),
        'readers': check_readers(),
        'coded_programs': check_coded_programs(),
        'source_gadget_cases': check_source_gadgets(),
        'slabs': check_slabs(),
        'compiler': {
            str(p): check_compiler(p)
            for p in (
                (0, 0, 0, 1),
                (3, 1, 1, 1),
                (3, 0, 1, 1),
                (3, 3, 1, 3),
                (3, 0, 1, 3),
            )
        },
        'letter_count': 15,
    }
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
