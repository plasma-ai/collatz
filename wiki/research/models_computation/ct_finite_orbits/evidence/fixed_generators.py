"""Exact finite author checks for the sixteen-generator slab construction.

Run from the repository root with Python 3.11+:
    python wiki/research/models_computation/ct_finite_orbits/evidence/fixed_generators.py

Only the standard library is used; the checks normally take a few seconds.
They compare trajectories with the original U19 instruction table, compare
independent core semantics with the thirteen boxed branches, explore finite slab components,
and check the sparse compiler on signed arithmetic-progression families and
residual labels. They do not establish the external universality theorem or
replace the infinite-component proof. Assertions must remain enabled.
"""

from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

if not __debug__:
    raise RuntimeError('Run these checks without assertion disabling.')

WORK = (0, 2, 4, 5, 6, 7)
T, F, D, S = 8, 9, 10, 11  # D is the layer counter denoted L in the proof.
REGS = (*WORK, T, F, D, S)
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
STATE_CODE = {state: i for i, state in enumerate(STATES)}
CODE_STATE = {i: state for state, i in STATE_CODE.items()}


# Figure 6 of Korec's U19, with its original state labels.
# D: zero/positive targets, decrement on the positive branch; T: test only.
RAW_STOP = 0
RAW_U19 = {
    1: ('D', 1, 6, 3),
    3: ('I', 7, 1),
    4: ('D', 5, 7, 6),
    6: ('I', 6, 4),
    7: ('D', 6, 4, 9),
    9: ('I', 5, 10),
    10: ('D', 7, 13, 12),
    12: ('I', 1, 7),
    13: ('T', 6, 1, 14),
    14: ('D', 4, 16, 1),
    16: ('D', 5, 23, 18),
    18: ('D', 5, 27, 20),
    20: ('D', 5, 30, 22),
    22: ('I', 4, 16),
    23: ('D', 0, 1, 32),
    27: ('D', 2, 1, 32),
    30: ('I', 0, 31),
    31: ('I', 2, 32),
    32: ('D', 4, RAW_STOP, 1),
}

# Original source/target labels; lower, exact, constant change, coefficient of n.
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


def input_configuration(n, m, budget=0, layer=0):
    out = dict.fromkeys(REGS, 0)
    out[2], out[6], out[7] = m, 1, n
    out[S], out[F], out[D] = STATE_CODE[4], budget, layer
    return out


