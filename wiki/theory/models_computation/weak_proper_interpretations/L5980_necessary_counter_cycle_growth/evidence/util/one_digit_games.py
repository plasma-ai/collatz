def run(require):
    """Finite checks of the deterministic one-digit game / cycle interface.

    Enumerates every stationary policy pair in small games. These checks do not
    replace the positional proof and do not check RSC.
    """
    from fractions import Fraction as Q
    from itertools import product
    import random

    def check(d, supports, types, weights, initial):
        sink = d
        max_actions = [
            [-1] + row if kind == 'max' else [-1, -2]
            for row, kind in zip(supports, types)
        ]
        min_actions = [
            row if kind == 'min' else [None] for row, kind in zip(supports, types)
        ]
        sigmas = list(product(*max_actions))
        taus = list(product(*min_actions))

        def pair_mean(sig, tau):
            seen = {}
            history = []
            state = 0
            while state not in seen:
                seen[state] = len(history)
                if state == sink or sig[state] == -1:
                    reward, nxt = (Q(0), sink)
                else:
                    nxt = tau[state] if sig[state] == -2 else sig[state]
                    reward = Q(weights[state][nxt])
                history.append(reward)
                state = nxt
            cycle = history[seen[state] :]
            return sum(cycle, Q(0)) / len(cycle)

        matrix = [[pair_mean(sig, tau) for tau in taus] for sig in sigmas]
        maxmin = max((min(row) for row in matrix))
        minmax = min(
            (max((matrix[i][j] for i in range(len(sigmas)))) for j in range(len(taus)))
        )
        require(maxmin == minmax, 'maxmin == minmax')
        B = max(1, max((abs(w) for row in weights for w in row.values())))
        current = initial[:]
        bound = 2 * B * (d + 1) + max(initial)
        for N in range(1, 251):
            current = [
                max(
                    0,
                    (max if types[i] == 'max' else min)(
                        (current[j] + weights[i][j] for j in supports[i])
                    ),
                )
                for i in range(d)
            ]
            require(
                abs(current[0] - N * maxmin) <= bound,
                'abs(current[0] - N * maxmin) <= bound',
            )
        checked_potential = False
        if maxmin > Q(1, 2):
            sig = sigmas[
                next((i for i, row in enumerate(matrix) if min(row) == maxmin))
            ]
            selected = []
            for i in range(d):
                selected.append(
                    [sink]
                    if sig[i] == -1
                    else supports[i]
                    if sig[i] == -2
                    else [sig[i]]
                )
            region = {0}
            old = None
            while old != region:
                old = region.copy()
                region.update((j for i in old if i != sink for j in selected[i]))
            require(sink not in region, 'sink not in region')
            potential = {i: Q(0) for i in region}
            for _ in range(d):
                potential = {
                    i: min(
                        [potential[i]]
                        + [
                            Q(weights[i][j]) - Q(1, 2) + potential[j]
                            for j in selected[i]
                        ]
                    )
                    for i in region
                }
            for i in region:
                require(
                    all(
                        (
                            weights[i][j] + potential[j] >= potential[i] + Q(1, 2)
                            for j in selected[i]
                        )
                    ),
                    'all((weights[i][j] + potential[j] >= potential[i] + Q(1, 2) for j in selected[i]))',
                )
            checked_potential = True
        return {
            'd': d,
            'policy_pairs': len(sigmas) * len(taus),
            'rate': str(maxmin),
            'positive_potential_checked': checked_potential,
        }

    def main():
        rng = random.Random(5355)
        records = []
        for d in [2, 3, 4]:
            for _ in range(25):
                supports = [
                    sorted(rng.sample(range(d), rng.randint(1, d))) for _ in range(d)
                ]
                types = [rng.choice(['max', 'min']) for _ in range(d)]
                weights = [{j: rng.randint(-3, 5) for j in row} for row in supports]
                initial = [rng.randint(0, 10) for _ in range(d)]
                records.append(check(d, supports, types, weights, initial))
        for N in range(1, 31):
            x = 2 ** (N + 1) - 1
            for t in range(N + 1):
                require(
                    x == 3**t * 2 ** (N + 1 - t) - 1 and x % 2 == 1 and (x > 1),
                    'x == 3 ** t * 2 ** (N + 1 - t) - 1 and x % 2 == 1 and (x > 1)',
                )
                x = (3 * x + 1) // 2
            require(x == 3 ** (N + 1) - 1, 'x == 3 ** (N + 1) - 1')

        def plateau(n):
            L = n.bit_length() - 1
            return L + max(0, 3 - L)

        for mult, offset, cycle in [(3, -1, [5, 7, 10]), (5, 1, [1, 3, 8, 4, 2])]:
            for x, y in zip(cycle, cycle[1:] + cycle[:1]):
                require(
                    ((mult * x + offset) // 2 if x % 2 else x // 2) == y,
                    '((mult * x + offset) // 2 if x % 2 else x // 2) == y',
                )
                require(plateau(x) == plateau(y) == 3, 'plateau(x) == plateau(y) == 3')
        require(
            (3 * 15 + 1) // 2 == 23 and plateau(15) < plateau(23),
            '(3 * 15 + 1) // 2 == 23 and plateau(15) < plateau(23)',
        )
        result = {
            'games': len(records),
            'policy_pairs': sum((r['policy_pairs'] for r in records)),
            'positive_potentials': sum(
                (r['positive_potential_checked'] for r in records)
            ),
            'checks': records,
            'actual_all_ones_segments': 30,
            'control_cycles': 'proper plateau permits both native bounded cycles',
            'plateau_3x_plus_1_failure': [15, 23],
        }
        require(
            result['games'] == 75 and result['policy_pairs'] == 9183,
            'finite game coverage',
        )
        require(result['positive_potentials'] == 38, 'positive potential coverage')

    main()
