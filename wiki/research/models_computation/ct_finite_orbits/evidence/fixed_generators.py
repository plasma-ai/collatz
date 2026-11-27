"""Standalone author evidence for the twelve-CT FRACTRAN construction.

Run from the repository root with Python 3.11+:
    python wiki/research/models_computation/ct_finite_orbits/evidence/fixed_generators.py
Only the standard library is used.
The finite checks compare the nine boxes with sequential interpreter semantics,
check FRACTRAN preprocessing and small arithmetic macrosteps, explore predecessor components,
and check literal canonical CTs on signed progression families and residuals.
They supplement the graph/source proofs, not certify their infinite quantifiers.
Run with ordinary or optimized Python. Typical runtime is below one minute.
"""

from __future__ import annotations

import json
from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod

WORK = ('D', 'Y', 'Z', 'W', 'Q', 'U', 'V')
REGS = (*WORK, 'T', 'F', 'L')
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
PRIME = dict(zip(REGS, PRIMES))


def require(condition: bool, message: str) -> None:
    """Fail identically in ordinary and optimized Python."""
    if not condition:
        raise RuntimeError(message)


def compact_bases():
    """Choose CRT roots, increasing by the common modulus until coprime."""
    modulus = prod(PRIMES)
    chosen = []
    for p in PRIMES:
        other = modulus // p
        root = 1 + other * ((-pow(other, -1, p)) % p)
        while any(gcd(root, earlier) != 1 for earlier in chosen):
            root += modulus
        chosen.append(root)
    return tuple(chosen)


BASE_VALUES = compact_bases()
BASE = dict(zip(REGS, BASE_VALUES))


@dataclass(frozen=True)
class Preprocessed:
    """Exact parameters connecting rational FRACTRAN to the nine-rule source."""

    original: tuple[Fraction, ...]
    original_input: int
    P: int
    R: int
    clearing: tuple[Fraction, ...]
    increasing: tuple[Fraction, ...]
    d: int
    numerators: tuple[int, ...]
    sentinel: int
    M: int
    padding: int
    N0: int


def is_prime(n):
    return n >= 2 and all(n % divisor for divisor in range(2, isqrt(n) + 1))


