"""Exact two-symbol initial-state minimization, with forced remote bounds.

Only the designated initial slope is bounded. A path of a input edges
outward and b back has total output length 7(a+b), odd count 5(a+b).
Thus U_target/U_initial <= 3^(5b)*2^(2a-5b). This prices every remote
state without imposing a uniform maximum. The state-cycle sieve and
full guarded edge join then make the finite test exhaustive.
"""

from fractions import Fraction as F
from util.extension_sieve import state_data, solve_state, per_core, make, edge, replay
from util.stateful import strip23


def distance(a, b):
    if a == b:
        return 0
    t = len(a)
    return min((j for j in range(1, t + 1) if a[j:] == b[: t - j]))


def run(initial):
    t = len(initial)
    rows = state_data(t)
    states = sorted(rows)
    bound = F(17, 2) if initial[0] == 0 else F(153, 16)
    bounds = {}
    for s in states:
        a, b = (distance(initial, s), distance(s, initial))
        ratio = F(3) ** (5 * b) * F(2) ** (2 * a - 5 * b)
        bounds[s] = int(bound * ratio * 128**t)
    cores = set((strip23(U)[0] for U, _ in solve_state(rows[initial], bounds[initial])))
    counts = []
    pools = {}
    for s in sorted(states, key=lambda s: -rows[s]['p']):
        pool = {}
        for core in cores:
            ls = [make(rows[s], U, b, t) for U, b in per_core(rows[s], core, bounds[s])]
            if ls:
                pool[core] = ls
        pools[s] = pool
        cores &= set(pool)
        counts.append((''.join(map(str, s)), len(cores), sum(map(len, pool.values()))))
    succ = {s: [s[1:] + (e,) for e in (0, 1)] for s in states}
    tests = total = 0
    best = None
    retained = []
    for core in sorted(cores):
        order = sorted(states, key=lambda s: len(pools[s][core]))
        assignment = {}

        def check(s):
            nonlocal tests
            for a in assignment:
                for x, y in {(a, s), (s, a)}:
                    if y in succ[x]:
                        tests += 1
                        if edge(assignment[x], assignment[y], x[0]) is None:
                            return False
            return True

        def bt(i):
            nonlocal total, best, retained
            if i == len(order):
                total += 1
                val = assignment[initial][1]
                if best is not None and val > best:
                    return
                if best is None or val < best:
                    best, retained = (val, [])
                words = {
                    (a, b): edge(assignment[a], assignment[b], a[0])
                    for a in states
                    for b in succ[a]
                }
                nrep = replay(t, assignment, words)
                if len(retained) < 80:
                    retained.append(
                        dict(
                            u={
                                ''.join(map(str, s)): str(assignment[s][1])
                                for s in states
                            },
                            c={
                                ''.join(map(str, s)): str(assignment[s][2])
                                for s in states
                            },
                            words={
                                ''.join(map(str, a)) + '>' + ''.join(map(str, b)): w
                                for (a, b), w in words.items()
                            },
                            replays=nrep,
                        )
                    )
                return
            s = order[i]
            for z in pools[s][core]:
                assignment[s] = z
                if check(s):
                    bt(i + 1)
            del assignment[s]

        bt(0)
    return dict(
        initial=''.join(map(str, initial)),
        initial_bound=str(bound),
        numerator_bounds={''.join(map(str, s)): b for s, b in bounds.items()},
        pool_counts=counts,
        cores=len(cores),
        edge_tests=tests,
        compilers=total,
        minimum=str(best),
        minimizing_examples=retained,
    )
