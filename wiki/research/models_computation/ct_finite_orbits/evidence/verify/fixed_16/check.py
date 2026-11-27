# evidence: entry
"""Independent exact checks for the sixteen-transposition reduction.

Run from the repository root:
  uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/verify/fixed_16/check.py
The same command with python -O must give the same verdict. Runtime is a few
seconds. Python integers and Fraction are exact; only the shared reporting
helpers are imported. All mathematical inputs are embedded below. No file,
network response, cached result, or author implementation is read.

Coverage: symbolic enumeration of every source path between the four retained
states; symbolic affine-in-n acceleration; the numerical base certificate;
finite arithmetic/CRT and signed-residual attacks; and every partial map on
three objects, at budgets 0..6, for the budget interfaces. The latter finite
legs do not replace the general arguments in report.md. Universality is an
external assumption, not a computational conclusion. --quick has full coverage.
--inject-defect supplies negative controls and must exit nonzero.
"""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations, product
from math import gcd, prod

from tools import Checker, evidence_parser

# Independently transcribed from Figure 6, printed p. 294 of Korec (1996).
# Each entry is (operation, register, zero/sole successor, positive successor).
SOURCE = {
    1: ('d', 1, 6, 3),
    3: ('p', 7, 1, None),
    4: ('d', 5, 7, 6),
    6: ('p', 6, 4, None),
    7: ('d', 6, 4, 9),
    9: ('p', 5, 10, None),
    10: ('d', 7, 13, 12),
    12: ('p', 1, 7, None),
    13: ('z', 6, 1, 14),
    14: ('d', 4, 16, 1),
    16: ('d', 5, 23, 18),
    18: ('d', 5, 27, 20),
    20: ('d', 5, 30, 22),
    22: ('p', 4, 16, None),
    23: ('d', 0, 1, 32),
    27: ('d', 2, 1, 32),
    30: ('p', 0, 31, None),
    31: ('p', 2, 32, None),
    32: ('d', 4, 0, 1),
}
REGS = (0, 1, 2, 4, 5, 6, 7)
WORK = (0, 2, 4, 5, 6, 7)
KEPT = (1, 4, 7, 18)
PRIMES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29)
BASES = (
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
COUNTERS = (0, 2, 4, 5, 6, 7, 'T', 'F', 'L', 'S')


def need(condition: bool, message: str) -> None:
    """Enforce an obligation, including under optimized Python."""
    if not condition:
        raise ValueError(message)


@dataclass(frozen=True)
class Branch:
    """An interval guard and an additive translation between control states."""

    start: int
    end: int
    box: tuple
    delta: tuple


def box_of(registers: tuple, exact: dict, lower: dict) -> tuple:
    """Normalize a conjunction of counter guards to intervals."""
    return tuple(
        (exact[r], exact[r]) if r in exact else (lower.get(r, 0), None)
        for r in registers
    )


def branch(
    start: int,
    end: int,
    exact: dict,
    lower: dict,
    changes: dict,
    registers: tuple = REGS,
) -> Branch:
    """Construct one normalized expected branch."""
    return Branch(
        start,
        end,
        box_of(registers, exact, lower),
        tuple(changes.get(r, 0) for r in registers),
    )


def source_paths(source: dict) -> set[Branch]:
    """Interval symbolic execution; no sampling of register values."""
    result = set()

    def walk(start: int, state: int, box: tuple, delta: tuple, visited: tuple) -> None:
        if visited and (state == 0 or state in KEPT):
            result.add(Branch(start, state, box, delta))
            return
        need(state not in visited, 'uncut source cycle')
        op, reg, zero, positive = source[state]
        j = REGS.index(reg)
        if op == 'p':
            changed = list(delta)
            changed[j] += 1
            walk(start, zero, box, tuple(changed), (*visited, state))
            return
        low, high = box[j]
        threshold = -delta[j]
        if low <= threshold and (high is None or threshold <= high):
            changed_box = list(box)
            changed_box[j] = (threshold, threshold)
            walk(start, zero, tuple(changed_box), delta, (*visited, state))
        low = max(low, threshold + 1)
        if high is None or low <= high:
            changed_box = list(box)
            changed_box[j] = (low, high)
            changed = list(delta)
            if op == 'd':
                changed[j] -= 1
            walk(start, positive, tuple(changed_box), tuple(changed), (*visited, state))

    for start in KEPT:
        walk(start, start, ((0, None),) * 7, (0,) * 7, ())
    return result


def expected_seventeen() -> set[Branch]:
    """Embed the frozen subject's complete four-state branch table."""
    return {
        branch(1, 4, {1: 0}, {}, {6: 1}),
        branch(1, 1, {}, {1: 1}, {1: -1, 7: 1}),
        branch(4, 7, {5: 0}, {}, {}),
        branch(4, 4, {}, {5: 1}, {5: -1, 6: 1}),
        branch(7, 4, {6: 0}, {}, {}),
        branch(7, 7, {}, {6: 1, 7: 1}, {1: 1, 5: 1, 6: -1, 7: -1}),
        branch(7, 1, {6: 1, 7: 0}, {}, {5: 1, 6: -1}),
        branch(7, 18, {7: 0, 4: 0}, {6: 2}, {6: -1}),
        branch(7, 1, {7: 0}, {6: 2, 4: 1}, {4: -1, 5: 1, 6: -1}),
        branch(18, 1, {5: 0, 2: 0}, {}, {}),
        branch(18, 0, {5: 0, 4: 0}, {2: 1}, {2: -1}),
        branch(18, 1, {5: 0}, {2: 1, 4: 1}, {2: -1, 4: -1}),
        branch(18, 0, {5: 1, 4: 0}, {}, {0: 1, 2: 1, 5: -1}),
        branch(18, 1, {5: 1}, {4: 1}, {0: 1, 2: 1, 4: -1, 5: -1}),
        branch(18, 1, {5: 2, 0: 0}, {}, {4: 1, 5: -2}),
        branch(18, 1, {5: 2}, {0: 1}, {0: -1, 5: -2}),
        branch(18, 18, {}, {5: 3}, {4: 1, 5: -3}),
    }


def accelerate(rows: set[Branch]) -> set[Branch]:
    """Return deltas as (constant, coefficient of n), retaining n symbolically."""
    result = set()
    for row in rows:
        if row.start == 1 or row.end == 0:
            continue
        box = [row.box[REGS.index(r)] for r in WORK]
        delta = [(row.delta[REGS.index(r)], 0) for r in WORK]
        end = row.end
        if end == 1:
            j = WORK.index(7)
            need(box[j][0] == 0, 'arrival at A excludes R7=0')
            box[j] = (0, 0)
            need(delta[j] == (0, 0), 'R7 changes on an arrival at A')
            delta[j] = (0, 1)
            j = WORK.index(6)
            delta[j] = (delta[j][0] + 1, 0)
            end = 4
        result.add(Branch(row.start, end, tuple(box), tuple(delta)))
    return result


def expected_thirteen() -> set[Branch]:
    """Embed the proposed reduced table with a symbolic parameter."""

    def row(start: int, end: int, exact: dict, lower: dict, changes: dict) -> Branch:
        b = branch(start, end, exact, lower, changes, WORK)
        return Branch(
            start, end, b.box, tuple((0, 1) if d == 'n' else (d, 0) for d in b.delta)
        )

    return {
        row(4, 7, {5: 0}, {}, {}),
        row(4, 4, {}, {5: 1}, {5: -1, 6: 1}),
        row(7, 4, {6: 0}, {}, {}),
        row(7, 7, {}, {6: 1, 7: 1}, {5: 1, 6: -1, 7: -1}),
        row(7, 4, {6: 1, 7: 0}, {}, {5: 1, 7: 'n'}),
        row(7, 18, {7: 0, 4: 0}, {6: 2}, {6: -1}),
        row(7, 4, {7: 0}, {6: 2, 4: 1}, {4: -1, 5: 1, 7: 'n'}),
        row(18, 4, {5: 0, 2: 0, 7: 0}, {}, {6: 1, 7: 'n'}),
        row(18, 4, {5: 0, 7: 0}, {2: 1, 4: 1}, {2: -1, 4: -1, 6: 1, 7: 'n'}),
        row(18, 4, {5: 1, 7: 0}, {4: 1}, {0: 1, 2: 1, 4: -1, 5: -1, 6: 1, 7: 'n'}),
        row(18, 4, {5: 2, 0: 0, 7: 0}, {}, {4: 1, 5: -2, 6: 1, 7: 'n'}),
        row(18, 4, {5: 2, 7: 0}, {0: 1}, {0: -1, 5: -2, 6: 1, 7: 'n'}),
        row(18, 18, {}, {5: 3}, {4: 1, 5: -3}),
    }


def disjoint(left: tuple, right: tuple) -> bool:
    """Decide disjointness of two axis-parallel integer boxes."""
    return any(
        (b is not None and b < c) or (d is not None and d < a)
        for (a, b), (c, d) in zip(left, right, strict=True)
    )


def guards_and_changes(n: int, m: int) -> list[tuple]:
    """Build the thirteen core branches and two interface branches."""
    state = {4: 0, 7: 1, 18: 2}
    result = []
    for row in sorted(expected_thirteen(), key=repr):
        box = (
            *row.box,
            (0, None),
            (1, None),
            (0, None),
            (state[row.start], state[row.start]),
        )
        delta = (
            *tuple(a + n * c for a, c in row.delta),
            1,
            -1,
            0,
            state[row.end] - state[row.start],
        )
        result.append((box, delta))
    result.append((box_of(COUNTERS, {'F': 0, 'L': 0}, {}), (0,) * 8 + (1, 0)))
    result.append(
        (
            box_of(
                COUNTERS,
                {
                    0: 0,
                    2: m,
                    4: 0,
                    5: 0,
                    6: 1,
                    7: n,
                    'T': 0,
                    'L': 1,
                    'S': 0,
                },
                {},
            ),
            (0,) * 7 + (1, -1, 0),
        )
    )
    return result


def crt_guard(box: tuple, bases: list[int], defect: str | None) -> tuple[int, int]:
    """Compute a canonical arithmetic progression by incremental CRT."""
    r, d = 0, 1
    for (low, high), p, b in zip(box, PRIMES, bases, strict=True):
        if high is not None:
            need(low == high, 'non-exact upper guard')
            residue, modulus = b**low, p * b**low
            if defect == 'residue':
                residue = 0
        elif low:
            residue, modulus = 0, b**low
        else:
            continue
        need(gcd(d, modulus) == 1, 'noncoprime CRT moduli')
        r += d * (((residue - r) * pow(d, -1, modulus)) % modulus)
        d *= modulus
    return r, d


def decode(x: int, bases: list[int]) -> tuple[int, tuple]:
    """Extract whole-base exponents and retain the signed residual."""
    need(x != 0, 'zero has no counter decomposition')
    counters = []
    for b in bases:
        c = 0
        while x % b == 0:
            x //= b
            c += 1
        counters.append(c)
    return x, tuple(counters)


def satisfies(counters: tuple, box: tuple) -> bool:
    """Test the mathematical counter guard independently of CRT."""
    return all(
        c >= low and (high is None or c <= high)
        for c, (low, high) in zip(counters, box, strict=True)
    )


def arithmetic_checks(bases: list[int], defect: str | None) -> int:
    """Attack sparse guards, signed residuals, canonical maps and padding."""
    samples = 0
    residuals = (1, -1, 2, -2, 3, 5, 7, 31, 404355827)
    for n, m in product((0, 1, 2, 7), repeat=2):
        rows = guards_and_changes(n, m)
        letters = []
        for box, delta in rows:
            r, d = crt_guard(box, bases, defect)
            scale = prod(
                (Fraction(b) ** e for b, e in zip(bases, delta, strict=True)),
                start=Fraction(1),
            )
            need(
                r % scale.denominator == d % scale.denominator == 0,
                'denominator does not divide progression',
            )
            rp, dp = int(scale * r), int(scale * d)
            need(0 < r < d and 0 < rp < dp, 'zero admitted or noncanonical residue')
            need(scale != 1, 'branch has slope one')
            letters.append((2 * r, 2 * d, 1 + 2 * rp, 2 * dp))
            for t in (-4, -1, 0, 1, 4):
                x = r + d * t
                u, counters = decode(x, bases)
                need(satisfies(counters, box), 'sparse guard admits wrong counters')
                y = scale * x
                need(y.denominator == 1, 'nonintegral image')
                v, target = decode(int(y), bases)
                need(u == v, 'residual changes')
                need(
                    target
                    == tuple(c + e for c, e in zip(counters, delta, strict=True)),
                    'wrong decoded translation',
                )
                need(
                    2 * int(y) + 1 == 1 + 2 * rp + 2 * dp * t,
                    'canonical transposition changes parameter',
                )
                samples += 1
            for extra in (0, 1, 3):
                counters = tuple(
                    low if high is not None else low + extra for low, high in box
                )
                payload = prod(b**c for b, c in zip(bases, counters, strict=True))
                need((payload - r) % d == 0, 'u=1 completeness fails')
                for residual in residuals:
                    x = residual * payload
                    u, actual = decode(x, bases)
                    if (x - r) % d == 0:
                        need(satisfies(actual, box), 'residual false positive')
                        y = scale * x
                        need(y.denominator == 1, 'residual image not integral')
                        v, target = decode(int(y), bases)
                        need(
                            u == v
                            and target
                            == tuple(c + e for c, e in zip(actual, delta, strict=True)),
                            'residual edge not contained in counter graph',
                        )
                    samples += 1
        need(len(set(letters)) == 15, 'branch generators coincide')
        for t in (1, 2, 3, 9):
            joiners = [(2 * j, 2 * t, 2 * j + 1, 2 * t) for j in range(t)]
            need(len(set(letters + joiners)) == 15 + t, 'wrong generator count')
            for x in range(-25, 26):
                j = x % t
                a, d, b, e = joiners[j]
                need(
                    2 * x == a + d * (x // t) and 2 * x + 1 == b + e * (x // t),
                    'J partition fails',
                )
    return samples


class Partition:
    """Connected components maintained by disjoint-set union."""

    def __init__(self, vertices: list[tuple]) -> None:
        """Start with one component per vertex."""
        self.parent = {v: v for v in vertices}

    def find(self, v: tuple) -> tuple:
        """Return the representative, compressing the path."""
        while self.parent[v] != v:
            self.parent[v] = self.parent[self.parent[v]]
            v = self.parent[v]
        return v

    def join(self, a: tuple, b: tuple) -> None:
        """Insert one undirected edge."""
        self.parent[self.find(a)] = self.find(b)

    def same(self, a: tuple, b: tuple) -> bool:
        """Test whether two vertices are connected."""
        return self.find(a) == self.find(b)


def budget_checks(defect: str | None) -> int:
    """Exhaust all 64 deterministic partial maps on three source objects."""
    count = 0
    bound = 6
    vertices = [
        (q, time, budget - time, layer)
        for q in range(3)
        for budget in range(bound + 1)
        for time in range(budget + 1)
        for layer in range(3)
    ]
    for successor in product((None, 0, 1, 2), repeat=3):
        q, steps, seen = 0, 0, set()
        while q not in seen and successor[q] is not None:
            seen.add(q)
            q = successor[q]
            steps += 1
        h = steps if successor[q] is None else None
        partition = Partition(vertices)
        for q, time, fuel, layer in vertices:
            nxt = successor[q]
            if fuel and nxt is not None:
                partition.join((q, time, fuel, layer), (nxt, time + 1, fuel - 1, layer))
            terminal = fuel == 0 or nxt is None
            turn = terminal if defect == 'turnaround' else fuel == 0
            if layer == 0 and turn:
                partition.join((q, time, fuel, 0), (q, time, fuel, 1))
        for budget in range(bound + 1):
            need(
                partition.same((0, 0, budget, 0), (0, 0, budget, 1))
                == (h is None or budget <= h),
                'turnaround threshold fails',
            )
        for budget in range(bound):
            partition.join((0, 0, budget, 1), (0, 0, budget + 1, 0))
        if h is None:
            need(
                all(
                    partition.same((0, 0, 0, 0), (0, 0, b, 0)) for b in range(bound + 1)
                ),
                'nonhalting chain broken',
            )
        else:
            need(
                all(
                    partition.same((0, 0, 0, 0), (0, 0, b, 0)) == (b <= h + 1)
                    for b in range(bound + 1)
                ),
                'halting chain endpoint fails',
            )
            root = partition.find((0, 0, 0, 0))
            input_edges = {}
            for budget in range(bound):
                component = partition.find((0, 0, budget, 1))
                input_edges[component] = input_edges.get(component, 0) + 1
            need(
                all(c == root or size <= 1 for c, size in input_edges.items()),
                'another component crosses two budget interfaces',
            )
        count += 1
    return count


def main() -> int:
    """Run every leg and propagate the shared helper's process verdict."""
    parser = evidence_parser(__doc__)
    parser.add_argument(
        '--inject-defect', choices=('source', 'base', 'residue', 'turnaround')
    )
    args = parser.parse_args()
    checker = Checker()

    def leg(name: str, function: Callable[[], object]) -> None:
        try:
            detail = function()
        except (ValueError, KeyError, TypeError) as exc:
            checker.check(f'{name}: {exc}', False)
        else:
            checker.check(f'{name}: {detail}', True)

    source = dict(SOURCE)
    bases = list(BASES)
    if args.inject_defect == 'source':
        source[13] = ('d', 6, 1, 14)
    if args.inject_defect == 'base':
        bases[0] += 1

    def path_leg() -> str:
        paths = source_paths(source)
        need(
            len(paths) == 17 and paths == expected_seventeen(), 'source/table mismatch'
        )
        for row in paths:
            need(
                row.delta[REGS.index(1)] + row.delta[REGS.index(7)] == 0,
                'R1+R7 invariant fails',
            )
        need(accelerate(paths) == expected_thirteen(), 'symbolic acceleration mismatch')
        rows = list(expected_thirteen())
        need(len(rows) == 13, 'wrong accelerated branch count')
        for a, b in combinations(rows, 2):
            need(a.start != b.start or disjoint(a.box, b.box), 'guards overlap')
        for row in rows:
            for (low, _), (constant, coefficient) in zip(
                row.box, row.delta, strict=True
            ):
                need(coefficient >= 0 and low + constant >= 0, 'illegal decrement')
        return '17 exact paths; 13 symbolic branches for every n >= 0'

    def base_leg() -> str:
        modulus = prod(PRIMES)
        need(modulus == 6469693230, 'wrong prime product')
        need(all(1 < b < modulus for b in bases), 'not a least positive representative')
        need(
            all(
                b % p == (0 if i == j else 1)
                for i, b in enumerate(bases)
                for j, p in enumerate(PRIMES)
            ),
            'CRT base condition fails',
        )
        need(
            all(gcd(a, b) == 1 for a, b in combinations(bases, 2)),
            'bases share a factor',
        )
        return '100 residues and 45 pairwise gcds'

    leg('source and acceleration', path_leg)
    leg('base certificate', base_leg)
    leg(
        'arithmetic and distinct generators',
        lambda: arithmetic_checks(bases, args.inject_defect),
    )
    leg('budget-interface adversaries', lambda: budget_checks(args.inject_defect))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
