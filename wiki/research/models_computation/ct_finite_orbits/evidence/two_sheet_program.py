"""Exact author checks for the three-CT, two-sheet arithmetic program.

The repository Python environment supplies tools.Checker and evidence_parser;
the mathematical code otherwise uses only the standard library. Runtime is
normally a few seconds. Global AP identities and congruence checks verify the
branch transcription. Finite checks compare complete helper components for
signed residuals in [-31,31] and budgets 0 through 10, gate parameters and
complement points in [-1000,1000], and positive continuation witnesses. All
arithmetic uses exact integers and fractions. These checks do not establish
universality or eventual halting. Failures remain active under Python -O.

Commands from the repository root:
    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/two_sheet_program.py
    uv run --no-sync python -O wiki/research/models_computation/ct_finite_orbits/evidence/two_sheet_program.py
"""

from __future__ import annotations

from collections import deque
from dataclasses import dataclass
from fractions import Fraction
from math import gcd

from tools import Checker, evidence_parser


def require(condition: object, detail: object) -> None:
    """Fail an exact obligation without relying on removable assertions."""
    if not condition:
        raise AssertionError(detail)


@dataclass(frozen=True)
class CT:
    """One canonical class transposition with disjoint supporting classes."""

    r: int
    m: int
    s: int
    n: int

    def __post_init__(self) -> None:
        """Check canonical residues and disjoint supports."""
        require(0 <= self.r < self.m and 0 <= self.s < self.n, self)
        require((self.r - self.s) % gcd(self.m, self.n), self)

    def act(self, value: int) -> int:
        """Apply the literal transposition to one signed integer."""
        if (value - self.r) % self.m == 0:
            return self.s + self.n * ((value - self.r) // self.m)
        if (value - self.s) % self.n == 0:
            return self.r + self.m * ((value - self.s) // self.n)
        return value


A = CT(0, 4, 1, 10)
B = CT(0, 7, 1, 7)
C = CT(2, 44, 48, 495)
ROWS = (
    (0, 19, 44, 1, 647, 1485),
    (0, 41, 44, 0, 463, 495),
    (1, 29, 132, 1, 329, 1485),
    (1, 95, 132, 0, 357, 495),
)


def in_support(value: int) -> bool:
    """Recognize the invariant union of the two B classes."""
    return value % 7 in (0, 1)


def index_word(index: int) -> tuple[int, int]:
    """Decode the sheet and word of a contracted B-pair."""
    if index % 2 == 0:
        return 0, index // 2
    return 1, (3 * index + 1) // 2


def word_index(state: int, word: int) -> int:
    """Encode a word in its sheet's B-pair chart."""
    require(state in (0, 1), state)
    if state == 0:
        return 2 * word
    require(word % 3 == 2, (state, word))
    return (2 * word - 1) // 3


def normalize(word: int) -> int:
    """Replace all factors two by five at a five-free chain endpoint."""
    require(word != 0 and word % 5, ('not a 5-free word', word))
    while word % 2 == 0:
        word = word // 2 * 5
    return word


def canonical(state: int, word: int) -> tuple[int, int]:
    """Return the sheet and unique odd endpoint of a nonzero helper chain."""
    require(word != 0, (state, word))
    while word % 2 == 0:
        word = word // 2 * 5
    return state, word


def component_key(value: int) -> tuple[int, int]:
    """Contract a signed integer in S to its helper-component label."""
    require(in_support(value), value)
    index = (value - value % 7) // 7
    state, word = index_word(index)
    return (0, 0) if word == 0 else canonical(state, word)


def component_formula(state: int, word: int) -> set[int]:
    """Construct the entire finite helper component from its exponent budget."""
    if word == 0:
        require(state == 0, state)
        return {0, 1}
    residual = word
    count = 0
    for prime in (2, 5):
        while residual % prime == 0:
            residual //= prime
            count += 1
    vertices = set()
    for j in range(count + 1):
        intermediate = residual * 2**j * 5 ** (count - j)
        index = word_index(state, intermediate)
        vertices.update((7 * index, 7 * index + 1))
    return vertices


def orbit(start: int, generators: tuple[CT, ...], limit: int = 10000) -> set[int]:
    """Explore a complete finite orbit, failing if the safety limit is exhausted."""
    seen = {start}
    queue = deque((start,))
    while queue:
        value = queue.popleft()
        for generator in generators:
            image = generator.act(value)
            if image not in seen:
                seen.add(image)
                require(len(seen) <= limit, ('orbit limit', start, limit))
                queue.append(image)
    return seen


def step(state: int, word: int) -> tuple[int, int] | None:
    """Apply the guarded program table, checking uniqueness of its branch."""
    found = []
    for src, a, d, dst, b, e in ROWS:
        if src == state and (word - a) % d == 0:
            found.append((dst, normalize(b + e * ((word - a) // d))))
    require(len(found) <= 1, ('overlapping guards', state, word))
    return found[0] if found else None


def check_global_identities() -> None:
    """Check the affine identities and complete congruence routing."""
    require((A.r + A.s - 1) % 7 == 0 and (A.m + A.n) % 7 == 0, 'A support invariant')
    require((C.r + C.s - 1) % 7 == 0 and (C.m + C.n) % 7 == 0, 'C support invariant')
    for a, d in ((A.r, A.m), (A.s, A.n)):
        require((C.r - a) % gcd(C.m, d), 'C source meets A')
    # These two evaluations determine each integer-affine family globally.
    for z in (0, 1):
        require(A.act(7 * (4 * z)) == 7 * (10 * z) + 1, 'A even sheet')
        require(A.act(7 * (1 + 4 * z) + 1) == 7 * (3 + 10 * z), 'A odd sheet')
        require(C.act(7 * (38 + 44 * z)) == 7 * (431 + 495 * z) + 1, 'C first route')
        require(C.act(7 * (19 + 44 * z) + 1) == 7 * (219 + 495 * z), 'C second route')
    for residue in range(7):
        left = A.r + A.m * residue
        right = A.s + A.n * residue
        require(in_support(left) == in_support(right), ('A reflection', residue))
        require(in_support(left) == (residue in (0, 2)), ('A routing', residue))
        left = C.r + C.m * residue
        right = C.s + C.n * residue
        require(in_support(left) == in_support(right), ('C reflection', residue))
        require(in_support(left) == (residue in (3, 6)), ('C routing', residue))
    require((431 - 219) % 495, 'overlapping target index classes')
    for src, a, d, dst, b, e in ROWS:
        require(a % 2 == 1 and d % 2 == 0, 'source is not odd')
        require(b % 5 and e % 5 == 0, 'target is not 5-free')
        if src == 1:
            require(a % 3 == 2 and d % 3 == 0, 'source chart')
        if dst == 1:
            require(b % 3 == 2 and e % 3 == 0, 'target chart')
        slope = Fraction(e, d)
        intercept = b - slope * a
        require(slope >= Fraction(15, 4) and abs(intercept) < 6, 'growth formula')
        for t in (0, 1):
            word = a + d * t
            index = word_index(src, word)
            point = 7 * index + (0 if src == 0 else 1)
            target = C.act(point)
            target_index = (target - target % 7) // 7
            require(
                index_word(target_index) == (dst, b + e * t), ('row identity', src, t)
            )
    print(
        'PASS: global affine identities, complete routing, unique ports, and growth constants'
    )


def check_helper_components() -> None:
    """Compare the helper dictionary and gate ports on complete signed chains."""
    count = 0
    for state in (0, 1):
        for residual in range(-31, 32):
            if gcd(residual, 10) != 1:
                continue
            for budget in range(11):
                word = residual * 5**budget
                if state == 1 and word % 3 != 2:
                    continue
                expected = component_formula(state, word)
                actual = orbit(next(iter(expected)), (A, B))
                require(actual == expected, ('helper component', state, word))
                require(len(actual) == 2 * (budget + 1), 'fiber size')
                require(
                    {component_key(value) for value in actual} == {(state, word)},
                    'quotient key',
                )
                sources = [value for value in actual if (value - C.r) % C.m == 0]
                targets = [value for value in actual if (value - C.s) % C.n == 0]
                require(len(sources) <= 1 and len(targets) <= 1, 'multiple ports')
                expected_next = step(state, word)
                actual_next = component_key(C.act(sources[0])) if sources else None
                require(actual_next == expected_next, ('quotient step', state, word))
                count += 1
    require(orbit(0, (A, B, C)) == {0, 1}, 'zero exception')
    print(f'PASS: {count} complete signed helper components and their gate ports')


def check_gate_edges_and_complement() -> None:
    """Compare signed gate edges and complete components outside the encoding."""
    count = 0
    for parameter in range(-1000, 1001):
        left = C.r + C.m * parameter
        right = C.s + C.n * parameter
        require(C.act(left) == right and C.act(right) == left, 'gate inverse')
        if in_support(left):
            start = component_key(left)
            end = component_key(right)
            require(step(*start) == end, ('signed gate', parameter, start, end))
            count += 1
        else:
            actual = orbit(left, (A, B, C))
            require(
                len(actual) <= 4 and all(not in_support(v) for v in actual),
                'outside gate',
            )
    for value in range(-1000, 1001):
        if not in_support(value):
            require(len(orbit(value, (A, B, C))) <= 4, ('outside point', value))
    print(f'PASS: {count} signed internal gate edges and finite complement samples')


def check_continuations() -> None:
    """Find positive continuation witnesses and compare the raw loop actions."""
    witnesses = {}
    for row, (src, a, d, dst, _b, _e) in enumerate(ROWS):
        for t in range(20000):
            word = a + d * t
            nxt = step(src, word)
            if nxt is None:
                raise AssertionError((row, t))
            require(nxt[0] == dst, (row, t))
            if step(*nxt) is not None:
                witnesses[row] = ((src, word), nxt, step(*nxt))
                break
        require(row in witnesses, ('no positive continuation found', row))
    for row, witness in witnesses.items():
        print(f'continued row {row}: {witness}')
    # This compares the two actual raw self-loop formulas, not a constant unrelated to them.
    loops = [row for row in ROWS if row[0] == row[3]]
    affine = [
        (Fraction(row[5], row[2]), Fraction(row[4]) - Fraction(row[5], row[2]) * row[1])
        for row in loops
    ]
    (a, b), (c, d) = affine
    require(a * d + b != c * b + d, 'commuting affine loop actions')
    print(
        'PASS: all four control transitions continue; the raw loop actions do not commute'
    )


def check_delimiter_attempt() -> None:
    """Check run conversion and the distinguishing-delimiter counterexample."""

    def encoded(history: int, tail: int) -> int:
        return 25**history * tail + (25**history - 1) // 3

    for t in range(20):
        tail = 11 + 20 * t
        for original in (tail, 4 * tail + 3):
            cofactor = (3 * original + 1) // 2
            require(
                original % 4 == 3 and gcd(cofactor, 10) == 1,
                'invalid delimiter fixture',
            )
            for history in range(6):
                word = 4**history * cofactor
                shifted = normalize(word)
                require(
                    (2 * shifted - 1) // 3 == encoded(history, original),
                    'run chart conversion',
                )
        at_zero = encoded(0, 4 * tail + 3)
        require((at_zero - 3) // 4 == tail, 'forced zero-history gate')
        at_one = encoded(1, 4 * tail + 3)
        actual = (at_one - 3) // 4
        desired = encoded(1, tail)
        require(actual - desired == 12, 'delimiter failure was not reproduced')
    require(
        (1183 - 3) // 4 == 295 and encoded(1, 11) == 283, 'displayed delimiter witness'
    )
    print(
        'PASS: exact run conversion; valid delimiter3 fixtures fail the forced gate by12'
    )


def main() -> int:
    """Run every exact check and report success through the shared harness."""
    checker = Checker()
    for name, run in (
        ('global identities, routing, ports, and growth', check_global_identities),
        ('complete signed helper components', check_helper_components),
        ('signed gate edges and finite complement', check_gate_edges_and_complement),
        ('continued control transitions and affine actions', check_continuations),
        ('run conversion and delimiter counterexample', check_delimiter_attempt),
    ):
        run()
        checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    evidence_parser(__doc__, quick=False).parse_args()
    raise SystemExit(main())
