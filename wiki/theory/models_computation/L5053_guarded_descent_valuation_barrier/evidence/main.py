"""Exact finite evidence for L5053 and its guarded-descent repairs.

Full domain: first returns for n=0..10000 in 3x+1, 3x-1, 5x+1;
CRT graph balls and affine rectangles through H=12; valuation checks
for n=1..500 and inverse words through depth six; the specified inverse
blocks, greedy cycle, and complete finite control trajectories. Integer
and Fraction arithmetic only. No cached input or generated output.
Typical runtime is below a few seconds in the repository environment.
These finite checks do not prove the all-horizon or convergence statements.
"""

from __future__ import annotations

from collections import deque
from fractions import Fraction
from typing import TypedDict

from tools import Checker, evidence_parser


class OrbitResult(TypedDict):
    """A finite orbit certificate including its recurrent cycle."""

    values: list[int]
    cycle_start: int
    cycle_minimum: int


class BallResult(TypedDict):
    """The checked graph ball and its optional first descent path."""

    vertices: int
    minimum: int
    first_descent: list[int] | None


class ReverseResult(TypedDict):
    """Exact guarded inverse-block endpoint and arithmetic parameters."""

    n: int
    k: int
    r: int
    end: int
    factor: str
    descends: bool
    path: list[int]


checker = Checker(quiet=True)


def must(condition: bool, name: str) -> None:
    """Record a required exact check and stop immediately on failure."""
    if not checker.check(name, bool(condition)):
        raise ValueError(name)


def shortcut(x: int, sign: int = 1) -> int:
    """Apply one multiplier-three shortcut step with the given sign."""
    return x // 2 if x % 2 == 0 else (3 * x + sign) // 2


def section_return(n: int, sign: int = 1) -> int:
    """Apply the native multiplier-three return map."""
    if sign == 1:
        if n % 2:
            return (3 * n + 1) // 2
        return 3 * n // 4 if n % 4 == 0 else (n - 2) // 4
    if n % 2 == 0:
        return 3 * n // 2
    return (n - 1) // 4 if n % 4 == 1 else (3 * n - 1) // 4


