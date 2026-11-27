"""Separate literal recurrence checks for the compressed inverse minimum."""
from functools import lru_cache
from .common import write_result
from .compressed_minimum import Solver, H, need


@lru_cache(None)
def literal(a, d):
    # a is the actual positive shifted integer. No shadow pruning is used.
    chain = [a]
    while chain[-1] % 3 == 0:
        chain.append(2 * chain[-1] // 3)
    answers = [x for x in chain if x % 2 == 0]
    if d:
        answers.extend(v for x in chain if (v := literal(2 * x - 1, d - 1)) is not None)
    return min(answers) if answers else None


@lru_cache(None)
def shadow(r, b):
    chain = [b]
    while chain[-1] % 3 == 0:
        chain.append(2 * chain[-1] // 3)
    best = len(chain) - 1
    if r:
        best = max(best, *(j + shadow(r - 1, 2 * x + 1) for j, x in enumerate(chain)))
    return best


def value(row, N):
    if row is None:
        return None
    a, b, d = row
    need((a * 2**N + b) % d == 0, 'literal evaluation is integral')
    return (a * 2**N + b) // d


def run():
    actual_h = [None] + [shadow(d - 1, 1) for d in range(1, 17)]
    need(actual_h == H, 'independently generated complete shadow maxima')
    checked = 0
    for N in (17, 23, 31, 41):
        solver = Solver(1)
        solver.N = N
        for d in range(1, 9):
            h = H[d]
            got, _ = solver.solve((3**h, 0, 2**h), d)
            need(value(got, N) == literal(3**N, d), 'compressed pure-power cut equals unpruned literal tree')
            checked += 1
        # Also compare arbitrary affine states, not only pure powers.
        for z in range(1, 129):
            for d in range(5):
                got, _ = solver.solve((0, z + 1, 1), d)
                need(value(got, N) == literal(z + 1, d), 'symbolic recurrence agrees with unpruned literal tree')
                checked += 1
    report = {'comparisons': checked, 'shadow_H': actual_h[1:],
              'literal_states': literal.cache_info().currsize,
              'shadow_states': shadow.cache_info().currsize,
              'scope': 'independent unpruned literal recurrence versus symbolic/pruned recurrence; author check'}
    write_result('minimum_literal', report)
    return report