def preprocess_fractran(fractions, n):
    """Compute M,d,N0 effectively from positive rational fractions and n>0.

    Entries can be Fraction values, integers, or integer numerator/denominator
    pairs. Fractions are reduced before choosing fresh primes. The returned
    integers are literal, including the bitmask M; their sizes can be enormous.
    This function neither compiles BASE**M nor runs the counter interpreter.
    An empty source program is allowed and is immediately halting.
    """
    require(isinstance(n, int) and n > 0, 'FRACTRAN input must be a positive integer')
    original = tuple(Fraction(*f) if isinstance(f, (tuple, list)) else Fraction(f)
                     for f in fractions)
    require(all(f > 0 for f in original), 'FRACTRAN fractions must be positive')
    forbidden = (n, *(f.numerator for f in original), *(f.denominator for f in original))
    P = 2
    while True:
        if is_prime(P) and all(value % P for value in forbidden):
            clearing = (Fraction(1, P),) + tuple(P ** i * f for i, f in enumerate(original, 1))
            if all(a < b for a, b in zip(clearing, clearing[1:])):
                break
        P += 1
    R = P + 1
    while not (is_prime(R) and all(value % R for value in forbidden)
               and all(f.denominator % R for f in clearing)):
        R += 1
    increasing = tuple(R * f for f in clearing)
    d = lcm(*(f.denominator for f in increasing))
    numerators = tuple(f.numerator * (d // f.denominator) for f in increasing)
    sentinel = d * (numerators[-1] // d + 1)
    M = sum(1 << (m - d) for m in (*numerators, sentinel))
    padding = d * (M + 1) + 1
    return Preprocessed(original, n, P, R, clearing, increasing, d,
                        numerators, sentinel, M, padding, padding * n)


def fractran_step(program, value):
    """Select the first integral rational product, with a zero-based index."""
    require(value > 0, 'FRACTRAN value must be positive')
    for index, fraction in enumerate(program):
        numerator = value * fraction.numerator
        if numerator % fraction.denominator == 0:
            return index, numerator // fraction.denominator
    return None


@dataclass(frozen=True)
class Box:
    """One guarded translation, with no implicit priority among boxes."""

    name: str
    lower: dict[str, int]
    exact: dict[str, int]
    delta: dict[str, int]

    def matches(self, c):
        return all(c[r] >= t for r, t in self.lower.items()) and all(
            c[r] == t for r, t in self.exact.items()
        )

    def forward(self, c):
        if not self.matches(c):
            return None
        out = {r: c[r] + self.delta.get(r, 0) for r in REGS}
        require(min(out.values()) >= 0, 'box guard permits a negative target')
        return out

    def backward(self, c):
        out = {r: c[r] - self.delta.get(r, 0) for r in REGS}
        if min(out.values()) < 0 or not self.matches(out):
            return None
        return out


def input_configuration(M, d, N, budget=0, layer=0):
    require(
        M >= 2 and d >= 1 and N > M and budget >= 0 and layer >= 0,
        'invalid input configuration parameters',
    )
    out = dict.fromkeys(REGS, 0)
    out.update(D=N - M, Y=M, U=d - 1, F=budget, L=layer)
    return out


def core_step(c, M, d):
    """Sequential interpreter semantics, independent of the boxed table."""
    out = c.copy()
    if c['W'] == 0:
        if c['Y'] >= 2:
            out['D'] += 2
            out['Y'] -= 2
            out['Z'] += 1
            return out
        if c['Y'] == 1:
            if c['V'] > 0:
                out['D'] += 1
                out['Y'] = 0
                return out
            if c['Z'] >= 1:
                if c['Q'] > 0:
                    out['D'] += 1
                    out['Q'] -= 1
                    return out
                if c['Z'] >= 2:
                    out['Z'] -= 1
                    return out
                if c['U'] == d - 1 and c['D'] >= M - 1:
                    out['D'] -= M - 1
                    out['Y'] += M - 1
                    out['Z'] -= 1
                    return out
            return None
    if c['Y'] == 0 and c['Z'] > 0 and c['D'] > 0:
        if c['U'] > 0:
            out['D'] -= 1
            out['W'] += 1
            out['Q'] += 1
            out['U'] -= 1
            out['V'] += 1
            return out
        if c['V'] == d - 1:
            out['D'] -= 1
            out['W'] += 1
            out['Q'] += 2
            out['U'] = d - 1
            out['V'] = 0
            return out
    if c['W'] > 0 and c['Q'] > 0:
        if c['D'] == 0 and c['Z'] > 0:
            out['Y'] += 1
            out['Z'] -= 1
            out['W'] -= 1
            out['Q'] -= 1
            return out
        if c['Z'] == 0:
            out['D'] += 1
            out['W'] -= 1
            out['Q'] -= 1
            return out
    return None


def semantic_edges(c, M, d, N):
    """The full intended oriented graph, including both slab interfaces."""
    out = {}
    if c['F'] > 0:
        target = core_step(c, M, d)
        if target is not None:
            target['T'] += 1
            target['F'] -= 1
            out['core'] = target
    if c['F'] == c['L'] == 0:
        out['turnaround'] = c | {'L': 1}
    initial = input_configuration(M, d, N)
    if c['L'] == 1 and c['T'] == 0 and all(c[r] == initial[r] for r in WORK):
        out['input'] = c | {'L': 0, 'F': c['F'] + 1}
    return out


def branch_boxes(M, d, N):
    """Nine core boxes, one turnaround, and one prescribed-input connector."""
    require(M >= 2 and d >= 1 and N > M, 'invalid box parameters')
    rows = [
        ({'Y': 2}, {'W': 0}, {'D': 2, 'Y': -2, 'Z': 1}),
        ({'V': 1}, {'W': 0, 'Y': 1}, {'D': 1, 'Y': -1}),
        ({'Z': 1, 'D': 1, 'U': 1}, {'Y': 0},
         {'D': -1, 'W': 1, 'Q': 1, 'U': -1, 'V': 1}),
        ({'Z': 1, 'D': 1}, {'Y': 0, 'U': 0, 'V': d - 1},
         {'D': -1, 'W': 1, 'Q': 2, 'U': d - 1, 'V': 1 - d}),
        ({'W': 1, 'Z': 1, 'Q': 1}, {'D': 0},
         {'Y': 1, 'Z': -1, 'W': -1, 'Q': -1}),
        ({'W': 1, 'Q': 1}, {'Z': 0}, {'D': 1, 'W': -1, 'Q': -1}),
        ({'Z': 1, 'Q': 1}, {'W': 0, 'Y': 1, 'V': 0}, {'D': 1, 'Q': -1}),
        ({'Z': 2}, {'W': 0, 'Y': 1, 'V': 0, 'Q': 0}, {'Z': -1}),
        ({'D': M - 1}, {'Q': 0, 'Z': 1, 'Y': 1, 'W': 0, 'V': 0, 'U': d - 1},
         {'D': 1 - M, 'Y': M - 1, 'Z': -1}),
    ]
    out = [
        Box(f'core{i + 1}', lower | {'F': 1}, exact, delta | {'T': 1, 'F': -1})
        for i, (lower, exact, delta) in enumerate(rows)
    ]
    out.append(Box('turnaround', {}, {'F': 0, 'L': 0}, {'L': 1}))
    initial = input_configuration(M, d, N)
    exact = {r: initial[r] for r in (*WORK, 'T')} | {'L': 1}
    out.append(Box('input', {}, exact, {'L': -1, 'F': 1}))
    require(len(out) == 11, 'wrong number of boxes')
    return out


def crt(pairs):
    a, d = 0, 1
    for r, m in pairs:
        require(
            0 <= r < m and gcd(d, m) == 1,
            'noncanonical residue or noncoprime CRT moduli',
        )
        a += d * (((r - a) * pow(d, -1, m)) % m)
        d *= m
        require(0 <= a < d, 'noncanonical CRT residue')
    return a, d


def sparse_class(box):
    pairs = []
    for r in REGS:
        if r in box.exact:
            t = box.exact[r]
            require(t >= box.lower.get(r, 0), 'inconsistent exact/lower guard')
            pairs.append((BASE[r] ** t, PRIME[r] * BASE[r] ** t))
        elif box.lower.get(r, 0):
            pairs.append((0, BASE[r] ** box.lower[r]))
    return crt(pairs)


@dataclass(frozen=True)
class CT:
    """A single canonical class transposition; its source slot is even."""

    a: int
    d: int
    b: int
    e: int

    def __post_init__(self):
        require(
            0 <= self.a < self.d and 0 <= self.b < self.e, 'noncanonical CT residues'
        )
        require((self.a - self.b) % gcd(self.d, self.e), 'CT classes overlap')

    def apply(self, x):
        if (x - self.a) % self.d == 0:
            return self.b + self.e * ((x - self.a) // self.d)
        if (x - self.b) % self.e == 0:
            return self.a + self.d * ((x - self.b) // self.e)
        return x


BRIDGE = CT(0, 2, 1, 2)


def compile_box(box):
    r, d = sparse_class(box)
    num = den = 1
    for reg, change in box.delta.items():
        if change >= 0:
            num *= BASE[reg] ** change
        else:
            require(
                box.exact.get(reg, box.lower.get(reg, 0)) >= -change,
                'guard permits a negative denominator power',
            )
            den *= BASE[reg] ** (-change)
    require(r % den == d % den == 0, 'denominator does not divide the sparse class')
    s, e = (r // den) * num, (d // den) * num
    return CT(2 * r, 2 * d, 1 + 2 * s, 2 * e)


def generators(M, d, N):
    return [compile_box(box) for box in branch_boxes(M, d, N)] + [BRIDGE]


def encode(c, label=1):
    require(
        label and all(label % base for base in BASE_VALUES),
        'label is zero or divisible by a base',
    )
    require(min(c.values()) >= 0, 'negative counter')
    return label * prod(BASE[r] ** c[r] for r in REGS)


def decode(x):
    require(x, 'cannot decode zero')
    counters = {}
    for r in REGS:
        counters[r] = 0
        while x % BASE[r] == 0:
            counters[r] += 1
            x //= BASE[r]
    return counters, x


def validate_bases():
    require(BASE_VALUES == compact_bases(), 'bases differ from their recomputation')
    for r, p in PRIME.items():
        require(all(p % q for q in range(2, p)), 'register modulus is not prime')
        require(BASE[r] > 1 and BASE[r] % p == 0, 'invalid private prime')
        require(
            all(BASE[r] % q == 1 for s, q in PRIME.items() if s != r),
            'base fails a cross residue',
        )
    require(
        all(gcd(a, b) == 1 for a, b in combinations(BASE_VALUES, 2)),
        'bases are not pairwise coprime',
    )
    return {'values': BASE_VALUES, 'coprime_pairs': 45, 'cross_residues': 90}


def check_distinct_for_all_parameters():
    """Each slope pair has a strictly signed coordinate for M>=2 and d>=1."""
    zero = branch_boxes(2, 1, 3)
    vary_M = branch_boxes(3, 1, 4)
    vary_d = branch_boxes(2, 2, 3)
    affine = []
    for a, b, c in zip(zero, vary_M, vary_d):
        intercept = tuple(a.delta.get(r, 0) for r in REGS)
        coef_M = tuple(b.delta.get(r, 0) - a.delta.get(r, 0) for r in REGS)
        coef_d = tuple(c.delta.get(r, 0) - a.delta.get(r, 0) for r in REGS)
        affine.append((intercept, coef_M, coef_d))
    affine.append(((0,) * len(REGS),) * 3)
    count = 0
    for (a, b, c), (x, y, z) in combinations(affine, 2):
        # Coordinates are affine in the nonnegative parameters M-2 and d-1.
        # A strictly signed constant with coefficients of the same weak sign
        # cannot vanish anywhere on that whole parameter quadrant.
        differences = [(ai - xi, bi - yi, ci - zi)
                       for ai, bi, ci, xi, yi, zi in zip(a, b, c, x, y, z)]
        require(
            any(
                (v > 0 and w >= 0 and t >= 0) or (v < 0 and w <= 0 and t <= 0)
                for v, w, t in differences
            ),
            'slope pair has no strictly signed coordinate',
        )
        count += 1
    require(count == 66, 'wrong number of slope pairs')
    return count


def check_core_table():
    count = 0
    for d in (1, 2, 3):
        boxes = branch_boxes(4, d, 5)[:9]
        for values in product(range(4), repeat=7):
            c = dict.fromkeys(REGS, 0) | dict(zip(WORK, values)) | {'F': 1}
            expected = semantic_edges(c, 4, d, 5).get('core')
            selected = [box.forward(c) for box in boxes if box.matches(c)]
            require(len(selected) <= 1, 'overlapping core boxes')
            require(
                selected == ([] if expected is None else [expected]),
                'boxes differ from sequential semantics',
            )
            count += 1
    return count


def check_macros():
    """Exact arithmetic interface checks for halving, skip, scan and reset."""
    count = steps = sentinel_halts = 0
    for d in range(1, 6):
        for M in range(2, 40):
            for N in range(M + 1, M + 5):
                for r in range(M.bit_length()):
                    Y, m = M >> r, d + r
                    q, v = divmod(m * N, d)
                    if Y == 1 and v:
                        continue  # This cannot be a valid always-applicable sentinel.
                    c = dict.fromkeys(REGS, 0)
                    c.update(D=N - Y, Y=Y, Q=q - N, U=d - 1 - v, V=v)
                    accepted = bool(Y % 2 and v == 0)
                    count += 1
                    if accepted and Y == 1:
                        require(core_step(c, M, d) is None, 'sentinel did not halt')
                        sentinel_halts += 1
                        continue
                    next_N = q if accepted else N
                    next_m = d if accepted else m + 1
                    next_Y = M if accepted else Y // 2
                    q1, v1 = divmod(next_m * next_N, d)
                    expected = dict.fromkeys(REGS, 0)
                    expected.update(D=next_N - next_Y, Y=next_Y,
                                    Q=q1 - next_N, U=d - 1 - v1, V=v1)
                    for _ in range(10000):
                        c = core_step(c, M, d)
                        require(c is not None, 'macro halted before its interface')
                        steps += 1
                        if c == expected:
                            break
                    else:
                        raise AssertionError(('macro exceeded finite check bound', M, d, N, m))
    return {'interfaces': count, 'steps': steps, 'sentinel_halts': sentinel_halts}


def key(c):
    return tuple(c[r] for r in REGS)


def core_component(initial, M, d, N):
    boxes = branch_boxes(M, d, N)[:9]
    seen = {key(initial)}
    pending = deque([initial])
    terminals = []
    while pending:
        c = pending.popleft()
        nxt = semantic_edges(c, M, d, N).get('core')
        if nxt is None:
            terminals.append(c)
        neighbors = [] if nxt is None else [nxt]
        for box in boxes:
            previous = box.backward(c)
            if previous is not None:
                require(
                    semantic_edges(previous, M, d, N).get('core') == c,
                    'backward box step is not a core edge',
                )
                neighbors.append(previous)
        for out in neighbors:
            require(
                out['T'] + out['F'] == initial['T'] + initial['F'],
                'elapsed time plus fuel changed',
            )
            require(out['L'] == initial['L'], 'core step changed the layer')
            ident = key(out)
            if ident not in seen:
                seen.add(ident)
                pending.append(out)
        require(len(seen) < 200000, 'component exceeded the finite check bound')
    require(len(terminals) == 1, 'component does not have one terminal')
    fuel_zero = [v for v in seen if v[REGS.index('F')] == 0]
    require(len(fuel_zero) <= 1, 'several fuel-zero vertices')
    if fuel_zero:
        require(
            fuel_zero == [key(terminals[0])], 'fuel-zero vertex is not the terminal'
        )
    return seen, terminals[0]


def source_runtime(M, d, N):
    c = input_configuration(M, d, N)
    for steps in range(10000):
        nxt = core_step(c, M, d)
        if nxt is None:
            return steps
        c = nxt
    raise AssertionError('Expected halting source sample did not halt.')


def check_slabs():
    out = {'components': 0, 'vertices': 0, 'max_component': 0, 'runtimes': {}}
    for M, d, N in ((2, 1, 3), (4, 2, 5), (8, 3, 9)):
        runtime = source_runtime(M, d, N)
        out['runtimes'][f'{M},{d},{N}'] = runtime
        for budget in sorted(set(range(9)) | {runtime - 1, runtime, runtime + 1}):
            initial = input_configuration(M, d, N, budget)
            seen, terminal = core_component(initial, M, d, N)
            require(
                (terminal['F'] == 0) == (budget <= runtime),
                'budget does not decide the terminal fuel',
            )
            out['components'] += 1
            out['vertices'] += len(seen)
            out['max_component'] = max(out['max_component'], len(seen))
    # Arbitrary counter values/layers and elapsed times, not only source starts.
    for i in range(40):
        c = dict.fromkeys(REGS, 0)
        c.update({r: (i * (j + 2) + j) % 3 for j, r in enumerate(WORK)})
        c.update(T=i % 3, F=i % 5, L=i % 3)
        seen, _ = core_component(c, 4, 2, 5)
        out['components'] += 1
        out['vertices'] += len(seen)
        out['max_component'] = max(out['max_component'], len(seen))
    # With d=1,M=6 the first real bit is m=2, so every genuine acceptance doubles N.
    c = input_configuration(6, 1, 7)
    accepted = 0
    for _ in range(100000):
        previous_Y, previous_Z = c['Y'], c['Z']
        c = core_step(c, 6, 1)
        require(c is not None, 'nonhalting sample halted')
        if previous_Y == previous_Z == 1 and c['Y'] == 6 and c['Z'] == 0:
            accepted += 1
            require(c['D'] + c['Y'] == 7 * 2 ** accepted, 'acceptance did not double N')
            if accepted == 7:
                break
    require(accepted == 7, 'too few doubling acceptances')
    out['nonhalting_doubling_acceptances'] = accepted
    return out


def witness(box):
    out = {r: box.lower.get(r, 0) for r in REGS}
    out.update(box.exact)
    require(box.matches(out), 'witness misses its box')
    return out


def kind(box):
    return 'core' if box.name.startswith('core') else box.name


def check_compiler(M, d, N):
    boxes = branch_boxes(M, d, N)
    letters = [compile_box(box) for box in boxes]
    require(len(set(letters + [BRIDGE])) == 12, 'letters are not twelve distinct CTs')
    counts = {'signed_AP_points': 0, 'semantic_sources': 0, 'sparse_guards': 0, 'zero_slots': 0}
    classes = [sparse_class(box) for box in boxes]
    for box, letter, (r, modulus) in zip(boxes, letters, classes):
        for i in (-2, -1, 0, 1, 2):
            x = r + modulus * i
            require(x, 'zero sample point')
            image = letter.apply(2 * x)
            require(letter.apply(image) == 2 * x, 'letter is not an involution')
            c, label = decode(x)
            expected = semantic_edges(c, M, d, N)[kind(box)]
            require(
                image == 1 + 2 * encode(expected, label),
                'letter image differs from semantic edge',
            )
            counts['signed_AP_points'] += 1
    labels = (1, -1, 2, -3, 5, -7, 11, -13, prod(PRIMES), 1 + 2 * prod(BASE_VALUES))
    samples = [encode(witness(box), u) for box in boxes for u in labels]
    samples.extend(x for x in range(-100, 101) if x)
    for layer, fuel, elapsed in product((0, 1, 2, 5), (0, 1, 3), (0, 1, 2, 5)):
        c = input_configuration(M, d, N, fuel, layer) | {'T': elapsed}
        samples.extend((encode(c), encode(c, -3)))
    for x in samples:
        c, u = decode(x)
        require(encode(c, u) == x, 'decode does not invert encode')
        expected = semantic_edges(c, M, d, N)
        selected = []
        for box, letter, (r, modulus) in zip(boxes, letters, classes):
            sparse_match = box.matches(c) and all(u % PRIME[reg] == 1 for reg in box.exact)
            require(
                ((x - r) % modulus == 0) == sparse_match,
                'sparse class differs from box guard',
            )
            counts['sparse_guards'] += 1
            if letter.apply(2 * x) != 2 * x:
                edge = kind(box)
                require(edge in expected, 'letter moves a point with no semantic edge')
                require(
                    BRIDGE.apply(letter.apply(2 * x)) == 2 * encode(expected[edge], u),
                    'bridged image differs from semantic edge',
                )
                selected.append(edge)
        require(len(selected) == len(set(selected)), 'two letters realize one edge')
        require(
            set(selected) <= expected.keys(), 'selected edges exceed semantic edges'
        )
        if u == 1:
            require(
                set(selected) == expected.keys(),
                'unlabelled point misses a semantic edge',
            )
        counts['semantic_sources'] += 1
    for x in (0, 1):
        require(
            all(letter.apply(x) == x for letter in letters), 'letter moves a zero slot'
        )
        require(BRIDGE.apply(x) == 1 - x, 'bridge does not swap 0 and 1')
        counts['zero_slots'] += 1
    return counts



def check_preprocessing():
    """Compare complete halts and bounded nonhalting prefixes at every stage.

    The original steps are compared with entire P-insertion/clearing macros.
    At every transformed microstep the R-scaled and padded runs must choose
    the same fraction. Bitmask checks use only exact integer arithmetic; even
    for the large masks below, there is no literal counter-program scan or CT
    modulus expansion.
    """
    # The last field is a known complete halt length, or None for a nonhalting
    # sample whose first 40 original steps are checked without asserting a halt.
    cases = (
        ('empty', (), 6, 0),
        ('halve', ((1, 2),), 8, 3),
        ('raw_denominator_cancellation', ((6, 10),), 25, 2),
        ('priority_and_cleanup', ((3, 5), (1, 3)), 50, 4),
        ('expansion_then_halt', ((3, 2), (1, 3)), 4, 4),
        ('expansion_cancellation', ((10, 6), (1, 5)), 9, 4),
        ('alternating_contractions', ((2, 3), (3, 4)), 12, 5),
        ('duplicate_rationals', ((1, 2), (2, 4)), 8, 3),
        ('expanding_forever', ((2, 1), (1, 2)), 1, None),
        ('two_cycle', ((3, 2), (2, 3)), 2, None),
        ('reversed_two_cycle', ((2, 3), (3, 2)), 3, None),
        ('clear_and_grow_cycle', ((1, 2), (2, 1)), 1, None),
        ('fixed_point_with_input_factors', ((1, 1),), 30, None),
        ('cancelled_cycle', ((9, 6), (4, 6)), 2, None),
    )
    totals = {'cases': 0, 'complete_halting_cases': 0, 'bounded_prefix_cases': 0,
              'original_steps': 0, 'transformed_steps': 0,
              'bitmask_priority_checks': 0, 'max_M_bits': 0, 'examples': {}}
    for name, source, n, halt_length in cases:
        p = preprocess_fractran(source, n)
        require(is_prime(p.P) and is_prime(p.R) and p.R > p.P, 'invalid fresh primes')
        forbidden = (n, *(f.numerator for f in p.original), *(f.denominator for f in p.original))
        require(
            all(value % p.P for value in forbidden), 'P divides the input or a fraction'
        )
        require(
            p.clearing == (Fraction(1, p.P),) + tuple(
                p.P ** i * f for i, f in enumerate(p.original, 1)),
            'wrong clearing program',
        )
        require(
            all(a < b for a, b in zip(p.clearing, p.clearing[1:])),
            'clearing program not increasing',
        )
        require(
            all(f.denominator % p.R for f in p.clearing),
            'R divides a clearing denominator',
        )
        require(
            p.increasing == tuple(p.R * f for f in p.clearing), 'wrong R-scaled program'
        )
        require(all(f > 1 for f in p.increasing), 'scaled fraction not above one')
        require(
            all(a < b for a, b in zip(p.increasing, p.increasing[1:])),
            'scaled program not increasing',
        )
        require(
            tuple(Fraction(m, p.d) for m in p.numerators) == p.increasing,
            'wrong common-denominator numerators',
        )
        require(
            all(m > p.d for m in p.numerators),
            'numerator not above the common denominator',
        )
        require(
            p.sentinel % p.d == 0 and p.sentinel > p.numerators[-1], 'invalid sentinel'
        )
        positions = tuple(m - p.d for m in (*p.numerators, p.sentinel))
        require(len(set(positions)) == len(positions), 'repeated mask position')
        require(p.M == sum(1 << position for position in positions), 'wrong mask')
        require(p.M.bit_count() == len(positions), 'wrong mask bit count')
        require(p.M.bit_length() == p.sentinel - p.d + 1, 'wrong mask bit length')
        require(
            all((p.M >> position) & 1 for position in positions),
            'mask misses a position',
        )
        require(p.M >= 2 and gcd(p.padding, p.d) == 1, 'invalid mask or padding')
        require(
            p.padding == p.d * (p.M + 1) + 1 and p.N0 == p.padding * n > p.M,
            'wrong padding or padded input',
        )
        initial = input_configuration(p.M, p.d, p.N0)
        require(
            initial['D'] + initial['Y'] == p.N0,
            'input configuration does not encode N0',
        )
        require(
            initial['D'] > 0 and initial['Y'] == p.M and initial['U'] == p.d - 1,
            'wrong input counters',
        )
        require(
            all(initial[r] == 0 for r in ('Z', 'W', 'Q', 'V', 'T', 'F', 'L')),
            'nonzero idle input counter',
        )
        require(divmod(p.d * p.N0, p.d) == (p.N0, 0), 'wrong input quotient')

        def check_mask_priority(value, expected):
            # The mask has exactly these set bits, so checking their numerators
            # is the exact result of scanning the mask without iterating zero bits.
            candidates = (*p.numerators, p.sentinel)
            selected = next(i for i, m in enumerate(candidates) if m * value % p.d == 0)
            if expected is None:
                require(selected == len(p.numerators), 'mask scan missed the sentinel')
            else:
                index, target = expected
                require(selected == index, 'mask scan chose the wrong fraction')
                require(
                    candidates[selected] * value // p.d == target,
                    'mask scan gives the wrong target',
                )
            totals['bitmask_priority_checks'] += 1

        original = clearing = scaled = n
        padded = p.N0
        macrosteps = microsteps = 0
        limit = halt_length + 1 if halt_length is not None else 40
        halted = False
        for _ in range(limit):
            require(
                original == clearing and original % p.P != 0,
                'clearing run left the original run',
            )
            expected = fractran_step(p.original, original)
            if expected is None:
                require(
                    fractran_step(p.clearing, clearing) is None,
                    'clearing run did not halt',
                )
                require(
                    fractran_step(p.increasing, scaled) is None,
                    'scaled run did not halt',
                )
                require(
                    fractran_step(p.increasing, padded) is None,
                    'padded run did not halt',
                )
                check_mask_priority(padded, None)
                # The always-integral highest bit is exactly a terminal source
                # interface, regardless of the large and varying D,Q values.
                q, remainder = divmod(p.sentinel * padded, p.d)
                terminal = dict.fromkeys(REGS, 0)
                terminal.update(D=padded - 1, Y=1, Q=q - padded, U=p.d - 1)
                require(
                    remainder == 0 and p.M >> (p.sentinel - p.d) == 1,
                    'sentinel is not the top integral bit',
                )
                require(
                    core_step(terminal, p.M, p.d) is None,
                    'terminal interface did not halt',
                )
                halted = True
                break
            old_index, next_original = expected
            # The inserted instruction has index i+1 and inserts i+1 powers
            # of P; the leading fraction, index zero, clears them one at a time.
            sequence = (old_index + 1,) + (0,) * (old_index + 1)
            for instruction in sequence:
                c_next = fractran_step(p.clearing, clearing)
                r_next = fractran_step(p.increasing, scaled)
                pad_next = fractran_step(p.increasing, padded)
                require(
                    c_next is not None and r_next is not None and pad_next is not None,
                    'transformed run halted early',
                )
                require(
                    c_next[0] == r_next[0] == pad_next[0] == instruction,
                    'transformed runs chose different fractions',
                )
                check_mask_priority(padded, pad_next)
                clearing = c_next[1]
                microsteps += 1
                require(
                    r_next[1] == p.R ** microsteps * clearing, 'wrong R-scaled value'
                )
                require(pad_next[1] == p.padding * r_next[1], 'wrong padded value')
                require(
                    r_next[1] > scaled and pad_next[1] > padded > p.M,
                    'transformed values did not increase',
                )
                scaled, padded = r_next[1], pad_next[1]
            original = next_original
            macrosteps += 1
            require(clearing == original, 'clearing macro missed the original step')
        if halt_length is None:
            require(not halted and macrosteps == 40, 'nonhalting sample halted')
            totals['bounded_prefix_cases'] += 1
        else:
            require(halted and macrosteps == halt_length, 'wrong halt length')
            totals['complete_halting_cases'] += 1
        totals['cases'] += 1
        totals['original_steps'] += macrosteps
        totals['transformed_steps'] += microsteps
        totals['max_M_bits'] = max(totals['max_M_bits'], p.M.bit_length())
        totals['examples'][name] = {
            'P': p.P, 'R': p.R, 'd': p.d, 'M_bits': p.M.bit_length(),
            'N0_bits': p.N0.bit_length(), 'original_steps': macrosteps,
            'transformed_steps': microsteps, 'halted': halted,
        }
    return totals


def main():
    result = {
        'bases': validate_bases(),
        'FRACTRAN_preprocessing': check_preprocessing(),
        'all_parameter_distinct_slope_pairs': check_distinct_for_all_parameters(),
        'sequential_semantic_cases': check_core_table(),
        'macro_interfaces': check_macros(),
        'finite_slabs': check_slabs(),
        'literal_CT_checks': {
            f'{M},{d},{N}': check_compiler(M, d, N)
            for M, d, N in ((2, 1, 3), (4, 2, 5), (6, 1, 7), (5, 3, 8))
        },
        'individual_CT_count': 12,
    }
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
