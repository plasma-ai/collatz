"""Exact finite examples; the universal argument is in the owning proof."""


def run(check):
    from itertools import product
    from math import gcd

    def subset_step(subset, matrix, dimension):
        out = 0
        mask = (1 << dimension) - 1
        for i in range(dimension):
            if subset & 1 << i:
                out |= matrix >> dimension * i & mask
        return out

    def examine(matrices, dimension, initial):
        states = [initial]
        for state in states:
            for matrix in matrices:
                nxt = subset_step(state, matrix, dimension)
                if not nxt:
                    return None
                if nxt not in states:
                    states.append(nxt)
        transition = [
            [states.index(subset_step(s, a, dimension)) for a in matrices]
            for s in states
        ]
        count = len(states)
        reachable = []
        for start in range(count):
            seen = {start}
            todo = [start]
            for u in todo:
                for v in transition[u]:
                    if v not in seen:
                        seen.add(v)
                        todo.append(v)
            reachable.append(seen)
        components = []
        for u in range(count):
            comp = frozenset((v for v in reachable[u] if u in reachable[v]))
            if comp not in components:
                components.append(comp)
        bottom = [
            comp
            for comp in components
            if all((v in comp for u in comp for v in transition[u]))
        ]
        classes = []
        for comp in bottom:
            root = min(comp)
            dist = {root: 0}
            todo = [root]
            for u in todo:
                for v in transition[u]:
                    if v not in dist:
                        dist[v] = dist[u] + 1
                        todo.append(v)
            period = 0
            for u in comp:
                for v in transition[u]:
                    period = gcd(period, dist[u] + 1 - dist[v])
            check(period > 0, "positive bottom period")
            cyc = [{u for u in comp if dist[u] % period == k} for k in range(period)]
            classes.append(cyc)
        identity = tuple(range(count))
        maps = {identity: ""}
        todo = [identity]
        for trans in todo:
            for bit in (0, 1):
                nxt = tuple((transition[u][bit] for u in trans))
                if nxt not in maps:
                    maps[nxt] = maps[trans] + str(bit)
                    todo.append(nxt)
        objective = lambda trans: sum(
            (len({trans[u] for u in cyc}) for group in classes for cyc in group)
        )
        align = min(
            maps, key=lambda trans: (objective(trans), len(maps[trans]), maps[trans])
        )
        identity_checks = 0
        minimum_match = 1.0
        for length in range(7):
            for bits in product((0, 1), repeat=length):
                trans = list(range(count))
                for bit in bits:
                    trans = [transition[u][bit] for u in trans]
                for group in classes:
                    p = len(group)
                    for i, cyc in enumerate(group):
                        left = {align[trans[u]] for u in cyc}
                        right = {align[u] for u in group[(i + length) % p]}
                        check(left == right, "aligning image identity")
                        identity_checks += 1
                        for start in cyc:
                            F = 12 + (-12 - length) % p
                            dist = [0] * count
                            dist[start] = 1
                            for _ in range(F):
                                new = [0] * count
                                for u, multiplicity in enumerate(dist):
                                    for v in transition[u]:
                                        new[v] += multiplicity
                                dist = new
                            matching = sum(
                                (
                                    dist[u]
                                    for u in range(count)
                                    if align[trans[u]] == align[start]
                                )
                            )
                            check(
                                matching > 0,
                                "compatible finite uniform prefix matches endpoint",
                            )
                            minimum_match = min(minimum_match, matching / (1 << F))
        return {
            "reachable_support_states": states,
            "aligning_word": maps[align],
            "bottom_periods": [len(group) for group in classes],
            "identity_checks": identity_checks,
            "minimum_tested_matching_fraction": minimum_match,
        }

    records = []
    for a, b in product(range(16), repeat=2):
        for initial in range(1, 4):
            result = examine((a, b), 2, initial)
            if result is not None:
                records.append(
                    {"digit_supports": [a, b], "initial_support": initial, **result}
                )
    report = {
        "finite_two_state_presentations": len(records),
        "total_identity_checks": sum((r["identity_checks"] for r in records)),
        "minimum_tested_matching_fraction": min(
            (r["minimum_tested_matching_fraction"] for r in records)
        ),
        "records": records,
    }
