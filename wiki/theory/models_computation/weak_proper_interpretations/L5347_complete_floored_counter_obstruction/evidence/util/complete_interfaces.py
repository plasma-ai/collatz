def run(require):
    """Finite counterexamples/checks for the analytical repairs, exact integers.

    These checks test interfaces, not the universal asymptotic conclusions.
    """
    from fractions import Fraction
    import itertools
    import random

    rng = random.Random(5347)

    def step(x, w, op, floor=False, domain=None):
        if domain is None:
            domain = range(len(x))
        return [
            max(0, z) if floor else z
            for z in [
                (max if k else min)((x[j] + row[j] for j in domain))
                for row, k in zip(w, op)
            ]
        ]

    decoupled = 0
    for _ in range(4000):
        d = rng.randrange(2, 7)
        B = 8
        ops = []
        for b in range(2):
            kinds = [rng.randrange(2) for _ in range(d)]
            kinds[0] = 0
            kinds[1] = 1
            rng.shuffle(kinds)
            ops.append(kinds)
        w = [
            [[rng.randint(-B, B) for _ in range(d)] for _ in range(d)] for b in range(2)
        ]
        x = [rng.randint(-200, 200) for _ in range(d)]
        for floor in [False, True]:
            if floor:
                x = [abs(v) for v in x]
            u = step(x, w[0], ops[0], floor)
            if max(u) - min(u) <= 4 * B:
                continue
            require(ops[0][u.index(min(u))] == 0, 'ops[0][u.index(min(u))] == 0')
            require(ops[0][u.index(max(u))] == 1, 'ops[0][u.index(max(u))] == 1')
            full = step(u, w[1], ops[1], floor)
            for i, kind in enumerate(ops[1]):
                domain = [j for j in range(d) if ops[0][j] == kind]
                raw = (max if kind else min)((u[j] + w[1][i][j] for j in domain))
                reduced = max(0, raw) if floor else raw
                require(full[i] == reduced, 'full[i] == reduced')
            decoupled += 1
    words = [
        tuple(bits) for n in range(4) for bits in itertools.product(range(2), repeat=n)
    ]
    envelope_checks = 0
    for _ in range(20):
        d = 3
        B = 3
        ops = [[0, 1, rng.randrange(2)], [rng.randrange(2), 0, 1]]
        w = [
            [[rng.randint(-B, B) for _ in range(d)] for _ in range(d)] for b in range(2)
        ]
        for kind, floor in [(0, False), (0, True), (1, False)]:
            domains = [tuple(range(d))] + [
                tuple((i for i in range(d) if ops[b][i] == kind)) for b in range(2)
            ]

            def env(word):
                vals = []
                for S in domains:
                    state = {j: 0 for j in S}
                    for b in word:
                        state = {
                            i: (max if kind else min)(
                                (state[j] + w[b][i][j] for j in state)
                            )
                            for i in range(d)
                            if ops[b][i] == kind
                        }
                        if floor:
                            state = {i: max(0, v) for i, v in state.items()}
                    vals.extend(state.values())
                return (min(vals), max(vals))

            cache = {
                word: env(word)
                for n in range(7)
                for word in itertools.product(range(2), repeat=n)
            }
            for u, v in itertools.product(words, repeat=2):
                lo, hi = cache[u + v]
                lu, hu = cache[u]
                lv, hv = cache[v]
                require(hi <= hu + hv, 'hi <= hu + hv')
                if not floor:
                    require(lo >= lu + lv, 'lo >= lu + lv')
                require(hi - lo <= 4 * B, 'hi - lo <= 4 * B')
                envelope_checks += 1
    require(
        decoupled == 7574 and envelope_checks == 13500, 'complete interface coverage'
    )
