"""Exact finite tests for filtered-state consumers and their price qualifications."""

from __future__ import annotations

from collections import deque
from collections.abc import Callable
from fractions import Fraction as F
from itertools import pairwise
from typing import TypedDict

from flint import fmpz_mat


class GraphResult(TypedDict):
    """Scope-aware finite state exploration result."""

    nodes: int
    frontier: int
    deterministic: bool
    certified: bool
    nonzero_states: int


def need(condition: bool, message: str) -> None:
    """Retain every obligation under Python optimization."""
    if not condition:
        raise ValueError(message)


def state_graph(
    basis: list[list[int]],
    window: list[int],
    alphabet: int = 2,
    horizon: int = 60,
    nodecap: int = 10000,
) -> GraphResult:
    """Certify only a fully explored finite graph with outdegree at most one."""
    initial = (tuple(window), (0,) * len(basis))
    queue = deque([initial])
    indexes = {initial: 0}
    depths = [0]
    edges: list[list[int]] = [[]]
    frontier = nonzero = 0
    while queue:
        vertex = queue.popleft()
        index = indexes[vertex]
        u, x = vertex
        if depths[index] >= horizon or len(indexes) >= nodecap:
            frontier += 1
            continue
        for digit in range(alphabet):
            v = (*u[1:], digit)
            delta = [b - a for a, b in pairwise(v)]
            phi = [sum(a * b for a, b in zip(c, delta)) for c in basis]
            numerators = [9 * a + b for a, b in zip(x, phi)]
            if any(a % 8 for a in numerators):
                continue
            y = tuple(a // 8 for a in numerators)
            target = (v, y)
            if target not in indexes:
                indexes[target] = len(edges)
                depths.append(depths[index] + 1)
                edges.append([])
                queue.append(target)
                nonzero += any(y)
            edges[index].append(indexes[target])
    deterministic = all(len(row) <= 1 for row in edges)
    return {
        'nodes': len(edges),
        'frontier': frontier,
        'deterministic': deterministic,
        'certified': not frontier and deterministic,
        'nonzero_states': nonzero,
    }


def check_reduction_horizon() -> None:
    """Test integral factor stripping and the zero bound on a formal binary tail."""
    period = [1, 0, 1, 1, 0]
    m, n = 20, 50
    e = [period[t % len(period)] for t in range(m + n + 1)]
    q = [-1, 0, 0, 0, 0, 1]
    c = [0] * (len(q) + 1)
    for j, a in enumerate(q):
        c[j] -= 9 * a
        c[j + 1] += 8 * a
    for polynomial, count in ((c, m), (q, m + 1)):
        need(
            all(
                sum(a * (e[t + j + 1] - e[t + j]) for j, a in enumerate(polynomial))
                == 0
                for t in range(count)
            ),
            'factor-stripped kernel and extra zero row',
        )
    need(
        sum(map(abs, q)) == 2 and sum(map(abs, c)) == 34 < 8**m,
        'factor-stripping norm contract',
    )
    r = F(9, 8)
    need(sum(a * r**j for j, a in enumerate(c)) == 0, 'uninformative original filter')
    need(sum(a * r**j for j, a in enumerate(q)) != 0, 'informative stripped filter')
    # This checks the real error identity; it is not an eternal ordinary source.
    digits = [1, 0, 1, 0, 1] + [0] * 80
    g = F(1927)
    eta = g + sum(F(b * 8**j, 9 ** (j + 1)) for j, b in enumerate(digits))
    fs = []
    for t, b in enumerate(digits):
        fs.append((g + b) / 8)
        tail = sum(
            F(digits[j] * 8 ** (j - t), 9 ** (j - t + 1)) for j in range(t, len(digits))
        )
        need(g == eta * r**t - tail and 0 <= tail <= 1, 'exact geometric tail')
        need(abs(fs[-1] - eta * r**t / 8) <= F(1, 9), 'binary increment error')
        g = (9 * g + b) / 8
    cubic = [1, -3, 3, -1]
    zeros = []
    for t in range(len(fs) - len(cubic) + 1):
        value = sum(a * fs[t + j] for j, a in enumerate(cubic))
        if value == 0:
            zeros.append(t)
            need(r**t <= F(8**4 * 8, 9) / eta, 'norm-priced zero horizon')
    need(0 in zeros, 'nonvacuous horizon zero')


def check_state_consumers() -> None:
    """Keep finite certificates distinct from capped or branching graphs."""
    constant = state_graph([[-1, 1]], [0, 0, 0])
    need(constant['certified'] and constant['nodes'] == 1, 'closed periodic zero graph')
    cubic = state_graph([[1, -3, 3, -1]], [0, 1, 0, 1, 0])
    need(
        cubic['certified'] and cubic['nodes'] == 2 and cubic['nonzero_states'] == 1,
        'ordinary1927 cubic zero entrance with one restart',
    )
    g = 1927
    fs = []
    for b in (1, 0, 1, 0):
        need((9 * g + b) % 8 == 0, 'ordinary1927 initial native guards')
        fs.append((g + b) // 8)
        g = (9 * g + b) // 8
    need(sum(a * f for a, f in zip((1, -3, 3, -1), fs)) == 0, 'ordinary1927 zero state')
    capped = state_graph([[1, -3, 3, -1]], [0, 1, 0, 1, 0], horizon=0)
    need(not capped['certified'] and capped['frontier'] == 1, 'cap is not a proof')
    branching = state_graph([[-9, 8]], [0, 0, 0])
    need(
        branching['nodes'] == 8
        and branching['frontier'] == 0
        and not branching['deterministic']
        and not branching['certified'],
        'uninformative finite branching graph is not certified',
    )
    need(
        9 * 64 == 8 * 72 and 9 * 72 == 8 * 81,
        'uninformative control has a native initial prefix',
    )
    need(
        all((9 * 81 + b) % 8 != 0 for b in (0, 1)),
        'both next native guards fail although the graph continues',
    )


def check_guard_exposure() -> None:
    """Check coefficient-priced masking and the failure without an informative filter."""
    r = F(9, 8)
    for exponent in (3, 6, 9, 12, 18):
        c = [2**exponent - 9, 8]
        increments = [r**t / 8 for t in range(40)]
        states = [
            sum(a * increments[t + j] for j, a in enumerate(c)) for t in range(39)
        ]
        first = next(t for t, x in enumerate(states) if x.denominator != 1)
        need(first == (exponent - 3) // 3 + 1, 'exact filtered guard masking delay')
        need(
            8 * c[0] + 9 * c[1] == 2 ** (exponent + 3), 'masking coefficient valuation'
        )
    # Last coefficient odd: the first newly appended invalid guard is visible immediately.
    g = F(64)
    digits = [0, 0, 0, 1]
    increments = []
    for b in digits:
        increments.append((g + b) / 8)
        g = (9 * g + b) / 8
    need(
        increments[0].denominator == increments[1].denominator == 1,
        'odd-final-coefficient control initial native window',
    )
    need(
        (increments[1] - increments[2]).denominator != 1,
        'odd final coefficient exposes first appended bad guard',
    )
    g = F(64)
    digits = [(t * t + t // 3) % 2 for t in range(40)]
    increments = []
    for b in digits:
        increments.append((g + b) / 8)
        g = (9 * g + b) / 8
    need(
        all(
            8 * increments[t + 1] - 9 * increments[t] == digits[t + 1] - digits[t]
            for t in range(len(digits) - 1)
        ),
        'uninformative filter stays integral on arbitrary digits',
    )


def check_native_graph_controls() -> None:
    """Follow actual full-alphabet sources through their cheap joint state."""
    m, n = 8, 16
    for root in (1, 137):
        gs, digits = [root], []
        for _ in range(m + n + 100):
            b = (-9 * gs[-1]) % 8
            digits.append(b)
            gs.append((9 * gs[-1] + b) // 8)
        delta = [b - a for a, b in pairwise(digits)]
        q = fmpz_mat([[delta[i + j] for j in range(n)] for i in range(m)])
        h, transform = q.transpose().hnf(transform=True)
        kernel = [
            [int(transform[i, j]) for j in range(n)]
            for i in range(n)
            if all(h[i, j] == 0 for j in range(m))
        ]
        reduced = fmpz_mat(kernel).lll()
        f = [b - a for a, b in pairwise(gs)]
        basis = [[int(reduced[i, j]) for j in range(n)] for i in range(reduced.nrows())]
        basis = [c for c in basis if sum(map(abs, c)) * max(f[:n]) < 8**m]
        need(bool(basis), 'nonempty paid full-alphabet kernel')
        need(
            all(sum(a * f[j] for j, a in enumerate(c)) == 0 for c in basis),
            'full-alphabet zero entrance',
        )
        state = [0] * len(basis)
        for t in range(m, m + 100):
            phi = [sum(a * delta[t + j] for j, a in enumerate(c)) for c in basis]
            need(
                all((9 * x + y) % 8 == 0 for x, y in zip(state, phi)),
                'actual native integer-state continuation',
            )
            state = [(9 * x + y) // 8 for x, y in zip(state, phi)]
        graph = state_graph(basis, digits[m - 1 : m + n], alphabet=8, horizon=20)
        need(not graph['certified'], 'positive infinite control not excluded')


def check_periodic_price(
    register: Callable[[int, list[int]], list[int]],
    original: Callable[[list[int]], list[int]],
) -> None:
    """Check exact period transport and the scoped l1-times-maximum bound."""
    r = F(9, 8)
    for d, taps, m, n, h in (
        (7, [0, 1], 63, 126, 1),
        (8, [0, 2, 3, 4], 92, 184, 1),
        (9, [0, 4], 465, 480, 2),
    ):
        period = register(d, taps)
        p = len(period)
        q = 9**p - 8**p
        weights = [9 ** (p - 1 - j) * 8**j for j in range(p)]
        ks = [sum(period[(s + j) % p] * weights[j] for j in range(p)) for s in range(p)]
        need(
            all(9 * ks[s] - 8 * ks[(s + 1) % p] == q * period[s] for s in range(p)),
            'period identity at every phase',
        )
        gs = original([period[t % p] for t in range(m + n)])
        need(
            (q * gs[0] + ks[0]) % 8 ** (m + n) == 0, 'original-source period numerator'
        )
        for t in (0, 1, m, n, m + n):
            need(
                8**t * (q * gs[t] + ks[t % p]) == 9**t * (q * gs[0] + ks[0]),
                'unchanged original affine transport',
            )
        maximum = max(gs[j + 1] - gs[j] for j in range(n))
        lower = 8**h * (F(9 ** (n - 1), q) - r ** (n - 1) / 8 ** (m + 1))
        need(F(8**h * maximum, 8**m) > lower, 'scoped modulus-mass price')
    need(
        F(729, 262144) < F(1, 162) and F(81, 512) < 1,
        'exact near-period negative-term induction',
    )
    need(8**3 > 162, 'all h>=3 prices exceed one')
