"""Run finite exact author checks for the 26-generator construction.

From the repository root:
    python wiki/research/models_computation/ct_finite_orbits/evidence/fixed_generators.py

Requires Python 3.11+ and only the standard library; normally takes seconds.
Checks cover the original U19 instruction table against the compressed macros,
the return ranking and conserved registers, 98,415 bounded wrapper starts,
a 10,000-step nonhalting example prefix, and exact sparse-guard/CT arithmetic.
Signed residual labels, zero payloads and unused state residues are included.

The universal source theorem is an explicit external premise. Finite checks
corroborate the reduction; they neither establish universality nor prove its
infinite-time conclusions. This is author evidence, not independent review.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from itertools import product
from math import gcd, prod

if not __debug__:
    raise RuntimeError('Run these checks without assertion disabling.')

WORK = (0, 1, 2, 4, 5, 6, 7)
F, N, H = 8, 9, 10
REGS = WORK + (F, N)
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23)
BASE_VALUES = (
    111546436,
    74364291,
    44618575,
    127481641,
    81124681,
    102965941,
    39369331,
    58708651,
    29099071,
)
BASE = dict(zip(REGS, BASE_VALUES))
PRIME = dict(zip(REGS, PRIMES))
CLOCK = 1 + prod(BASE_VALUES)
ANCHORS = (1, 4, 7, 18)
STOP, RESET = 0, -1
CLEARED = (0, 2, 4, 5, 6)
STATES = ANCHORS + (STOP, RESET)
INDEX = {state: i for i, state in enumerate(STATES)}
M = 16

# D: zero target, positive target, decrement only on positive branch.
# I: increment then go to target. T: zero target, positive target, no update.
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
    32: ('D', 4, STOP, 1),
}


@dataclass
class Box:
    """One counter branch with exact values, lower bounds and additive changes."""

    source: int
    target: int
    lower: dict
    exact: dict
    delta: dict

    def matches(self, c):
        return all(c[k] >= v for k, v in self.lower.items()) and all(
            c[k] == v for k, v in self.exact.items()
        )


# Conditions and changes are with respect to the source register vector.
MACROS = [
    Box(1, 4, {}, {1: 0}, {6: 1}),
    Box(1, 1, {1: 1}, {}, {1: -1, 7: 1}),
    Box(4, 7, {}, {5: 0}, {}),
    Box(4, 4, {5: 1}, {}, {5: -1, 6: 1}),
    Box(7, 4, {}, {6: 0}, {}),
    Box(7, 1, {6: 1}, {6: 1, 7: 0}, {5: 1, 6: -1}),
    Box(7, 18, {6: 2}, {4: 0, 7: 0}, {6: -1}),
    Box(7, 1, {4: 1, 6: 2}, {7: 0}, {4: -1, 5: 1, 6: -1}),
    Box(7, 7, {6: 1, 7: 1}, {}, {1: 1, 5: 1, 6: -1, 7: -1}),
    Box(18, 1, {}, {2: 0, 5: 0}, {}),
    Box(18, STOP, {2: 1}, {4: 0, 5: 0}, {2: -1}),
    Box(18, 1, {2: 1, 4: 1}, {5: 0}, {2: -1, 4: -1}),
    Box(18, STOP, {5: 1}, {4: 0, 5: 1}, {0: 1, 2: 1, 5: -1}),
    Box(18, 1, {4: 1, 5: 1}, {5: 1}, {0: 1, 2: 1, 4: -1, 5: -1}),
    Box(18, 1, {5: 2}, {0: 0, 5: 2}, {4: 1, 5: -2}),
    Box(18, 1, {0: 1, 5: 2}, {5: 2}, {0: -1, 5: -2}),
    Box(18, 18, {5: 3}, {}, {4: 1, 5: -3}),
]


def raw_step(state, c):
    if state == STOP:
        return None
    out = c.copy()
    kind, r, *targets = RAW_U19[state]
    if kind == 'I':
        out[r] += 1
        target = targets[0]
    elif out[r] == 0:
        target = targets[0]
    else:
        target = targets[1]
        if kind == 'D':
            out[r] -= 1
    return target, out


def raw_macro(state, c):
    """Execute original U19 instructions, independently of the macro table."""
    assert state in ANCHORS
    out = raw_step(state, c)
    steps = 1
    while out[0] != STOP and out[0] not in ANCHORS:
        out = raw_step(*out)
        steps += 1
        assert steps <= 20
    return (*out, steps)


def wrapper_step(state, c, n, m):
    """Intended semantics, independently of the box/CT representations."""
    if state == STOP:
        return None
    out = c.copy()
    if state in ANCHORS:
        if state == 4 and out[5] == out[6] == 0:
            return None
        monitored = state == 1 and out[1] == 0
        if monitored and out[F] == 0:
            target = RESET
        else:
            target, out, _ = raw_macro(state, out)
            if monitored:
                out[F] -= 1
                out[N] += 1
    elif state == RESET:
        positive = next((r for r in CLEARED if out[r] > 0), None)
        if positive is not None:
            out[positive] -= 1
            target = RESET
        elif out[N] > 0:
            out[N] -= 1
            out[F] += 1
            target = RESET
        elif out[1] == 0 and out[7] == n:
            out[7] -= n
            out[1] += n
            out[2] += m
            out[F] += 1
            target = 1
        else:
            return None
    else:
        raise AssertionError(state)
    out[H] += 1
    assert all(v >= 0 for v in out.values())
    return target, out


def wrapper_boxes(n, m):
    assert n >= 0 and m >= 0
    out = [Box(1, RESET, {}, {F: 0, 1: 0}, {})]
    for b in MACROS:
        lower, exact, delta = b.lower.copy(), b.exact.copy(), b.delta.copy()
        if b.source == 4 and b.target == 7:
            lower[6] = 1
        if b.source == 1 and exact.get(1) == 0:
            lower[F] = 1
            delta.update({F: -1, N: 1})
        out.append(Box(b.source, b.target, lower, exact, delta))
    earlier = {}
    for r in CLEARED:
        out.append(Box(RESET, RESET, {r: 1}, earlier.copy(), {r: -1}))
        earlier[r] = 0
    out.append(Box(RESET, RESET, {N: 1}, earlier.copy(), {N: -1, F: 1}))
    out.append(
        Box(RESET, 1, {}, earlier | {N: 0, 1: 0, 7: n}, {7: -n, 1: n, 2: m, F: 1})
    )
    assert len(out) == 25
    return out


def crt(pairs):
    r, d = 0, 1
    for a, b in pairs:
        assert 0 <= a < b and gcd(d, b) == 1
        r += d * (((a - r) * pow(d, -1, b)) % b)
        d *= b
        assert 0 <= r < d
    return r, d


def sparse_class(box):
    """Return the single CRT residue class implementing a sparse box guard."""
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
    """The canonical order-preserving swap of two disjoint residue classes."""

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


def code(state, payload, side=0):
    return 2 * INDEX[state] + side + M * payload


def compile_box(box):
    """Compile one clocked branch to an individual class transposition."""
    r, d = sparse_class(box)
    numerator = CLOCK
    denominator = 1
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
    return CT(code(box.source, r), M * d, code(box.target, r2, 1), M * d2)


def encode(c, label=1):
    """Encode counters and a nonzero signed residual label as one integer."""
    assert label and all(label % b for b in BASE_VALUES) and label % CLOCK
    return label * CLOCK ** c[H] * prod(BASE[r] ** c[r] for r in REGS)


def decode(x):
    """Extract maximal powers of the pairwise coprime bases and clock base."""
    assert x
    out = {}
    for r in REGS:
        out[r] = 0
        while x % BASE[r] == 0:
            out[r] += 1
            x //= BASE[r]
    out[H] = 0
    while x % CLOCK == 0:
        out[H] += 1
        x //= CLOCK
    return out, x


def validate_bases():
    checks = 0
    assert len(BASE_VALUES) == len(REGS) == 9
    for i, a in enumerate(BASE_VALUES):
        assert a % PRIMES[i] == 0
        assert CLOCK % a == 1
        checks += 2
        for j, b in enumerate(BASE_VALUES):
            if i != j:
                assert a % PRIMES[j] == 1
                assert gcd(a, b) == 1
                checks += 2
    return checks


def return_rank(state, c):
    """Lexicographic rank for the states outside q1 and Stop."""
    if state == 4:
        return 1, c[7], c[5] + 1
    if state == 7:
        return 1, c[7], c[5] + 2 if c[6] == 0 else 0
    assert state == 18
    return 0, c[5], 0


def check_macro_semantics():
    checks = rank_checks = invariant_checks = 0
    max_steps = 0
    for values in product(range(4), repeat=len(WORK)):
        c = dict(zip(WORK, values))
        for state in ANCHORS:
            matches = [b for b in MACROS if b.source == state and b.matches(c)]
            assert len(matches) == 1
            b = matches[0]
            target, expected, steps = raw_macro(state, c)
            result = {r: c[r] + b.delta.get(r, 0) for r in WORK}
            assert b.target == target and result == expected
            assert result[1] + result[7] == c[1] + c[7]
            invariant_checks += 1
            blocked = state == 4 and c[5] == c[6] == 0
            if not blocked and state in (4, 7, 18) and target in (4, 7, 18):
                assert return_rank(target, result) < return_rank(state, c)
                rank_checks += 1
            if state == 1 and c[1] > 0:
                assert target == 1 and result[1] == c[1] - 1
                rank_checks += 1
            max_steps = max(max_steps, steps)
            checks += 1
    # Independently certify that nonanchor controls form a DAG by peeling sinks.
    remaining = set(RAW_U19) - set(ANCHORS)
    removed = []
    while remaining:
        ready = [s for s in remaining if not (set(RAW_U19[s][2:]) & remaining)]
        assert ready
        removed.extend(sorted(ready))
        remaining.difference_update(ready)
    return {
        'cases': checks,
        'invariant_checks': invariant_checks,
        'strict_rank_checks': rank_checks,
        'max_raw_steps': max_steps,
        'sink_order': removed,
    }


def check_wrapper():
    """Check finite examples using the independently written register semantics."""
    source = {r: 0 for r in REGS + (H,)}
    source[2] = 1
    state = 1
    source_steps = 0
    while state != STOP:
        assert source_steps < 100
        state, source, _ = raw_macro(state, source)
        source_steps += 1
    assert source_steps == 8

    checked = longest = 0
    for values in product(range(3), repeat=len(REGS)):
        initial = dict(zip(REGS, values)) | {H: 0}
        for state in ANCHORS + (RESET,):
            current = state, initial
            for steps in range(1000):
                nxt = wrapper_step(*current, 0, 1)
                if nxt is None:
                    break
                current = nxt
            else:
                raise AssertionError(('unterminated bounded sample', state, initial))
            checked += 1
            longest = max(longest, steps)
    assert checked == 98415

    current = RESET, {r: 0 for r in REGS + (H,)}
    budgets = []
    for _ in range(10000):
        state, _ = current
        nxt = wrapper_step(*current, 0, 0)
        assert nxt is not None
        if state == RESET and nxt[0] == 1:
            loaded = nxt[1]
            assert all(loaded[r] == 0 for r in WORK + (N,))
            budgets.append(loaded[F])
        current = nxt
    assert budgets == list(range(1, 64))
    return {
        'halting_source_macro_steps': source_steps,
        'arbitrary_starts': checked,
        'longest_checked_run': longest,
        'nonhalting_prefix_steps': 10000,
        'consecutive_clean_budgets': len(budgets),
    }


def witness(box):
    c = {r: max(box.lower.get(r, 0), 0) for r in REGS}
    c.update(box.exact)
    c[H] = 0
    assert box.matches(c)
    return c


def check_compiler(n, m):
    """Check signed arithmetic, honest-label completeness and partial-label soundness."""
    boxes = wrapper_boxes(n, m)
    letters = [compile_box(b) for b in boxes]
    assert len(set(letters + [BRIDGE])) == 26
    assert all(t.d != t.e for t in letters)
    by_state = {
        s: [(b, t) for b, t in zip(boxes, letters) if b.source == s] for s in STATES
    }
    counts = {'class_pairs': 0, 'semantic': 0, 'guard': 0, 'exceptional': 0}
    for box, letter in zip(boxes, letters):
        r, d = sparse_class(box)
        for k in (-2, -1, 0, 1, 2):
            source = code(box.source, r + d * k)
            image = letter.apply(source)
            assert letter.apply(image) == source
            x = r + d * k
            if x:
                c, label = decode(x)
                expected = wrapper_step(box.source, c, n, m)
                assert expected is not None
                target, target_c = expected
                assert image == code(target, encode(target_c, label), 1)
            counts['class_pairs'] += 1
        c = witness(box)
        for label in (1, -1, 2, -3, 1 + 2 * prod(BASE_VALUES)):
            x = encode(c, label)
            cc, u = decode(x)
            assert cc == c and u == label
            for branch, _ in by_state[box.source]:
                rr, dd = sparse_class(branch)
                sparse_expected = branch.matches(c) and all(
                    label % PRIME[reg] == 1 for reg in branch.exact
                )
                assert ((x - rr) % dd == 0) == sparse_expected
                counts['guard'] += 1
            hits = [
                (b, t)
                for b, t in by_state[box.source]
                if t.apply(code(box.source, x)) != code(box.source, x)
            ]
            assert len(hits) <= 1
            expected = wrapper_step(box.source, c, n, m)
            if hits:
                _, hit = hits[0]
                target, target_c = expected
                result = BRIDGE.apply(hit.apply(code(box.source, x)))
                assert result == code(target, encode(target_c, label))
            if label == 1:
                assert len(hits) == (expected is not None)
            counts['semantic'] += 1
    # Arbitrary signed payloads are tested as decoded configurations, not assumed valid.
    for x in range(-80, 81):
        if x == 0:
            continue
        c, label = decode(x)
        assert encode(c, label) == x
        for state in STATES:
            source = code(state, x)
            hits = [(b, t) for b, t in by_state[state] if t.apply(source) != source]
            assert len(hits) <= 1
            expected = wrapper_step(state, c, n, m)
            if hits:
                target, target_c = expected
                assert BRIDGE.apply(hits[0][1].apply(source)) == code(
                    target, encode(target_c, label)
                )
            if label == 1:
                assert len(hits) == (expected is not None)
            counts['semantic'] += 1
    zero_codes = {code(s, 0, side) for s in STATES for side in (0, 1)}
    for z in zero_codes:
        assert all(t.apply(z) in zero_codes for t in letters + [BRIDGE])
        counts['exceptional'] += 1
    for residue in range(2 * len(STATES), M):
        for x in (-2, -1, 0, 1, 2):
            z = residue + M * x
            assert all(t.apply(z) == z for t in letters)
            assert BRIDGE.apply(z) in (z - 1, z + 1)
            assert BRIDGE.apply(BRIDGE.apply(z)) == z
            counts['exceptional'] += 1
    return counts


def main():
    """Run exact finite checks and print their coverage counts."""
    results = {
        'base_checks': validate_bases(),
        'macro_checks': check_macro_semantics(),
        'wrapper_checks': check_wrapper(),
    }
    results['compiler_checks'] = {
        f'{n},{m}': check_compiler(n, m) for n, m in ((0, 0), (0, 1), (1, 1), (3, 2))
    }
    results['letter_count'] = 26
    results['clock'] = CLOCK
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