def core_step(state, c, n):
    """Execute the accelerated source, independently of the boxed table.

    This follows the original tests and updates in their instruction order;
    a return through the eliminated q1 immediately loads n into R7 and adds
    one to R6. Halt edges and failed R7=0 return guards give no successor.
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


def semantic_edges(c, n, m):
    """All oriented edges of the intended counter graph at one configuration."""
    out = {}
    if c[F] > 0 and c[S] in CODE_STATE:
        target = core_step(CODE_STATE[c[S]], c, n)
        if target is not None:
            state, counters = target
            counters[S] = STATE_CODE[state]
            counters[T] += 1
            counters[F] -= 1
            out['core'] = counters
    if c[F] == c[D] == 0:
        counters = c.copy()
        counters[D] += 1
        out['turnaround'] = counters
    initial = input_configuration(n, m)
    if c[D] == 1 and c[T] == 0 and all(c[r] == initial[r] for r in (*WORK, S)):
        counters = c.copy()
        counters[D] -= 1
        counters[F] += 1
        out['input'] = counters
    return out


def branch_boxes(n, m):
    """The thirteen core translations and two interface translations."""
    assert n >= 0 and m >= 0
    boxes = []
    for i, (source, target, lower, exact, delta, delta_n) in enumerate(CORE_TABLE):
        change = dict(delta)
        for r, coefficient in delta_n.items():
            change[r] = change.get(r, 0) + coefficient * n
        change[T] = 1
        change[F] = -1
        change[S] = STATE_CODE[target] - STATE_CODE[source]
        boxes.append(
            Box(f'core{i}', lower | {F: 1}, exact | {S: STATE_CODE[source]}, change)
        )
    boxes.append(Box('turnaround', {}, {F: 0, D: 0}, {D: 1}))
    initial = input_configuration(n, m)
    exact = {r: initial[r] for r in (*WORK, T, S)} | {D: 1}
    boxes.append(Box('input', {}, exact, {D: -1, F: 1}))
    assert len(boxes) == 15
    return boxes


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


def generators(n, m):
    return [compile_box(box) for box in branch_boxes(n, m)] + [BRIDGE]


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


def check_all_parameter_slopes():
    """Prove distinct slopes by exact linear equations in the parameter n."""
    at_zero = branch_boxes(0, 0)
    at_one = branch_boxes(1, 0)
    affine = []
    for a, b in zip(at_zero, at_one):
        constant = tuple(a.delta.get(r, 0) for r in REGS)
        coefficient = tuple(b.delta.get(r, 0) - a.delta.get(r, 0) for r in REGS)
        affine.append((constant, coefficient))
    affine.append(((0,) * len(REGS), (0,) * len(REGS)))  # bridge
    for (a, b), (c, d) in combinations(affine, 2):
        proposed = None
        impossible = False
        for ai, bi, ci, di in zip(a, b, c, d):
            constant, coefficient = ai - ci, bi - di
            if coefficient == 0:
                if constant != 0:
                    impossible = True
                    break
            else:
                value = Fraction(-constant, coefficient)
                if proposed is None:
                    proposed = value
                elif proposed != value:
                    impossible = True
                    break
        assert impossible or (
            proposed is not None and (proposed < 0 or proposed.denominator != 1)
        )
    return 120


def check_core_table():
    checks = 0
    for n in (0, 1, 3, 8):
        boxes = branch_boxes(n, 0)[:13]
        for values in product(range(4), repeat=len(WORK)):
            c = dict.fromkeys(REGS, 0) | dict(zip(WORK, values)) | {F: 1}
            for state in STATES:
                c[S] = STATE_CODE[state]
                expected = semantic_edges(c, n, 0).get('core')
                selected = [box.forward(c) for box in boxes if box.matches(c)]
                assert len(selected) <= 1
                assert selected == ([] if expected is None else [expected])
                checks += 1
    return checks


def source_analysis(n, m, limit=10000):
    """Find an exact halt or repeated source configuration in the examples."""
    c = input_configuration(n, m)
    state = 4
    seen = {}
    for steps in range(limit):
        key = state, tuple(c[r] for r in WORK)
        if key in seen:
            return {
                'halt_steps': None,
                'cycle_start': seen[key],
                'cycle_length': steps - seen[key],
            }
        seen[key] = steps
        nxt = core_step(state, c, n)
        if nxt is None:
            return {'halt_steps': steps}
        state, c = nxt
    raise AssertionError(('source example exceeded its search bound', n, m))


def raw_step(state, c):
    """One original instruction, without any contracted control paths."""
    assert state != RAW_STOP
    out = c.copy()
    operation, register, *targets = RAW_U19[state]
    if operation == 'I':
        out[register] += 1
        target = targets[0]
    elif out[register] == 0:
        target = targets[0]
    else:
        target = targets[1]
        if operation == 'D':
            out[register] -= 1
    return target, out


def raw_segment(state, c, n):
    """Run a finite original path through eliminated states, including q1."""
    steps = arrivals = 0
    previous = None
    while True:
        if state == 1 and previous != 3:
            # Every entry into q1 starts its eliminated n-unit transfer loop.
            assert c[1] == n and c[7] == 0
            arrivals += 1
        previous = state
        state, c = raw_step(state, c)
        steps += 1
        assert steps <= 2 * n + 20
        if state in STATES or state == RAW_STOP:
            return state, c, steps, arrivals


def check_source_trajectories():
    """Compare prescribed source trajectories, including R1 and omitted halts."""
    comparisons = halts = raw_steps = arrivals = max_segment = 0
    for n in range(31):
        for m in range(7):
            original = dict.fromkeys(range(8), 0)
            original[1], original[2] = n, m
            state, original, steps, visits = raw_segment(1, original, n)
            reduced = input_configuration(n, m)
            assert state == 4
            assert all(original[r] == reduced[r] for r in WORK)
            assert original[1] == 0 and original[7] == n
            raw_steps += steps
            arrivals += visits
            max_segment = max(max_segment, steps)
            for _ in range(300):
                assert original[1] + original[7] == n
                accelerated = core_step(state, reduced, n)
                target, result, steps, visits = raw_segment(state, original, n)
                comparisons += 1
                raw_steps += steps
                arrivals += visits
                max_segment = max(max_segment, steps)
                if target == RAW_STOP:
                    # Omitting the last edge changes the terminal data only.
                    assert accelerated is None
                    halts += 1
                    break
                assert accelerated is not None
                reduced_state, reduced = accelerated
                assert reduced_state == target
                assert all(result[r] == reduced[r] for r in WORK)
                assert result[1] + result[7] == n
                state, original = target, result
    assert comparisons == 33544 and halts == 182
    return {
        'input_pairs': 217,
        'maximum_accelerated_steps_per_input': 300,
        'comparisons': comparisons,
        'halting_samples': halts,
        'original_instruction_steps': raw_steps,
        'q1_entries_with_R1_n_R7_zero': arrivals,
        'maximum_original_segment': max_segment,
    }


def core_component(initial, n, m):
    """Explore a core component including reverse edges, with budget fixed."""
    boxes = branch_boxes(n, m)[:13]

    def key(c):
        return tuple(c[r] for r in REGS)

    seen = {key(initial)}
    pending = deque([initial])
    terminals = []
    while pending:
        c = pending.popleft()
        direct = semantic_edges(c, n, m).get('core')
        if direct is None:
            terminals.append(c)
        neighbors = [] if direct is None else [direct]
        for box in boxes:
            earlier = box.backward(c)
            if earlier is not None:
                assert semantic_edges(earlier, n, m).get('core') == c
                neighbors.append(earlier)
        for nxt in neighbors:
            assert nxt[T] + nxt[F] == initial[T] + initial[F]
            assert nxt[D] == initial[D]
            ident = key(nxt)
            if ident not in seen:
                seen.add(ident)
                pending.append(nxt)
        assert len(seen) < 200000
    assert len(terminals) == 1
    fuel_zero = [v for v in seen if v[REGS.index(F)] == 0]
    assert len(fuel_zero) <= 1
    if fuel_zero:
        assert fuel_zero[0] == key(terminals[0])
    return len(seen), terminals[0]


def check_slabs():
    """Check actual predecessor components and the boundary cutoff in examples."""
    totals = {'components': 0, 'vertices': 0, 'max_component': 0}
    runtimes = {}
    for n, m in ((0, 0), (0, 1), (1, 1), (3, 2)):
        analysis = source_analysis(n, m)
        runtime = analysis['halt_steps']
        runtimes[f'{n},{m}'] = analysis
        budgets = set(range(13))
        if runtime is not None:
            budgets.update((max(0, runtime - 1), runtime, runtime + 1, runtime + 2))
        for budget in sorted(budgets):
            initial = input_configuration(n, m, budget)
            size, terminal = core_component(initial, n, m)
            assert (terminal[F] == 0) == (runtime is None or budget <= runtime)
            totals['components'] += 1
            totals['vertices'] += size
            totals['max_component'] = max(totals['max_component'], size)
    assert runtimes['0,1']['halt_steps'] == 5
    assert runtimes['0,0'] == {'halt_steps': None, 'cycle_start': 3, 'cycle_length': 3}
    totals['source_halts_or_exact_cycles'] = runtimes
    return totals


def witness(box):
    c = {r: box.lower.get(r, 0) for r in REGS}
    c.update(box.exact)
    assert box.matches(c)
    return c


def edge_kind(box):
    return 'core' if box.name.startswith('core') else box.name


def check_compiler(n, m):
    boxes = branch_boxes(n, m)
    letters = [compile_box(box) for box in boxes]
    assert len(set(letters + [BRIDGE])) == 16
    assert all(t.d != t.e for t in letters)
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
            image = letter.apply(2 * x)
            assert letter.apply(image) == 2 * x
            c, label = decode(x)
            target = semantic_edges(c, n, m)[edge_kind(box)]
            assert image == 1 + 2 * encode(target, label)
            counts['class_pairs'] += 1
    labels = (1, -1, 2, -3, 5, -7, 11, -13, prod(PRIMES), 1 + 2 * prod(BASE_VALUES))
    samples = []
    for box in boxes:
        c = witness(box)
        for label in labels:
            x = encode(c, label)
            assert decode(x) == (c, label)
            samples.append(x)
    samples += [x for x in range(-100, 101) if x]
    # Exercise illegal state codes and inert high layers, independently of witnesses.
    for state_code, layer, fuel in product((0, 1, 2, 3, 7), (0, 1, 2, 5), (0, 1, 3)):
        c = input_configuration(n, m, fuel, layer) | {S: state_code, T: 2}
        samples += [encode(c, 1), encode(c, -3)]
    for x in samples:
        c, label = decode(x)
        assert encode(c, label) == x
        expected = semantic_edges(c, n, m)
        selected = []
        for box, letter in zip(boxes, letters):
            r, d = sparse_class(box)
            sparse_expected = box.matches(c) and all(
                label % PRIME[reg] == 1 for reg in box.exact
            )
            assert ((x - r) % d == 0) == sparse_expected
            counts['sparse_guards'] += 1
            if letter.apply(2 * x) != 2 * x:
                kind = edge_kind(box)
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
    return counts


def main():
    results = {
        'bases': validate_bases(),
        'all_parameter_distinct_slope_pairs': check_all_parameter_slopes(),
        'core_semantic_cases': check_core_table(),
        'source_trajectories': check_source_trajectories(),
        'slabs': check_slabs(),
        'compiler': {
            f'{n},{m}': check_compiler(n, m)
            for n, m in ((0, 0), (0, 1), (1, 1), (3, 2))
        },
        'letter_count': 16,
    }
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