def predecessors(n: int, sign: int = 1) -> list[int]:
    """List every nonnegative predecessor in the native return map."""
    if sign == 1:
        result = [4 * n + 2]
        if n % 3 == 0:
            result.append(4 * n // 3)
        if n % 3 == 2:
            result.append((2 * n - 1) // 3)
    else:
        result = [4 * n + 1]
        if n % 3 == 0:
            result.append(2 * n // 3)
        if n % 3 == 2:
            result.append((4 * n + 1) // 3)
    must(
        all(v >= 0 and section_return(v, sign) == n for v in result),
        'all(v >= 0 and section_return(v, sign) == n for v in result)',
    )
    return result


def return_five(n: int) -> int:
    """Apply the first-return index map for multiplier five."""
    if n % 2 == 0:
        return 5 * n // 2 + 1
    if n % 4 == 3:
        return (5 * n + 1) // 4
    if n % 8 == 5:
        return (5 * n - 1) // 8
    if n % 16 == 1:
        return 5 * (n - 1) // 16
    return (n - 9) // 16


def trace_cycle(n: int, a: int, sign: int) -> OrbitResult:
    """Trace a complete cycle or fail without assigning a basin label."""
    seen = {}
    values = []
    while n not in seen:
        must(len(values) < 1000, 'len(values) < 1000')
        seen[n] = len(values)
        values.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + sign) // 2
    return {
        'values': values,
        'cycle_start': seen[n],
        'cycle_minimum': min(values[seen[n] :]),
    }


def ball(
    n: int, radius: int, sign: int = 1, stop_on_descent: bool = False
) -> BallResult:
    """Explore an exact undirected graph ball in breadth-first order."""
    parent = {n: None}
    queue = deque([(n, 0)])
    minimum = n
    first_descent = None
    while queue:
        v, depth = queue.popleft()
        if depth == radius:
            continue
        for w in [section_return(v, sign), *predecessors(v, sign)]:
            if w in parent:
                continue
            parent[w] = v
            minimum = min(minimum, w)
            if w < n and first_descent is None:
                path = [w]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])
                first_descent = list(reversed(path))
                if stop_on_descent:
                    return {
                        'vertices': len(parent),
                        'minimum': minimum,
                        'first_descent': first_descent,
                    }
            queue.append((w, depth + 1))
    return {'vertices': len(parent), 'minimum': minimum, 'first_descent': first_descent}


def crt_start(h: int, sign: int = 1) -> int:
    """Construct the least positive CRT representative for a horizon."""
    if sign == 1:
        return 3**h * (-pow(3**h, -1, 2**h) % 2**h)
    return 2**h * (-pow(2**h, -1, 3**h) % 3**h)


def valuation(n: int, p: int) -> int:
    """Compute an exact prime valuation of a positive integer."""
    must(n > 0, 'n > 0')
    result = 0
    while n % p == 0:
        result += 1
        n //= p
    return result


def reverse_block(n: int) -> ReverseResult:
    """Apply the maximal guarded U block followed by the V block."""
    must(n > 0, 'n > 0')
    k = valuation(n, 3)
    u = n // 3**k
    v = 4**k * u
    r = valuation(v + 1, 3)
    path = [n]
    for _ in range(k):
        must(path[-1] % 3 == 0, 'path[-1] % 3 == 0')
        path.append(4 * path[-1] // 3)
    for _ in range(r):
        must(path[-1] % 3 == 2, 'path[-1] % 3 == 2')
        path.append((2 * path[-1] - 1) // 3)
    must(
        all(section_return(path[j + 1]) == path[j] for j in range(len(path) - 1)),
        'all(section_return(path[j + 1]) == path[j] for j in range(len(path) - 1))',
    )
    must(
        path[-1] == 2**r * (4**k * u + 1) // 3**r - 1,
        'path[-1] == 2**r * (4**k * u + 1) // 3**r - 1',
    )
    factor = Fraction(4**k * 2**r, 3 ** (k + r))
    offset = Fraction(2, 3) ** r - 1
    must(path[-1] == factor * n + offset, 'path[-1] == factor * n + offset')
    return {
        'n': n,
        'k': k,
        'r': r,
        'end': path[-1],
        'factor': str(factor),
        'descends': path[-1] < n,
        'path': path,
    }


def greedy_macro(n: int) -> int:
    """Apply the greedy macrostep whose cycle is a counterexample."""
    if n % 2 == 0:
        return section_return(n)
    h = valuation(n + 1, 2)
    y = 3**h * ((n + 1) // 2**h) - 1
    forward = section_return(y)
    reverse = reverse_block(n)
    if reverse['k'] + reverse['r'] == 0:
        return forward
    return min(forward, reverse['end'])


def symbolic_inverse_check(h: int) -> int:
    """Check every rectangle 0 <= forward depth, backward depth <=h."""
    n = crt_start(h)
    checked = 0
    for i in range(h + 1):
        a = Fraction(3, 2) ** i
        c = a - 1
        start = a * n + c
        must(start.denominator == 1, 'start.denominator == 1')
        states = [(int(start), a, c)]
        for j in range(h + 1):
            next_states = []
            for v, a, c in states:
                checked += 1
                must(
                    c >= 0 and a >= c + 1 and (v >= n),
                    'c >= 0 and a >= c + 1 and v >= n',
                )
                must(
                    c.denominator & c.denominator - 1 == 0,
                    'c.denominator & (c.denominator - 1) == 0',
                )
                must(
                    c.denominator <= 2 ** max(i - j, 0),
                    'c.denominator <= 2 ** max(i - j, 0)',
                )
                if j == h:
                    continue
                next_states.append((4 * v + 2, 4 * a, 4 * c + 2))
                if v % 3 == 0:
                    next_states.append((4 * v // 3, 4 * a / 3, 4 * c / 3))
                if v % 3 == 2:
                    next_states.append(((2 * v - 1) // 3, 2 * a / 3, (2 * c - 1) / 3))
            states = next_states
    return checked


def valuation_guard_check() -> int:
    """Check all qualifying valuation instances in the stated finite domain."""
    checked = 0
    for n in range(1, 501):
        h = valuation(n + 1, 2)
        k = valuation(n, 3)
        for i in range(h + 1):
            a = Fraction(3, 2) ** i
            c = a - 1
            start = a * n + c
            must(start.denominator == 1, 'start.denominator == 1')
            states = [(int(start), a, c, 0)]
            for depth in range(7):
                next_states = []
                for v, a, c, divisions in states:
                    if divisions <= k + i:
                        must(
                            c >= 0 and a >= c + 1 and (v >= n),
                            'c >= 0 and a >= c + 1 and v >= n',
                        )
                        checked += 1
                    if depth == 6:
                        continue
                    next_states.append((4 * v + 2, 4 * a, 4 * c + 2, divisions))
                    if v % 3 == 0:
                        next_states.append(
                            (4 * v // 3, 4 * a / 3, 4 * c / 3, divisions + 1)
                        )
                    if v % 3 == 2:
                        next_states.append(
                            (
                                (2 * v - 1) // 3,
                                2 * a / 3,
                                (2 * c - 1) / 3,
                                divisions + 1,
                            )
                        )
                states = next_states
    return checked


def main() -> int:
    """Run the complete finite evidence and return its failure status."""
    evidence_parser(__doc__, quick=False).parse_args()
    semiconjugacy_checks = 0
    for sign in (1, -1):
        offset = 2 if sign == 1 else 1
        for n in range(10001):
            x = 3 * n + offset
            y = shortcut(x, sign)
            elapsed = 1
            if y % 3 != offset:
                y = shortcut(y, sign)
                elapsed = 2
            must(
                y == 3 * section_return(n, sign) + offset,
                'y == 3 * section_return(n, sign) + offset',
            )
            expected_elapsed = (1 if n % 2 else 2) if sign == 1 else 2 if n % 2 else 1
            must(elapsed == expected_elapsed, 'elapsed == expected_elapsed')
            semiconjugacy_checks += 1
    for n in range(10001):
        x = 5 * n + 3
        for _elapsed in range(1, 5):
            x = x // 2 if x % 2 == 0 else (5 * x + 1) // 2
            if x % 5 == 3:
                break
        must(x == 5 * return_five(n) + 3, 'x == 5 * return_five(n) + 3')
        semiconjugacy_checks += 1
    barriers = []
    for h in range(1, 13):
        entry = {'horizon': h, 'plus': {}, 'minus': {}}
        for sign, key in ((1, 'plus'), (-1, 'minus')):
            n = crt_start(h, sign)
            result = ball(n, h, sign)
            must(
                result['minimum'] == n and result['first_descent'] is None,
                'result["minimum"] == n and result["first_descent"] is None',
            )
            entry[key] = {'n': n, **result}
        entry['symbolic_states_checked'] = symbolic_inverse_check(h)
        barriers.append(entry)
    sharpness = []
    for h in range(1, 9):
        n = crt_start(h)
        result = ball(n, min(h + 8, 18), stop_on_descent=True)
        sharpness.append({'horizon': h, 'n': n, 'search_cap': min(h + 8, 18), **result})
    reverse_cases = [
        reverse_block(n) for n in (6, 15, 27, 63, 135, 1215, 16767, 203391)
    ]
    must(
        [r['end'] for r in reverse_cases]
        == [3, 13, 64, 112, 213, 2275, 62805, 2031616],
        'Exact inverse-block endpoints',
    )
    for q in range(1001):
        n = 9 * q + 6
        lower = (8 * n - 3) // 9
        must(lower < n, 'lower < n')
        must(section_return(lower) == 4 * n // 3, 'section_return(lower) == 4 * n // 3')
        must(section_return(4 * n // 3) == n, 'section_return(4 * n // 3) == n')
    for t in range(21):
        n = 2 ** (6 * t + 4) - 1
        must(n % 9 == 6, 'n % 9 == 6')
        lower = (8 * n - 3) // 9
        must(
            lower < n and section_return(section_return(lower)) == n,
            'lower < n and section_return(section_return(lower)) == n',
        )
    valuation_guard_check()
    greedy_failure = {str(n): greedy_macro(n) for n in (3, 4, 1215)}
    must(
        greedy_failure == {'3': 4, '4': 3, '1215': 2275},
        'greedy_failure == {"3": 4, "4": 3, "1215": 2275}',
    )
    minus_cycles = [[2, 3], [8, 12, 18, 27, 20, 30, 45, 11]]
    for cycle in minus_cycles:
        must(
            all(
                (
                    section_return(v, -1) == cycle[(j + 1) % len(cycle)]
                    for j, v in enumerate(cycle)
                )
            ),
            'all(section_return(v, -1) == cycle[(j + 1) % len(cycle)] for j, v in enumerate(cycle))',
        )
    five_cycles = [[0, 1], [2, 6, 16, 41], [8, 21, 13]]
    for cycle in five_cycles:
        must(
            all(
                (
                    return_five(v) == cycle[(j + 1) % len(cycle)]
                    for j, v in enumerate(cycle)
                )
            ),
            'all(return_five(v) == cycle[(j + 1) % len(cycle)] for j, v in enumerate(cycle))',
        )
    control_separation = {}
    for a, sign, lower_cycle in ((3, -1, 5), (5, 1, 13)):
        left = trace_cycle(20, a, sign)
        right = trace_cycle(17, a, sign)
        must(
            left['cycle_minimum'] == lower_cycle, 'left["cycle_minimum"] == lower_cycle'
        )
        must(right['cycle_minimum'] == 17, 'right["cycle_minimum"] == 17')
        control_separation[f'{a}x{sign:+}'] = {'20': left, '17': right}
    print(
        'Exact first returns, guarded graph balls, affine valuation checks, inverse repairs, and complete control cycles checked.'
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
