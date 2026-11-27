"""Exact finite graph checks; no asymptotic inference."""

from collections import Counter

from util.graph import boundary_graph, step

PHASE = [1, 1, 160, 1, 1, 6, 1, 1, 5]


def analyse(A, q, c):
    low, _ = boundary_graph(1, A, q, c)
    high, _ = boundary_graph(1, 2 * A, q, c)
    phi = Counter(high[n] for n in range(1, 2 * A) if high[n] >= 2 * A)
    top = Counter(high[n] for n in range(A, 2 * A) if high[n] >= 2 * A)
    whole_odd = Counter(high[n] for n in range(1, 2 * A, 2) if high[n] >= 2 * A)
    if not top == whole_odd:
        raise ValueError("top == whole_odd")
    if not all(
        (
            whole_odd[a] <= mass <= (2 * A - 1).bit_length() * whole_odd[a]
            for a, mass in phi.items()
        )
    ):
        raise ValueError(
            "all((whole_odd[a] <= mass <= (2 * A - 1).bit_length() * whole_odd[a] for a, mass in phi.items()))"
        )
    if not all(high[2 * n] == high[n] for n in range(1, A)):
        raise ValueError("all((high[2 * n] == high[n] for n in range(1, A)))")
    old = Counter(low[n] for n in range(1, A, 2) if low[n] >= A)
    new = Counter(high[n] for n in range(A | 1, 2 * A, 2) if high[n] >= 2 * A)
    old_min, high_min = ({}, {})
    for n in range(1, A, 2):
        if low[n] >= A:
            old_min.setdefault(low[n], n)
    for n in range(1, 2 * A, 2):
        if high[n] >= 2 * A:
            high_min.setdefault(high[n], n)
    old_out = Counter()

    def image(b):
        return b if b >= 2 * A else high[b]

    for b, mass in old.items():
        if image(b) >= 2 * A:
            old_out[image(b)] += mass
    if not old_out + new == whole_odd:
        raise ValueError("old_out + new == whole_odd")
    k = (2 * A).bit_length()

    def weight(b, m):
        j = m.bit_length() - 1
        phase = PHASE[(b % 27 - 2) // 3] if [q, c] == [3, 1] else 1
        return phase * 9**j * 8 ** (k - j)

    initial = sum((weight(b, old_min[b]) * mass**2 for b, mass in old.items()))
    transported = sum((weight(b, high_min[b]) * mass**2 for b, mass in old_out.items()))
    source = sum((weight(b, high_min[b]) * mass**2 for b, mass in new.items()))
    final = sum((weight(b, high_min[b]) * mass**2 for b, mass in whole_odd.items()))
    cross = 2 * sum(
        (weight(b, high_min[b]) * mass * new[b] for b, mass in old_out.items())
    )
    if not final == transported + source + cross:
        raise ValueError("final == transported + source + cross")
    result = {
        "A": A,
        "map": [q, c],
        "max_primitive_fibre_2A": max(whole_odd.values(), default=0),
        "max_new_odd_source": max(new.values(), default=0),
        "old_energy_ratio": transported / initial,
        "passes_97_40_exact": 40 * transported <= 97 * initial,
        "primitive_source_over_A_5_4": source / (8**k * A**1.25),
        "full_primitive_energy_ratio": final / initial,
    }
    if [q, c] == [3, 1]:
        direct, returns = (Counter(), Counter())
        for n in range(A | 1, 2 * A, 2):
            y = step(n, q, c)
            if y >= 2 * A:
                direct[y] += 1
            else:
                z = step(y, q, c)
                if z >= 2 * A:
                    direct[z] += 1
                else:
                    if not (
                        y % 2 == 0 and z < A and (4 * z >= 3 * A + 1) and (z % 3 == 1)
                    ):
                        raise ValueError(
                            "y % 2 == 0 and z < A and (4 * z >= 3 * A + 1) and (z % 3 == 1)"
                        )
                    returns[z] += 1
                    if not high[n] == high[z]:
                        raise ValueError("high[n] == high[z]")
        if not max(direct.values(), default=0) <= 2:
            raise ValueError("max(direct.values(), default=0) <= 2")
        if not max(returns.values(), default=0) <= 1:
            raise ValueError("max(returns.values(), default=0) <= 1")
        routed = Counter()
        eta = Counter()
        for m, count in returns.items():
            if high[m] >= 2 * A:
                routed[high[m]] += count
            if low[m] >= A:
                eta[low[m]] += count
        if not direct + routed == new:
            raise ValueError("direct + routed == new")
        if A % 4 == 0:
            paired = set()
            for m in returns:
                b = low[m]
                if b < A:
                    continue
                if m % 2:
                    if not old[b] == 1:
                        raise ValueError("old[b] == 1")
                else:
                    u = (m - 1) // 3
                    if not (u % 2 == 1 and 4 * u >= A and (3 * u < A)):
                        raise ValueError("u % 2 == 1 and 4 * u >= A and (3 * u < A)")
                    if not (low[u] == b and u not in paired):
                        raise ValueError("low[u] == b and u not in paired")
                    paired.add(u)
                    if not (A <= 4 * u and 8 * u < 3 * A):
                        raise ValueError("A <= 4 * u and 8 * u < 3 * A")
            if not all((2 * eta[b] + 1 <= mass for b, mass in old.items() if mass > 1)):
                raise ValueError(
                    "all((2 * eta[b] + 1 <= mass for b, mass in old.items() if mass > 1))"
                )
            if not all((eta[b] <= 1 for b, mass in old.items() if mass == 1)):
                raise ValueError(
                    "all((eta[b] <= 1 for b, mass in old.items() if mass == 1))"
                )
        direct_energy = sum(
            (weight(b, high_min[b]) * count**2 for b, count in direct.items())
        )
        return_energy = sum(
            (weight(b, high_min[b]) * count**2 for b, count in routed.items())
        )
        source_cross = 2 * sum(
            (weight(b, high_min[b]) * count * routed[b] for b, count in direct.items())
        )
        if not source == direct_energy + return_energy + source_cross:
            raise ValueError("source == direct_energy + return_energy + source_cross")
        successors = {}
        return_leaves = {}
        for b in old:
            y = step(b, 3, 1)
            if y >= 2 * A:
                successors[b] = y
            elif y < A:
                if not (y % 3 == 1 and 2 * y >= A):
                    raise ValueError("y % 3 == 1 and 2 * y >= A")
                return_leaves[b] = y
                successors[b] = low[y] if low[y] >= A else 0
            else:
                z = step(y, 3, 1)
                if z >= 2 * A:
                    successors[b] = z
                else:
                    if not (z < A and z % 3 == 1 and (2 * z >= A)):
                        raise ValueError("z < A and z % 3 == 1 and (2 * z >= A)")
                    return_leaves[b] = z
                    successors[b] = low[z] if low[z] >= A else 0
        if not len(set(return_leaves.values())) == len(return_leaves):
            raise ValueError("len(set(return_leaves.values())) == len(return_leaves)")
        direct_old = [x for x in successors.values() if x >= 2 * A]
        if not len(set(direct_old)) == len(direct_old):
            raise ValueError("len(set(direct_old)) == len(direct_old)")
        resolved = {}
        maximum_chain = 0
        for b in successors:
            path = []
            seen = set()
            v = b
            while v in successors and v not in resolved and (v not in seen):
                seen.add(v)
                path.append(v)
                v = successors[v]
            out = resolved[v] if v in resolved else v if v >= 2 * A else 0
            maximum_chain = max(maximum_chain, len(path))
            for v in path:
                resolved[v] = out
        if not all(resolved[b] == (high[b] if high[b] >= 2 * A else 0) for b in old):
            raise ValueError(
                "all((resolved[b] == (high[b] if high[b] >= 2 * A else 0) for b in old))"
            )
        low_full = Counter(b for b in low[1:] if b >= A)
        if not all((m == 1 for b, m in low_full.items() if b % 9 != 8)):
            raise ValueError("all((m == 1 for b, m in low_full.items() if b % 9 != 8))")
        if not all((m in (2, 3) for b, m in low_full.items() if b % 27 == 8)):
            raise ValueError(
                "all((m in (2, 3) for b, m in low_full.items() if b % 27 == 8))"
            )
        result.update(
            {
                "old_boundary_labels": len(old),
                "return_labels": len(return_leaves),
                "direct_old_upper_labels": len(direct_old),
                "boundary_graph_max_unresolved_path": maximum_chain,
                "odd_source_return_leaves": len(returns),
                "direct_odd_source_labels": len(direct),
                "max_return_source_fibre": max(routed.values(), default=0),
                "max_nonsingleton_selected_fraction": max(
                    (eta[b] / mass for b, mass in old.items() if mass > 1), default=0
                ),
                "return_energy_over_A_5_4": return_energy / (8**k * A**1.25),
                "direct_source_energy_over_A_5_4": direct_energy / (8**k * A**1.25),
            }
        )
    return result
